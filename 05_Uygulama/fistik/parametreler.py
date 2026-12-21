"""Değiştirilebilir iş parametreleri (bkz. 02_Spesifikasyon/05_Is_Kurallari.md §1, ADR-004).

Hiçbir eşik, oran ya da sınır kodun içine gömülmez; hepsi buradan okunur ve
çalışma anında PUT /parametreler ile (yönetici) değiştirilebilir.
"""
from decimal import Decimal

VARSAYILANLAR = {
    "NEM_TOLERANS": Decimal("7.0"),
    "NEM_RED_ESIGI": Decimal("12.0"),
    "YABANCI_MADDE_RED_ESIGI": Decimal("10.0"),
    "SINIF1_KAPALI_UST": Decimal("10.0"),
    "SINIF2_KAPALI_UST": Decimal("25.0"),
    "SINIF3_KAPALI_UST": Decimal("50.0"),
    "CUVAL_DARA_KG": Decimal("0.5"),
    "KANTAR_AZAMI_KG": Decimal("60000"),
    "ASGARI_NET_KG": Decimal("1.0"),
    "STOPAJ_ORANI": Decimal("2.0"),
    "BORSA_TESCIL_ORANI": Decimal("0.2"),
    "SGK_KESINTI_ORANI": Decimal("0.0"),
    "NAKIT_ODEME_UST_LIMIT": Decimal("7000.00"),
    "DEPO_KAPASITE_KG": Decimal("500000"),
}


def varsayilan_kopya() -> dict:
    return dict(VARSAYILANLAR)
