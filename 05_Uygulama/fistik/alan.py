"""Saf alan (domain) hesapları: yan etkisiz, veritabanından ve HTTP'den bağımsız.

Her fonksiyonun başında hangi iş kuralını gerçekleştirdiği yazar
(bkz. 02_Spesifikasyon/05_Is_Kurallari.md). Ön koşul / son koşul ve
değişmezler için bkz. 02_Spesifikasyon/10_Sozlesmeler.md.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from decimal import Decimal, ROUND_HALF_UP

from .hatalar import IsKuraliHatasi

# KURAL-G1: Türkiye 2016'dan beri yaz saati uygulamıyor; sabit UTC+03:00 (ADR-006).
ISTANBUL = timezone(timedelta(hours=3), name="Europe/Istanbul")

KG = Decimal("0.1")
KURUS = Decimal("0.01")
YUZ = Decimal("100")


# ---------------------------------------------------------------- yuvarlama (KURAL-G2)
def kg_yuvarla(x: Decimal) -> Decimal:
    return x.quantize(KG, rounding=ROUND_HALF_UP)


def tl_yuvarla(x: Decimal) -> Decimal:
    return x.quantize(KURUS, rounding=ROUND_HALF_UP)


def ondalik(deger, alan: str, kod: str = "GECERSIZ_ISTEK") -> Decimal:
    """JSON'dan gelen sayı ya da metni Decimal'e çevirir; float hatasını önler (ADR-003)."""
    if isinstance(deger, bool) or deger is None:
        raise IsKuraliHatasi(kod, f"'{alan}' sayısal olmalıdır")
    try:
        d = Decimal(str(deger).replace(",", "."))
    except Exception:
        raise IsKuraliHatasi(kod, f"'{alan}' sayısal olmalıdır")
    if not d.is_finite():
        raise IsKuraliHatasi(kod, f"'{alan}' sonlu bir sayı olmalıdır")
    return d


def zaman_coz(deger: str | None, simdi: datetime) -> datetime:
    """ISO-8601 zamanı İstanbul saatine çevirir; saat dilimi yoksa İstanbul kabul edilir."""
    if deger is None:
        return simdi.astimezone(ISTANBUL)
    try:
        z = datetime.fromisoformat(str(deger))
    except ValueError:
        raise IsKuraliHatasi("GECERSIZ_ISTEK", f"Geçersiz zaman: {deger}")
    if z.tzinfo is None:
        z = z.replace(tzinfo=ISTANBUL)
    return z.astimezone(ISTANBUL)


# ---------------------------------------------------------------- kantar (KURAL-K2, K3)
def net_agirlik(brut: Decimal, dara: Decimal, cuval_adedi: int, p: dict) -> Decimal:
    """Ön koşul: 0 < dara < brüt <= KANTAR_AZAMI_KG, çuval adedi >= 0.
    Son koşul: dönen net >= ASGARI_NET_KG."""
    if not (Decimal(0) < dara < brut <= p["KANTAR_AZAMI_KG"]):
        raise IsKuraliHatasi("GECERSIZ_TARTIM",
                             "Tartım değerleri 0 < dara < brüt <= kantar kapasitesi koşulunu sağlamalı")
    if cuval_adedi < 0:
        raise IsKuraliHatasi("GECERSIZ_TARTIM", "Çuval adedi negatif olamaz")
    net = kg_yuvarla(brut - dara - Decimal(cuval_adedi) * p["CUVAL_DARA_KG"])
    if net < p["ASGARI_NET_KG"]:
        raise IsKuraliHatasi("GECERSIZ_TARTIM", f"Net ağırlık en az {p['ASGARI_NET_KG']} kg olmalıdır")
    return net


# ---------------------------------------------------------------- kalite (KURAL-Q1..Q4)
@dataclass(frozen=True)
class KaliteSonucu:
    sinif: str          # "1" | "2" | "3" | "RED"
    kesinti_orani: Decimal
    fire_kg: Decimal
    odemeye_esas_kg: Decimal
    red_nedenleri: tuple


def oran_dogrula(x: Decimal, alan: str) -> Decimal:
    if x < 0 or x > YUZ:
        raise IsKuraliHatasi("GECERSIZ_KALITE", f"'{alan}' 0 ile 100 arasında olmalıdır")
    return x


def siniflandir(net: Decimal, nem: Decimal, yabanci: Decimal, kapali: Decimal,
                aflatoksin: bool, p: dict) -> KaliteSonucu:
    for deger, ad in ((nem, "nem"), (yabanci, "yabanci_madde"), (kapali, "kapali_oran")):
        oran_dogrula(deger, ad)
    nedenler = []
    if nem > p["NEM_RED_ESIGI"]:
        nedenler.append("NEM")
    if yabanci > p["YABANCI_MADDE_RED_ESIGI"]:
        nedenler.append("YABANCI_MADDE")
    if kapali > p["SINIF3_KAPALI_UST"]:
        nedenler.append("KAPALI_ORAN")
    if aflatoksin:
        nedenler.append("AFLATOKSIN")
    if nedenler:
        return KaliteSonucu("RED", Decimal("0"), Decimal("0.0"), Decimal("0.0"), tuple(nedenler))

    if kapali <= p["SINIF1_KAPALI_UST"]:
        sinif = "1"
    elif kapali <= p["SINIF2_KAPALI_UST"]:
        sinif = "2"
    else:
        sinif = "3"
    oran = yabanci + max(Decimal(0), nem - p["NEM_TOLERANS"])
    fire = kg_yuvarla(net * oran / YUZ)
    return KaliteSonucu(sinif, oran, fire, kg_yuvarla(net - fire), ())


# ---------------------------------------------------------------- fiyat (KURAL-F2, F3)
def uygulanacak_fiyat(fiyatlar: list[dict], tartim_zamani: datetime, sinif: str):
    """fiyatlar: {'tarih','sinif','fiyat','gecerlilik'} sözlükleri.
    1) Brüt tartımla aynı gün + aynı sınıf, geçerlilik <= tartım zamanı olan en son fiyat.
    2) Yoksa o günün (aynı sınıf) ilk fiyatı (KURAL-F3).
    3) O gün hiç fiyat yoksa None (FIYAT_BEKLIYOR)."""
    gun = tartim_zamani.date().isoformat()
    adaylar = sorted((f for f in fiyatlar if f["tarih"] == gun and f["sinif"] == sinif),
                     key=lambda f: (f["gecerlilik"], f["sira"]))
    if not adaylar:
        return None
    oncekiler = [f for f in adaylar if f["gecerlilik"] <= tartim_zamani]
    return oncekiler[-1] if oncekiler else adaylar[0]


def teslimat_tutari(odemeye_esas_kg: Decimal, fiyat: Decimal) -> Decimal:
    return tl_yuvarla(odemeye_esas_kg * fiyat)  # KURAL-F4


# ---------------------------------------------------------------- ödeme (KURAL-D1, A2, D2)
def yasal_kesintiler(brut: Decimal, p: dict) -> dict:
    return {
        "stopaj": tl_yuvarla(brut * p["STOPAJ_ORANI"] / YUZ),
        "borsa_tescil": tl_yuvarla(brut * p["BORSA_TESCIL_ORANI"] / YUZ),
        "sgk": tl_yuvarla(brut * p["SGK_KESINTI_ORANI"] / YUZ),
    }


def avans_mahsubu(net_hak_edis: Decimal, acik_avanslar: list[dict]) -> list[dict]:
    """FIFO mahsup. acik_avanslar: tarih/sıra'ya göre SIRALI {'id','kalan'}.
    Son koşul: Σ mahsup <= net_hak_edis ve her mahsup <= avansın kalanı."""
    kalan_hak = max(net_hak_edis, Decimal("0.00"))
    sonuc = []
    for a in acik_avanslar:
        if kalan_hak <= 0:
            break
        kullan = min(a["kalan"], kalan_hak)
        if kullan > 0:
            sonuc.append({"avans_id": a["id"], "tutar": kullan})
            kalan_hak -= kullan
    return sonuc


def odeme_hesapla(teslimat_tutarlari: list[Decimal], acik_avanslar: list[dict], p: dict) -> dict:
    brut = tl_yuvarla(sum(teslimat_tutarlari, Decimal("0")))
    kes = yasal_kesintiler(brut, p)
    toplam_kesinti = kes["stopaj"] + kes["borsa_tescil"] + kes["sgk"]
    net_hak = brut - toplam_kesinti
    mahsuplar = avans_mahsubu(net_hak, acik_avanslar)
    mahsup_toplam = sum((m["tutar"] for m in mahsuplar), Decimal("0.00"))
    odenecek = net_hak - mahsup_toplam
    # KURAL-D2 değişmezi: para korunumu
    assert brut == toplam_kesinti + mahsup_toplam + odenecek
    assert odenecek >= 0
    return {"brut_tutar": brut, "kesintiler": kes, "toplam_kesinti": toplam_kesinti,
            "net_hak_edis": net_hak, "avans_mahsuplari": mahsuplar,
            "avans_mahsup_toplam": mahsup_toplam, "odenecek_tutar": odenecek}
