"""Durum makineleri (bkz. 02_Spesifikasyon/09_Durum_Makineleri.md).

Geçiş tabloları spesifikasyondaki diyagramların birebir karşılığıdır;
tablo dışındaki her geçiş DURUM_GECERSIZ hatası verir.
"""
from .hatalar import IsKuraliHatasi

# ------------------------------------------------------------ Teslimat
TESLIMAT_GECISLERI = {
    # olay                : {kaynak durumlar}           -> hedef (hedef servis içinde belirlenir)
    "brut_tartim":        {"ACIK"},
    "dara_tartim":        {"BRUT_TARTILDI"},
    "kalite":             {"TARTILDI", "FIYAT_BEKLIYOR", "FIYATLANDI"},
    "fiyat_geldi":        {"FIYAT_BEKLIYOR"},
    "onay":               {"FIYATLANDI"},
    "odemeye_al":         {"ONAYLANDI"},
    "odeme_iptal":        {"ODEMEDE"},
    "odeme_tamam":        {"ODEMEDE"},
    "iptal":              {"ACIK", "BRUT_TARTILDI", "TARTILDI", "FIYAT_BEKLIYOR",
                           "FIYATLANDI", "ONAYLANDI"},
}
TESLIMAT_HEDEF = {
    "brut_tartim": {"BRUT_TARTILDI"},
    "dara_tartim": {"TARTILDI"},
    "kalite": {"REDDEDILDI", "FIYAT_BEKLIYOR", "FIYATLANDI"},
    "fiyat_geldi": {"FIYATLANDI"},
    "onay": {"ONAYLANDI"},
    "odemeye_al": {"ODEMEDE"},
    "odeme_iptal": {"ONAYLANDI"},
    "odeme_tamam": {"ODENDI"},
    "iptal": {"IPTAL"},
}
TESLIMAT_SON_DURUMLAR = {"REDDEDILDI", "ODENDI", "IPTAL"}

# ------------------------------------------------------------ Ödeme
ODEME_GECISLERI = {
    "onay":    ({"HAZIRLANDI"}, "ONAYLANDI"),
    "gonder":  ({"ONAYLANDI", "BASARISIZ"}, "GONDERILDI"),
    "basarili": ({"GONDERILDI"}, "TAMAMLANDI"),
    "basarisiz": ({"GONDERILDI"}, "BASARISIZ"),
    "iptal":   ({"HAZIRLANDI", "ONAYLANDI", "BASARISIZ"}, "IPTAL"),
}
ODEME_SON_DURUMLAR = {"TAMAMLANDI", "IPTAL"}


def teslimat_gecis_kontrol(olay: str, mevcut: str, hedef: str) -> None:
    if mevcut not in TESLIMAT_GECISLERI[olay] or hedef not in TESLIMAT_HEDEF[olay]:
        raise IsKuraliHatasi("DURUM_GECERSIZ",
                             f"Teslimat '{mevcut}' durumundayken '{olay}' yapılamaz")


def odeme_gecis(olay: str, mevcut: str) -> str:
    kaynaklar, hedef = ODEME_GECISLERI[olay]
    if mevcut not in kaynaklar:
        raise IsKuraliHatasi("DURUM_GECERSIZ", f"Ödeme '{mevcut}' durumundayken '{olay}' yapılamaz")
    return hedef
