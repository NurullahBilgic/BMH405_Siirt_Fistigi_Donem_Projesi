"""Uygulama servisi: komutlar, yetki, durum geçişleri, denetim izi ve kalıcılık.

Katmanlar (ADR-002): api.py (HTTP) -> servis.py (kullanım senaryoları) -> alan.py (saf kurallar).
Alan katmanı HTTP'yi bilmez; böylece hocanın arayüz sözleşmesi farklı çıkarsa
yalnızca api.py uyarlanır.
"""
from __future__ import annotations

import json
import os
import threading
from datetime import datetime
from decimal import Decimal

from . import alan
from .alan import ISTANBUL, ondalik, tl_yuvarla, kg_yuvarla, zaman_coz
from .dogrulama import iban_gecerli_mi, tckn_gecerli_mi
from .durumlar import odeme_gecis, teslimat_gecis_kontrol
from .hatalar import IsKuraliHatasi
from .parametreler import VARSAYILANLAR, varsayilan_kopya

ROLLER = {"KANTAR", "KALITE", "YONETICI", "MUHASEBE", "DEPO"}
SINIFLAR = ("1", "2", "3")
STOK_CIKIS_GEREKCELERI = {"SATIS", "SEVK", "FIRE"}


def _yetki(rol: str, izinli: set) -> None:
    if rol not in izinli:
        raise IsKuraliHatasi("YETKISIZ", f"'{rol}' rolü bu işlemi yapamaz")


def _mantiksal(deger, alan: str) -> bool:
    """JSON true/false dışındaki her şeyi reddeder ("false" metni true sayılmasın)."""
    if not isinstance(deger, bool):
        raise IsKuraliHatasi("GECERSIZ_ISTEK", f"'{alan}' true/false olmalıdır")
    return deger


def _gerekli(veri: dict, *alanlar):
    for a in alanlar:
        if a not in veri or veri[a] in (None, ""):
            raise IsKuraliHatasi("GECERSIZ_ISTEK", f"'{a}' alanı zorunludur")


class Sistem:
    def __init__(self, veri_dosyasi: str | None = None, saat=None):
        self._kilit = threading.RLock()
        self._dosya = veri_dosyasi
        self._saat = saat or (lambda: datetime.now(ISTANBUL))
        self.sifirla()
        if self._dosya and os.path.exists(self._dosya):
            self._yukle()

    # ------------------------------------------------------------------ durum
    def sifirla(self):
        with self._kilit:
            self.p = varsayilan_kopya()
            self.ureticiler, self.teslimatlar, self.avanslar, self.odemeler = {}, {}, {}, {}
            self.fiyatlar: list[dict] = []
            self.stok = {s: Decimal("0.0") for s in SINIFLAR}
            self.stok_hareketleri: list[dict] = []
            self.gecmis: list[dict] = []
            self.sayac = {"uretici": 0, "teslimat": 0, "fiyat": 0, "avans": 0, "odeme": 0}

    def _iz(self, kul, rol, nesne, nid, olay, onceki, sonraki, zaman, aciklama=""):
        self.gecmis.append({"zaman": zaman, "kullanici": kul, "rol": rol, "nesne": nesne,
                            "nesne_id": nid, "olay": olay, "onceki": onceki,
                            "sonraki": sonraki, "aciklama": aciklama})

    def _yeni_id(self, tur):
        self.sayac[tur] += 1
        return self.sayac[tur]

    def _bul(self, tablo: dict, nid, ad: str):
        try:
            return tablo[int(nid)]
        except (KeyError, ValueError, TypeError):
            raise IsKuraliHatasi("BULUNAMADI", f"{ad} bulunamadı: {nid}")

    # ------------------------------------------------------------------ parametreler
    def parametreleri_getir(self):
        return dict(self.p)

    def parametreleri_guncelle(self, kul, rol, veri: dict):
        _yetki(rol, {"YONETICI"})
        with self._kilit:
            yeni = dict(self.p)
            for k, v in veri.items():
                if k not in VARSAYILANLAR:
                    raise IsKuraliHatasi("GECERSIZ_PARAMETRE", f"Bilinmeyen parametre: {k}")
                d = ondalik(v, k, "GECERSIZ_PARAMETRE")
                if d < 0 or (k.endswith("ORANI") and d > 100):
                    raise IsKuraliHatasi("GECERSIZ_PARAMETRE", f"Geçersiz değer: {k}={v}")
                yeni[k] = d
            if not (yeni["SINIF1_KAPALI_UST"] <= yeni["SINIF2_KAPALI_UST"] <= yeni["SINIF3_KAPALI_UST"]):
                raise IsKuraliHatasi("GECERSIZ_PARAMETRE", "Sınıf eşikleri artan sırada olmalıdır")
            if yeni["STOPAJ_ORANI"] + yeni["BORSA_TESCIL_ORANI"] + yeni["SGK_KESINTI_ORANI"] > 100:
                raise IsKuraliHatasi("GECERSIZ_PARAMETRE", "Kesinti oranları toplamı %100'ü aşamaz")
            onceki = {k: str(self.p[k]) for k in veri}
            self.p = yeni
            self._iz(kul, rol, "parametre", None, "guncelle", onceki,
                     {k: str(yeni[k]) for k in veri}, self._saat())
            self._kaydet()
            return dict(self.p)

    # ------------------------------------------------------------------ üretici (KURAL-U*)
    def uretici_kaydet(self, kul, rol, v: dict, zaman=None):
        _yetki(rol, {"KANTAR", "YONETICI", "MUHASEBE"})
        _gerekli(v, "tckn", "ad", "soyad")
        tckn = str(v["tckn"]).strip()
        if not tckn_gecerli_mi(tckn):
            raise IsKuraliHatasi("GECERSIZ_TCKN", "T.C. kimlik numarası geçersiz")
        iban = v.get("iban")
        if iban:
            iban = str(iban).replace(" ", "").upper()
            if not iban_gecerli_mi(iban):
                raise IsKuraliHatasi("GECERSIZ_IBAN", "IBAN geçersiz")
        with self._kilit:
            if any(u["tckn"] == tckn for u in self.ureticiler.values()):
                raise IsKuraliHatasi("MUKERRER_URETICI", "Bu TCKN ile kayıtlı üretici var")
            z = zaman_coz(zaman, self._saat())
            uid = self._yeni_id("uretici")
            self.ureticiler[uid] = {
                "id": uid, "tckn": tckn, "ad": str(v["ad"]).strip(), "soyad": str(v["soyad"]).strip(),
                "telefon": v.get("telefon"), "koy_ilce": v.get("koy_ilce"), "iban": iban or None,
                "cks_no": v.get("cks_no"), "kooperatif_ortagi": _mantiksal(v.get("kooperatif_ortagi", False),
                                                                          "kooperatif_ortagi"),
                "durum": "AKTIF", "kayit_zamani": z}
            self._iz(kul, rol, "uretici", uid, "kayit", None, "AKTIF", z)
            self._kaydet()
            return self.ureticiler[uid]

    def uretici_guncelle(self, kul, rol, uid, v: dict, zaman=None):
        _yetki(rol, {"KANTAR", "YONETICI", "MUHASEBE"})
        with self._kilit:
            u = self._bul(self.ureticiler, uid, "Üretici")
            z = zaman_coz(zaman, self._saat())
            # Önce TÜM alanlar doğrulanır, sonra değiştirilir: ön koşul ihlalinde hiçbir şey değişmez (atomiklik)
            if "durum" in v and v["durum"] not in ("AKTIF", "PASIF"):
                raise IsKuraliHatasi("GECERSIZ_ISTEK", "durum AKTIF ya da PASIF olmalıdır")
            if "iban" in v:
                iban = str(v["iban"]).replace(" ", "").upper() if v["iban"] else None
                if iban and not iban_gecerli_mi(iban):
                    raise IsKuraliHatasi("GECERSIZ_IBAN", "IBAN geçersiz")
            if "kooperatif_ortagi" in v:
                _mantiksal(v["kooperatif_ortagi"], "kooperatif_ortagi")
            if "durum" in v:
                self._iz(kul, rol, "uretici", u["id"], "durum", u["durum"], v["durum"], z)
                u["durum"] = v["durum"]
            if "iban" in v:
                self._iz(kul, rol, "uretici", u["id"], "iban", u["iban"], iban, z)
                u["iban"] = iban
            for alan_adi in ("telefon", "koy_ilce", "cks_no", "kooperatif_ortagi"):
                if alan_adi in v and v[alan_adi] != u[alan_adi]:      # KURAL-G4: her alan değişikliği izlenir
                    self._iz(kul, rol, "uretici", u["id"], alan_adi, u[alan_adi], v[alan_adi], z)
                    u[alan_adi] = v[alan_adi]
            self._kaydet()
            return u

    def uretici(self, uid):
        return self._bul(self.ureticiler, uid, "Üretici")

    def ureticiler_listesi(self):
        return list(self.ureticiler.values())

    # ------------------------------------------------------------------ fiyat (KURAL-F*)
    def fiyat_gir(self, kul, rol, v: dict, zaman=None):
        _yetki(rol, {"YONETICI"})
        _gerekli(v, "tarih", "sinif", "fiyat")
        sinif = str(v["sinif"])
        if sinif not in SINIFLAR:
            raise IsKuraliHatasi("GECERSIZ_FIYAT", "sinif 1, 2 ya da 3 olmalıdır")
        fiyat = ondalik(v["fiyat"], "fiyat", "GECERSIZ_FIYAT")
        if fiyat <= 0:
            raise IsKuraliHatasi("GECERSIZ_FIYAT", "Fiyat sıfırdan büyük olmalıdır")
        fiyat = tl_yuvarla(fiyat)
        tarih = str(v["tarih"])
        try:
            gun = datetime.fromisoformat(tarih).date()
        except ValueError:
            raise IsKuraliHatasi("GECERSIZ_FIYAT", "tarih YYYY-AA-GG biçiminde olmalıdır")
        giris = zaman_coz(zaman, self._saat())
        with self._kilit:
            ayni = [f for f in self.fiyatlar if f["tarih"] == gun.isoformat() and f["sinif"] == sinif]
            # KURAL-F1/F2: günün ilk fiyatı varsayılan olarak 00:00'dan, sonraki sürümler GİRİŞ ANINDAN geçerlidir
            if v.get("gecerlilik_baslangic"):
                gecerlilik = zaman_coz(v["gecerlilik_baslangic"], self._saat())
            elif not ayni:
                gecerlilik = datetime(gun.year, gun.month, gun.day, tzinfo=ISTANBUL)
            else:
                gecerlilik = giris
            if gecerlilik.date() != gun:
                raise IsKuraliHatasi("GECERSIZ_FIYAT", "Geçerlilik başlangıcı fiyatın gününe ait olmalıdır "
                                     "(günün sonraki fiyatları için başlangıç açıkça verilmelidir)")
            if ayni and gecerlilik <= max(f["gecerlilik"] for f in ayni):
                raise IsKuraliHatasi("FIYAT_SIRASI_GECERSIZ",
                                     "Geçerlilik başlangıcı o günün son fiyatından sonra olmalıdır")
            if ayni and giris.date() == gun and gecerlilik < giris:
                raise IsKuraliHatasi("FIYAT_SIRASI_GECERSIZ",
                                     "Fiyat güncellemesi geriye dönük olamaz (giriş anından önce başlayamaz)")
            fid = self._yeni_id("fiyat")
            kayit = {"id": fid, "sira": fid, "tarih": gun.isoformat(), "sinif": sinif, "fiyat": fiyat,
                     "gecerlilik": gecerlilik, "giren": kul, "giris_zamani": giris}
            self.fiyatlar.append(kayit)
            self._iz(kul, rol, "fiyat", fid, "giris", None, str(fiyat), kayit["giris_zamani"])
            # KURAL-F3: fiyat bekleyen teslimatlar fiyatlanır
            for t in self.teslimatlar.values():
                if t["durum"] == "FIYAT_BEKLIYOR" and t["sinif"] == sinif \
                        and t["brut_zamani"].date() == gun:
                    self._fiyatla(t, "SISTEM", "SISTEM", kayit["giris_zamani"])
            self._kaydet()
            return kayit

    def fiyat_listesi(self, tarih=None):
        return [f for f in self.fiyatlar if tarih is None or f["tarih"] == tarih]

    def _fiyatla(self, t, kul, rol, z):
        f = alan.uygulanacak_fiyat(self.fiyatlar, t["brut_zamani"], t["sinif"])
        onceki = t["durum"]
        if f is None:
            t.update(durum="FIYAT_BEKLIYOR", fiyat_id=None, birim_fiyat=None, tutar=None)
        else:
            t.update(durum="FIYATLANDI", fiyat_id=f["id"], birim_fiyat=f["fiyat"],
                     tutar=alan.teslimat_tutari(t["odemeye_esas_kg"], f["fiyat"]))
        if onceki != t["durum"] or f is not None:
            self._iz(kul, rol, "teslimat", t["id"], "fiyat", onceki, t["durum"], z,
                     f"fiyat_id={f['id'] if f else None}")

    # ------------------------------------------------------------------ teslimat (KURAL-K*, Q*)
    def teslimat_ac(self, kul, rol, v: dict, zaman=None):
        _yetki(rol, {"KANTAR"})
        _gerekli(v, "uretici_id")
        with self._kilit:
            u = self._bul(self.ureticiler, v["uretici_id"], "Üretici")
            if u["durum"] != "AKTIF":
                raise IsKuraliHatasi("URETICI_PASIF", "Pasif üretici için teslimat açılamaz")
            z = zaman_coz(zaman, self._saat())
            tid = self._yeni_id("teslimat")
            t = {"id": tid, "fis_no": f"T-{z.year}-{tid:06d}", "uretici_id": u["id"],
                 "plaka": v.get("plaka"), "durum": "ACIK", "acilis_zamani": z,
                 "brut_kg": None, "brut_zamani": None, "dara_kg": None, "dara_zamani": None,
                 "cuval_adedi": None, "net_kg": None, "kalite": None, "kalite_giren": None,
                 "sinif": None, "red_nedenleri": [], "kesinti_orani": None, "fire_kg": None,
                 "odemeye_esas_kg": None, "fiyat_id": None, "birim_fiyat": None, "tutar": None,
                 "onaylayan": None, "onay_zamani": None, "odeme_id": None, "iptal_gerekcesi": None}
            self.teslimatlar[tid] = t
            self._iz(kul, rol, "teslimat", tid, "ac", None, "ACIK", z)
            self._kaydet()
            return t

    def brut_tartim(self, kul, rol, tid, v: dict, zaman=None):
        _yetki(rol, {"KANTAR"})
        _gerekli(v, "kg")
        with self._kilit:
            t = self._bul(self.teslimatlar, tid, "Teslimat")
            teslimat_gecis_kontrol("brut_tartim", t["durum"], "BRUT_TARTILDI")
            kg = kg_yuvarla(ondalik(v["kg"], "kg", "GECERSIZ_TARTIM"))   # önce yuvarla, sonra doğrula
            if not (Decimal(0) < kg <= self.p["KANTAR_AZAMI_KG"]):
                raise IsKuraliHatasi("GECERSIZ_TARTIM", "Brüt ağırlık 0'dan büyük ve kantar kapasitesi içinde olmalı")
            z = zaman_coz(zaman, self._saat())
            t.update(brut_kg=kg_yuvarla(kg), brut_zamani=z, durum="BRUT_TARTILDI")
            self._iz(kul, rol, "teslimat", t["id"], "brut_tartim", "ACIK", "BRUT_TARTILDI", z, str(kg))
            self._kaydet()
            return t

    def dara_tartim(self, kul, rol, tid, v: dict, zaman=None):
        _yetki(rol, {"KANTAR"})
        _gerekli(v, "kg")
        with self._kilit:
            t = self._bul(self.teslimatlar, tid, "Teslimat")
            teslimat_gecis_kontrol("dara_tartim", t["durum"], "TARTILDI")
            dara = kg_yuvarla(ondalik(v["kg"], "kg", "GECERSIZ_TARTIM"))
            c = v.get("cuval_adedi", 0)
            if isinstance(c, bool) or not (isinstance(c, int) or (isinstance(c, str) and c.strip().lstrip("-").isdigit())):
                raise IsKuraliHatasi("GECERSIZ_TARTIM", "cuval_adedi tam sayı olmalıdır (1.5 ya da true kabul edilmez)")
            cuval = int(c)
            z = zaman_coz(zaman, self._saat())
            if z < t["brut_zamani"]:
                raise IsKuraliHatasi("GECERSIZ_TARTIM", "Dara tartımı brüt tartımdan önce olamaz")
            net = alan.net_agirlik(t["brut_kg"], dara, cuval, self.p)
            t.update(dara_kg=kg_yuvarla(dara), dara_zamani=z, cuval_adedi=cuval, net_kg=net,
                     durum="TARTILDI")
            self._iz(kul, rol, "teslimat", t["id"], "dara_tartim", "BRUT_TARTILDI", "TARTILDI", z,
                     f"net={net}")
            self._kaydet()
            return t

    def kalite_gir(self, kul, rol, tid, v: dict, zaman=None):
        _yetki(rol, {"KALITE"})
        _gerekli(v, "nem", "yabanci_madde", "kapali_oran", "aflatoksin_supheli")
        with self._kilit:
            t = self._bul(self.teslimatlar, tid, "Teslimat")
            if t["durum"] not in {"TARTILDI", "FIYAT_BEKLIYOR", "FIYATLANDI"}:
                raise IsKuraliHatasi("DURUM_GECERSIZ",
                                     f"Teslimat '{t['durum']}' durumundayken kalite girilemez")
            nem = ondalik(v["nem"], "nem", "GECERSIZ_KALITE")
            ym = ondalik(v["yabanci_madde"], "yabanci_madde", "GECERSIZ_KALITE")
            kap = ondalik(v["kapali_oran"], "kapali_oran", "GECERSIZ_KALITE")
            afl = v["aflatoksin_supheli"]        # KURAL-Q1: zorunlu; yokluğu "şüphe yok" sayılmaz
            if not isinstance(afl, bool):
                raise IsKuraliHatasi("GECERSIZ_KALITE", "aflatoksin_supheli true/false olmalıdır")
            sonuc = alan.siniflandir(t["net_kg"], nem, ym, kap, afl, self.p)
            z = zaman_coz(zaman, self._saat())
            onceki = t["durum"]
            t.update(kalite={"nem": nem, "yabanci_madde": ym, "kapali_oran": kap,
                             "aflatoksin_supheli": afl, "zaman": z},
                     kalite_giren=kul, sinif=sonuc.sinif, red_nedenleri=list(sonuc.red_nedenleri),
                     kesinti_orani=sonuc.kesinti_orani, fire_kg=sonuc.fire_kg,
                     odemeye_esas_kg=sonuc.odemeye_esas_kg)
            if sonuc.sinif == "RED":
                teslimat_gecis_kontrol("kalite", onceki, "REDDEDILDI")
                t.update(durum="REDDEDILDI", fiyat_id=None, birim_fiyat=None, tutar=None)
                self._iz(kul, rol, "teslimat", t["id"], "kalite", onceki, "REDDEDILDI", z,
                         ",".join(sonuc.red_nedenleri))
            else:
                self._iz(kul, rol, "teslimat", t["id"], "kalite", onceki, onceki, z,
                         f"sinif={sonuc.sinif}")
                self._fiyatla(t, kul, rol, z)
            self._kaydet()
            return t

    def teslimat_onayla(self, kul, rol, tid, zaman=None):
        _yetki(rol, {"YONETICI"})
        with self._kilit:
            t = self._bul(self.teslimatlar, tid, "Teslimat")
            teslimat_gecis_kontrol("onay", t["durum"], "ONAYLANDI")
            if t["kalite_giren"] == kul:
                raise IsKuraliHatasi("DORT_GOZ_IHLALI", "Kaliteyi giren kişi teslimatı onaylayamaz")
            toplam = sum(self.stok.values(), Decimal("0")) + t["odemeye_esas_kg"]
            if toplam > self.p["DEPO_KAPASITE_KG"]:
                raise IsKuraliHatasi("DEPO_KAPASITESI_ASILDI", "Depo kapasitesi aşılıyor")
            z = zaman_coz(zaman, self._saat())
            t.update(durum="ONAYLANDI", onaylayan=kul, onay_zamani=z)
            self._stok_hareket(t["sinif"], t["odemeye_esas_kg"], "GIRIS", f"teslimat:{t['fis_no']}", kul, z)
            self._iz(kul, rol, "teslimat", t["id"], "onay", "FIYATLANDI", "ONAYLANDI", z)
            self._kaydet()
            return t

    def teslimat_iptal(self, kul, rol, tid, v: dict, zaman=None):
        _yetki(rol, {"KANTAR", "YONETICI"})
        gerekce = str(v.get("gerekce") or "").strip()
        if not gerekce:
            raise IsKuraliHatasi("GEREKCE_ZORUNLU", "İptal gerekçesi zorunludur")
        with self._kilit:
            t = self._bul(self.teslimatlar, tid, "Teslimat")
            teslimat_gecis_kontrol("iptal", t["durum"], "IPTAL")
            z = zaman_coz(zaman, self._saat())
            if t["durum"] == "ONAYLANDI":
                _yetki(rol, {"YONETICI"})
                if self.stok[t["sinif"]] < t["odemeye_esas_kg"]:
                    raise IsKuraliHatasi("YETERSIZ_STOK", "Stok, iptal edilecek miktarı karşılamıyor")
                self._stok_hareket(t["sinif"], -t["odemeye_esas_kg"], "IPTAL_TERS_KAYIT",
                                   f"teslimat:{t['fis_no']}", kul, z)
            onceki = t["durum"]
            t.update(durum="IPTAL", iptal_gerekcesi=gerekce)
            self._iz(kul, rol, "teslimat", t["id"], "iptal", onceki, "IPTAL", z, gerekce)
            self._kaydet()
            return t

    def teslimat(self, tid):
        return self._bul(self.teslimatlar, tid, "Teslimat")

    def teslimat_listesi(self, uretici_id=None, durum=None, tarih=None):
        out = []
        for t in self.teslimatlar.values():
            if uretici_id is not None and str(t["uretici_id"]) != str(uretici_id):
                continue
            if durum and t["durum"] != durum:
                continue
            if tarih and (t["brut_zamani"] is None or t["brut_zamani"].date().isoformat() != tarih):
                continue
            out.append(t)
        return out

    def gecmis_listesi(self, nesne, nid):
        return [g for g in self.gecmis if g["nesne"] == nesne and str(g["nesne_id"]) == str(nid)]

    # ------------------------------------------------------------------ stok (KURAL-S*)
    def _stok_hareket(self, sinif, kg, tur, aciklama, kul, z):
        yeni = self.stok[sinif] + kg
        if yeni < 0:  # değişmez: stok negatif olamaz
            raise IsKuraliHatasi("YETERSIZ_STOK", f"Sınıf {sinif} stoku yetersiz")
        self.stok[sinif] = yeni
        self.stok_hareketleri.append({"zaman": z, "sinif": sinif, "kg": kg, "tur": tur,
                                      "aciklama": aciklama, "kullanici": kul, "bakiye": yeni})

    def stok_cikis(self, kul, rol, v: dict, zaman=None):
        _yetki(rol, {"DEPO"})
        _gerekli(v, "sinif", "kg", "gerekce")
        sinif = str(v["sinif"])
        if sinif not in SINIFLAR:
            raise IsKuraliHatasi("GECERSIZ_ISTEK", "sinif 1, 2 ya da 3 olmalıdır")
        if v["gerekce"] not in STOK_CIKIS_GEREKCELERI:
            raise IsKuraliHatasi("GECERSIZ_ISTEK", "gerekce SATIS, SEVK ya da FIRE olmalıdır")
        kg = kg_yuvarla(ondalik(v["kg"], "kg"))
        if kg <= 0:
            raise IsKuraliHatasi("GECERSIZ_ISTEK", "kg sıfırdan büyük olmalıdır")
        with self._kilit:
            z = zaman_coz(zaman, self._saat())
            self._stok_hareket(sinif, -kg, v["gerekce"], v.get("aciklama", ""), kul, z)
            self._kaydet()
            return self.stok_durumu()

    def stok_durumu(self):
        toplam = sum(self.stok.values(), Decimal("0.0"))
        kap = self.p["DEPO_KAPASITE_KG"]
        return {"siniflar": dict(self.stok), "toplam_kg": toplam, "kapasite_kg": kap,
                "doluluk_yuzde": tl_yuvarla(toplam * 100 / kap) if kap else Decimal("0")}

    # ------------------------------------------------------------------ avans (KURAL-A*)
    def avans_ver(self, kul, rol, v: dict, zaman=None):
        _yetki(rol, {"MUHASEBE"})
        _gerekli(v, "uretici_id", "tutar")
        tutar = ondalik(v["tutar"], "tutar", "GECERSIZ_TUTAR")
        if tutar <= 0:
            raise IsKuraliHatasi("GECERSIZ_TUTAR", "Avans tutarı sıfırdan büyük olmalıdır")
        with self._kilit:
            u = self._bul(self.ureticiler, v["uretici_id"], "Üretici")
            z = zaman_coz(zaman, self._saat())
            aid = self._yeni_id("avans")
            a = {"id": aid, "uretici_id": u["id"], "tutar": tl_yuvarla(tutar), "kalan": tl_yuvarla(tutar),
                 "zaman": z, "veren": kul, "aciklama": v.get("aciklama", "")}
            self.avanslar[aid] = a
            self._iz(kul, rol, "avans", aid, "ver", None, str(a["tutar"]), z)
            self._kaydet()
            return a

    def _acik_avanslar(self, uretici_id):
        return sorted((a for a in self.avanslar.values()
                       if a["uretici_id"] == uretici_id and a["kalan"] > 0),
                      key=lambda a: (a["zaman"], a["id"]))

    # ------------------------------------------------------------------ ödeme (KURAL-P*, D*)
    def odeme_hazirla(self, kul, rol, v: dict, zaman=None):
        _yetki(rol, {"MUHASEBE"})
        _gerekli(v, "uretici_id", "yontem")
        yontem = v["yontem"]
        if yontem not in ("HAVALE", "NAKIT"):
            raise IsKuraliHatasi("GECERSIZ_ISTEK", "yontem HAVALE ya da NAKIT olmalıdır")
        with self._kilit:
            u = self._bul(self.ureticiler, v["uretici_id"], "Üretici")
            if v.get("teslimat_idler"):
                secilen = []
                for tid in v["teslimat_idler"]:
                    t = self._bul(self.teslimatlar, tid, "Teslimat")
                    if t["uretici_id"] != u["id"]:
                        raise IsKuraliHatasi("TESLIMAT_BASKA_URETICININ",
                                             f"{t['fis_no']} bu üreticiye ait değil")
                    if t["durum"] != "ONAYLANDI":
                        raise IsKuraliHatasi("DURUM_GECERSIZ",
                                             f"{t['fis_no']} '{t['durum']}' durumunda; ödenemez")
                    if t not in secilen:
                        secilen.append(t)
            else:
                secilen = [t for t in self.teslimatlar.values()
                           if t["uretici_id"] == u["id"] and t["durum"] == "ONAYLANDI"]
            if not secilen:
                raise IsKuraliHatasi("ODENECEK_TESLIMAT_YOK", "Ödenecek onaylı teslimat yok")
            h = alan.odeme_hesapla([t["tutar"] for t in secilen], self._acik_avanslar(u["id"]), self.p)
            if h["odenecek_tutar"] == 0:
                yontem = "MAHSUP"
            elif yontem == "HAVALE" and not u["iban"]:
                raise IsKuraliHatasi("IBAN_YOK", "Havale için üreticinin IBAN'ı kayıtlı olmalıdır")
            elif yontem == "NAKIT" and h["odenecek_tutar"] > self.p["NAKIT_ODEME_UST_LIMIT"]:
                raise IsKuraliHatasi("NAKIT_LIMIT_ASILDI",
                                     f"Nakit ödeme üst sınırı {self.p['NAKIT_ODEME_UST_LIMIT']} TL")
            z = zaman_coz(zaman, self._saat())
            oid = self._yeni_id("odeme")
            for m in h["avans_mahsuplari"]:          # mahsuplar bu ödemeye ayrılır
                self.avanslar[m["avans_id"]]["kalan"] -= m["tutar"]
            for t in secilen:
                teslimat_gecis_kontrol("odemeye_al", t["durum"], "ODEMEDE")
                t.update(durum="ODEMEDE", odeme_id=oid)
                self._iz(kul, rol, "teslimat", t["id"], "odemeye_al", "ONAYLANDI", "ODEMEDE", z, f"odeme={oid}")
            o = {"id": oid, "makbuz_no": f"M-{z.year}-{oid:06d}", "uretici_id": u["id"],
                 "teslimat_idler": [t["id"] for t in secilen], "yontem": yontem,
                 "iban": u["iban"] if yontem == "HAVALE" else None, "durum": "HAZIRLANDI",
                 "hazirlayan": kul, "hazirlanma_zamani": z, "onaylayan": None,
                 "sonuc_aciklamasi": None, **h}
            self.odemeler[oid] = o
            self._iz(kul, rol, "odeme", oid, "hazirla", None, "HAZIRLANDI", z, str(h["odenecek_tutar"]))
            self._kaydet()
            return o

    def odeme_islem(self, kul, rol, oid, olay: str, v: dict | None = None, zaman=None):
        v = v or {}
        izin = {"onay": {"YONETICI"}, "gonder": {"MUHASEBE"}, "sonuc": {"MUHASEBE"},
                "iptal": {"YONETICI", "MUHASEBE"}}[olay]
        _yetki(rol, izin)
        with self._kilit:
            o = self._bul(self.odemeler, oid, "Ödeme")
            if olay == "sonuc":
                if not isinstance(v.get("basarili"), bool):
                    raise IsKuraliHatasi("GECERSIZ_ISTEK", "'basarili' true/false olmalıdır")
                olay_adi = "basarili" if v["basarili"] else "basarisiz"
            else:
                olay_adi = olay
            yeni = odeme_gecis(olay_adi, o["durum"])
            if olay == "onay" and o["hazirlayan"] == kul:
                raise IsKuraliHatasi("DORT_GOZ_IHLALI", "Ödemeyi hazırlayan kişi onaylayamaz")
            z = zaman_coz(zaman, self._saat())
            onceki = o["durum"]
            if yeni == "TAMAMLANDI":
                for tid in o["teslimat_idler"]:
                    t = self.teslimatlar[tid]
                    teslimat_gecis_kontrol("odeme_tamam", t["durum"], "ODENDI")
                    t["durum"] = "ODENDI"
                    self._iz(kul, rol, "teslimat", tid, "odeme_tamam", "ODEMEDE", "ODENDI", z)
            elif yeni == "IPTAL":
                for tid in o["teslimat_idler"]:
                    t = self.teslimatlar[tid]
                    teslimat_gecis_kontrol("odeme_iptal", t["durum"], "ONAYLANDI")
                    t.update(durum="ONAYLANDI", odeme_id=None)
                    self._iz(kul, rol, "teslimat", tid, "odeme_iptal", "ODEMEDE", "ONAYLANDI", z)
                for m in o["avans_mahsuplari"]:     # ayrılan mahsuplar geri bırakılır
                    self.avanslar[m["avans_id"]]["kalan"] += m["tutar"]
            if olay == "onay":
                o["onaylayan"] = kul
            if v.get("aciklama"):
                o["sonuc_aciklamasi"] = v["aciklama"]
            o["durum"] = yeni
            self._iz(kul, rol, "odeme", o["id"], olay_adi, onceki, yeni, z, v.get("aciklama", ""))
            self._kaydet()
            return o

    def odeme(self, oid):
        return self._bul(self.odemeler, oid, "Ödeme")

    def makbuz(self, oid):
        """KURAL-P6: müstahsil makbuzu dökümü (yalnızca TAMAMLANDI ödemeler için)."""
        o = self.odeme(oid)
        if o["durum"] != "TAMAMLANDI":
            raise IsKuraliHatasi("DURUM_GECERSIZ", "Makbuz yalnızca tamamlanan ödeme için üretilir")
        u = self.ureticiler[o["uretici_id"]]
        satirlar = [{"fis_no": t["fis_no"], "tarih": t["brut_zamani"].date().isoformat(),
                     "sinif": t["sinif"], "odemeye_esas_kg": t["odemeye_esas_kg"],
                     "birim_fiyat": t["birim_fiyat"], "tutar": t["tutar"]}
                    for t in (self.teslimatlar[i] for i in o["teslimat_idler"])]
        return {"makbuz_no": o["makbuz_no"], "uretici": f"{u['ad']} {u['soyad']}", "tckn": u["tckn"],
                "satirlar": satirlar, "brut_tutar": o["brut_tutar"], "kesintiler": o["kesintiler"],
                "avans_mahsup_toplam": o["avans_mahsup_toplam"], "odenen_tutar": o["odenecek_tutar"],
                "yontem": o["yontem"]}

    # ------------------------------------------------------------------ raporlar (KURAL-R*)
    def gunluk_rapor(self, tarih: str):
        onayli = {"ONAYLANDI", "ODEMEDE", "ODENDI"}
        gunun = [t for t in self.teslimatlar.values()
                 if t["brut_zamani"] is not None and t["brut_zamani"].date().isoformat() == tarih]
        kabul = [t for t in gunun if t["durum"] in onayli]
        siniflar = {}
        for s in SINIFLAR:
            ts = [t for t in kabul if t["sinif"] == s]
            siniflar[s] = {"adet": len(ts),
                           "odemeye_esas_kg": sum((t["odemeye_esas_kg"] for t in ts), Decimal("0.0")),
                           "brut_tutar": sum((t["tutar"] for t in ts), Decimal("0.00"))}
        return {"tarih": tarih, "onayli_teslimat_sayisi": len(kabul),
                "toplam_net_kg": sum((t["net_kg"] for t in kabul), Decimal("0.0")),
                "toplam_odemeye_esas_kg": sum((t["odemeye_esas_kg"] for t in kabul), Decimal("0.0")),
                "toplam_brut_tutar": sum((t["tutar"] for t in kabul), Decimal("0.00")),
                "siniflar": siniflar,
                "reddedilen_sayisi": sum(1 for t in gunun if t["durum"] == "REDDEDILDI"),
                "iptal_sayisi": sum(1 for t in gunun if t["durum"] == "IPTAL")}

    def uretici_ekstresi(self, uid):
        u = self.uretici(uid)
        ts = [t for t in self.teslimatlar.values() if t["uretici_id"] == u["id"]]
        av = [a for a in self.avanslar.values() if a["uretici_id"] == u["id"]]
        od = [o for o in self.odemeler.values() if o["uretici_id"] == u["id"]]
        tamam = [o for o in od if o["durum"] == "TAMAMLANDI"]
        mahsup_kesin = sum((m["tutar"] for o in tamam for m in o["avans_mahsuplari"]), Decimal("0.00"))
        return {"uretici": u, "teslimatlar": ts, "avanslar": av, "odemeler": od,
                "toplam_hak_edis": sum((t["tutar"] for t in ts if t["durum"] in
                                        {"ONAYLANDI", "ODEMEDE", "ODENDI"}), Decimal("0.00")),
                "toplam_avans": sum((a["tutar"] for a in av), Decimal("0.00")),
                "kalan_avans_borcu": sum((a["tutar"] for a in av), Decimal("0.00")) - mahsup_kesin,
                # henüz tamamlanmamış (etkin) ödemelere ayrılmış mahsup: kalan_avans_borcu = acik_avans + ayrilan
                "ayrilmis_avans_mahsubu": sum((m["tutar"] for o in od if o["durum"] not in ("TAMAMLANDI", "IPTAL")
                                               for m in o["avans_mahsuplari"]), Decimal("0.00")),
                "acik_avans_bakiyesi": sum((a["kalan"] for a in av), Decimal("0.00")),
                "toplam_odenen": sum((o["odenecek_tutar"] for o in tamam), Decimal("0.00"))}

    # ------------------------------------------------------------------ kalıcılık (ADR-005)
    def _kaydet(self):
        if not self._dosya:
            return
        veri = {k: getattr(self, k) for k in ("p", "ureticiler", "teslimatlar", "avanslar", "odemeler",
                                              "fiyatlar", "stok", "stok_hareketleri", "gecmis", "sayac")}
        gecici = self._dosya + ".tmp"
        with open(gecici, "w", encoding="utf-8") as f:
            json.dump(veri, f, ensure_ascii=False, default=_kodla, indent=1)
        os.replace(gecici, self._dosya)  # atomik yazma

    def _yukle(self):
        with open(self._dosya, encoding="utf-8") as f:
            veri = json.load(f, object_hook=_coz)
        for k in ("ureticiler", "teslimatlar", "avanslar", "odemeler"):
            setattr(self, k, {int(i): v for i, v in veri[k].items()})
        for k in ("p", "fiyatlar", "stok", "stok_hareketleri", "gecmis", "sayac"):
            setattr(self, k, veri[k])


def _kodla(o):
    if isinstance(o, Decimal):
        return {"$d": str(o)}
    if isinstance(o, datetime):
        return {"$t": o.isoformat()}
    raise TypeError(type(o))


def _coz(d):
    if set(d) == {"$d"}:
        return Decimal(d["$d"])
    if set(d) == {"$t"}:
        return datetime.fromisoformat(d["$t"])
    return d
