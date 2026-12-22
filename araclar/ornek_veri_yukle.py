"""Çalışan bir sunucuya, yalnızca HTTP arayüzü üzerinden, sözlü savunma / demo için örnek veri yükler.

Kullanım (önce sunucuyu başlatın):
    python 05_Uygulama/calistir.py --test
    python araclar/ornek_veri_yukle.py            # varsayılan http://127.0.0.1:5000
    python araclar/ornek_veri_yukle.py http://127.0.0.1:5050

Yüklenen senaryo (bugünün tarihiyle):
  - 2 üretici (biri IBAN'sız), 3 sınıf için sabah fiyatı, öğlen 1. sınıf fiyat artışı
  - 2. Abdülhamid Han: aynı gün iki teslimat (sabah ve öğleden sonra; farklı fiyat)
  - Yıldırım Beyazıd (IBAN'sız): 20 000 TL avans + onaylı 2. sınıf teslimat; ödeme demoda canlı yapılır
  - 2. Abdülhamid Han'ın ödemesi tamamlanmış, makbuzu alınabilir
"""
import json
import os
import sys
from datetime import datetime, timedelta, timezone

import requests

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "04_Dogrulama_Paketi"))
from yardimci import gecerli_iban, gecerli_tckn  # noqa: E402

URL = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:5000"
KUL = {"KANTAR": "kantar.ali", "KALITE": "kalite.ayse", "YONETICI": "mudur.hasan",
       "YONETICI2": "mudur.yardimcisi.elif", "MUHASEBE": "muhasebe.zeynep", "DEPO": "depo.mehmet"}
TR = timezone(timedelta(hours=3))
BUGUN = datetime.now(TR).date()


def z(saat, dakika=0):
    return datetime(BUGUN.year, BUGUN.month, BUGUN.day, saat, dakika, tzinfo=TR).isoformat()


HESAP_DOSYASI = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "05_Uygulama",
                             "ornek_hesaplar.json")
ANAHTARLAR = {}


def anahtar(rol):
    """Rolün örnek hesabıyla giriş yapar (ADR-016); parolalar hesap_yonet.py ornek ile kurulur."""
    if rol not in ANAHTARLAR:
        with open(HESAP_DOSYASI, encoding="utf-8") as f:
            sifre = json.load(f)[KUL[rol]]["sifre"]
        r = requests.post(URL + "/oturum", json={"kullanici": KUL[rol], "sifre": sifre}, timeout=10)
        if r.status_code != 201:
            raise SystemExit(f"Giriş başarısız ({KUL[rol]}): {r.status_code} {r.text}")
        ANAHTARLAR[rol] = r.json()["anahtar"]
    return ANAHTARLAR[rol]


def istek(yontem, yol, rol, govde=None):
    r = requests.request(yontem, URL + yol, json=govde,
                         headers={"Authorization": "Bearer " + anahtar(rol)}, timeout=10)
    if r.status_code >= 400:
        raise SystemExit(f"{yontem} {yol} -> {r.status_code} {r.text}")
    return r.json()


def ikinci_fiyat_saati():
    simdi = datetime.now(TR)
    saat = max(12, simdi.hour + 1)
    return min(saat, 21)


def teslimat(uid, brut, dara, saat, nem="6", ym="0.5", kapali="5", afla=False, cuval=0):
    t = istek("POST", "/teslimatlar", "KANTAR", {"uretici_id": uid, "plaka": "56 AB 123", "zaman": z(saat)})
    istek("POST", f"/teslimatlar/{t['id']}/brut-tartim", "KANTAR", {"kg": brut, "zaman": z(saat, 5)})
    istek("POST", f"/teslimatlar/{t['id']}/dara-tartim", "KANTAR",
          {"kg": dara, "cuval_adedi": cuval, "zaman": z(saat, 40)})
    return istek("POST", f"/teslimatlar/{t['id']}/kalite", "KALITE",
                 {"nem": nem, "yabanci_madde": ym, "kapali_oran": kapali, "aflatoksin_supheli": afla})


def main():
    requests.get(URL + "/saglik", timeout=3).raise_for_status()
    fatma = istek("POST", "/ureticiler", "KANTAR", {"tckn": gecerli_tckn(), "ad": "2. Abdülhamid", "soyad": "Han",
                  "koy_ilce": "Kurtalan / Siirt", "iban": gecerli_iban(), "telefon": "05320000001"})
    mehmet = istek("POST", "/ureticiler", "MUHASEBE", {"tckn": gecerli_tckn(), "ad": "Yıldırım", "soyad": "Beyazıd",
                   "koy_ilce": "Pervari / Siirt"})
    istek("POST", "/ureticiler", "KANTAR", {"tckn": gecerli_tckn(), "ad": "El", "soyad": "Cezeri",
          "koy_ilce": "Baykan / Siirt", "iban": gecerli_iban(), "telefon": "05320000003"})
    for sinif, fiyat in (("1", "450.00"), ("2", "380.00"), ("3", "300.00")):
        istek("POST", "/fiyatlar", "YONETICI", {"tarih": BUGUN.isoformat(), "sinif": sinif, "fiyat": fiyat,
                                               "gecerlilik_baslangic": z(7)})
    istek("POST", "/avanslar", "MUHASEBE", {"uretici_id": mehmet["id"], "tutar": "20000", "aciklama": "Gübre avansı"})

    t1 = teslimat(fatma["id"], "6200", "1100", 8, nem="7.4", ym="0.8", cuval=0)
    istek("POST", "/fiyatlar", "YONETICI", {"tarih": BUGUN.isoformat(), "sinif": "1", "fiyat": "465.00",
                                           "gecerlilik_baslangic": z(ikinci_fiyat_saati())})
    t2 = teslimat(fatma["id"], "3400", "1050", ikinci_fiyat_saati() + 1, nem="6.5", ym="1.0", cuval=40)
    t4 = teslimat(mehmet["id"], "2800", "900", 11, nem="8.0", ym="1.2", kapali="18")
    for t in (t1, t2, t4):
        istek("POST", f"/teslimatlar/{t['id']}/onay", "YONETICI")
    o = istek("POST", "/odemeler", "MUHASEBE", {"uretici_id": fatma["id"], "yontem": "HAVALE"})
    istek("POST", f"/odemeler/{o['id']}/onay", "YONETICI")
    istek("POST", f"/odemeler/{o['id']}/gonder", "MUHASEBE")
    istek("POST", f"/odemeler/{o['id']}/sonuc", "MUHASEBE", {"basarili": True})
    istek("POST", "/stok/cikis", "DEPO", {"sinif": "1", "kg": "500", "gerekce": "SEVK", "aciklama": "Gaziantep"})
    print("Örnek veri yüklendi:", URL)
    print(f"  2. Abdülhamid Han ödemesi #{o['id']}: brüt {o['brut_tutar']} TL, ödenecek {o['odenecek_tutar']} TL")
    print("  Teslimat 1 birim fiyatı", t1["birim_fiyat"], "/ teslimat 2 birim fiyatı", t2["birim_fiyat"],
          "(aynı gün, farklı tartım anı)")
    print("  Yıldırım Beyazıd: 20 000 TL avans, onaylı 2. sınıf teslimat (ödeme yapılmadı)")


if __name__ == "__main__":
    main()
