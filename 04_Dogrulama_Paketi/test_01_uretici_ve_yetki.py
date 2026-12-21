"""Üretici kaydı (KURAL-U1..U5) ve kimlik/yetki (KURAL-G5). Kabul kriterleri: KK-01..05, KK-42, KK-42b."""
import pytest

from yardimci import gecerli_iban, gecerli_tckn, gecersiz_tckn


def test_KK01_gecerli_tckn_ile_kayit(api):
    r = api.post("/ureticiler", {"tckn": "10000000146", "ad": "Ali", "soyad": "Demir"}, rol="KANTAR")
    assert r.kod == 201
    assert r.json["durum"] == "AKTIF"
    assert api.get(f"/ureticiler/{r.json['id']}").json["tckn"] == "10000000146"


def test_KK02_gecersiz_tckn_reddedilir(api):
    for tckn, hata in [(gecersiz_tckn(), "GECERSIZ_TCKN"), ("01234567890", "GECERSIZ_TCKN"),
                       ("1234567890", "GECERSIZ_TCKN"), ("1234567890a", "GECERSIZ_TCKN"),
                       ("", "GECERSIZ_ISTEK")]:                                  # boş = zorunlu alan eksik (KURAL-G6)
        r = api.post("/ureticiler", {"tckn": tckn, "ad": "A", "soyad": "B"}, rol="KANTAR")
        assert r.kod == 400 and r.hata == hata, (tckn, r)
    assert api.get("/ureticiler").json == []


def test_KK03_mukerrer_tckn(api):
    t = gecerli_tckn()
    assert api.post("/ureticiler", {"tckn": t, "ad": "A", "soyad": "B"}, rol="KANTAR").kod == 201
    r = api.post("/ureticiler", {"tckn": t, "ad": "C", "soyad": "D"}, rol="MUHASEBE")
    assert r.kod == 409 and r.hata == "MUKERRER_URETICI"
    assert len(api.get("/ureticiler").json) == 1


def test_KK04_iban_dogrulamasi(api):
    iyi = gecerli_iban()
    r = api.post("/ureticiler", {"tckn": gecerli_tckn(), "ad": "A", "soyad": "B", "iban": iyi}, rol="KANTAR")
    assert r.kod == 201 and r.json["iban"] == iyi
    bozuk = iyi[:-1] + str((int(iyi[-1]) + 1) % 10)
    for iban in [bozuk, "DE89370400440532013000", "TR12"]:
        r = api.post("/ureticiler", {"tckn": gecerli_tckn(), "ad": "A", "soyad": "B", "iban": iban}, rol="KANTAR")
        assert r.kod == 400 and r.hata == "GECERSIZ_IBAN", (iban, r)


def test_KK05_pasif_uretici_teslimat_acamaz(api):
    u = api.uretici()
    assert api.istek("PATCH", f"/ureticiler/{u['id']}", "YONETICI", {"durum": "PASIF"}).kod == 200
    r = api.post("/teslimatlar", {"uretici_id": u["id"]}, rol="KANTAR")
    assert r.kod == 409 and r.hata == "URETICI_PASIF"
    # tekrar aktifleşince açılabilir
    api.istek("PATCH", f"/ureticiler/{u['id']}", "YONETICI", {"durum": "AKTIF"})
    assert api.post("/teslimatlar", {"uretici_id": u["id"]}, rol="KANTAR").kod == 201


def test_KK42_kimlik_ve_yetki(api):
    r = api.post("/ureticiler", {"tckn": gecerli_tckn(), "ad": "A", "soyad": "B"}, basliksiz=True)
    assert r.kod == 401 and r.hata == "KIMLIK_YOK"
    # yanlış rol: kalite uzmanı fiyat giremez, veri değişmez
    r = api.post("/fiyatlar", {"tarih": "2026-09-15", "sinif": "1", "fiyat": "450"}, rol="KALITE")
    assert r.kod == 403 and r.hata == "YETKISIZ"
    assert api.get("/fiyatlar").json == []
    # depo sorumlusu üretici kaydedemez
    r = api.post("/ureticiler", {"tckn": gecerli_tckn(), "ad": "A", "soyad": "B"}, rol="DEPO")
    assert r.kod == 403 and r.hata == "YETKISIZ"
    assert api.get("/ureticiler").json == []


# Yetki matrisi (05_Is_Kurallari.md §10). Mutasyon testi (M22) tek tek örneklerin yetmediğini,
# her korumalı işlemin YETKİSİZ HER rol için denenmesi gerektiğini gösterdi.
YETKI_MATRISI = [
    # (işlem adı, yetkili roller)
    ("teslimat_onay", {"YONETICI"}),
    ("fiyat_gir", {"YONETICI"}),
    ("parametre_degistir", {"YONETICI"}),
    ("avans_ver", {"MUHASEBE"}),
    ("odeme_hazirla", {"MUHASEBE"}),
    ("stok_cikis", {"DEPO"}),
    ("kalite_gir", {"KALITE"}),
    ("brut_tartim", {"KANTAR"}),
]
TUM_ROLLER = ["KANTAR", "KALITE", "YONETICI", "MUHASEBE", "DEPO"]


def _islem(api, ad, rol):
    """İşlemi verilen rolle dener; işlemin ön koşullarını yetkili rollerle hazırlar."""
    if ad in ("teslimat_onay", "kalite_gir", "brut_tartim"):
        u = api.uretici()
        api.fiyat()
        if ad == "brut_tartim":
            t = api.post("/teslimatlar", {"uretici_id": u["id"], "zaman": "2026-09-15T09:00:00+03:00"},
                         rol="KANTAR").json
            return api.post(f"/teslimatlar/{t['id']}/brut-tartim", {"kg": "12000"}, rol=rol)
        t = api.tartilmis_teslimat(u["id"])
        if ad == "kalite_gir":
            return api.post(f"/teslimatlar/{t['id']}/kalite",
                            {"nem": "6", "yabanci_madde": "0", "kapali_oran": "5", "aflatoksin_supheli": False},
                            rol=rol)
        api.kalite(t["id"])
        return api.post(f"/teslimatlar/{t['id']}/onay", rol=rol)
    if ad == "fiyat_gir":
        return api.post("/fiyatlar", {"tarih": "2026-09-15", "sinif": "1", "fiyat": "450"}, rol=rol)
    if ad == "parametre_degistir":
        return api.istek("PUT", "/parametreler", rol, {"STOPAJ_ORANI": "2"})
    if ad == "avans_ver":
        u = api.uretici()
        return api.post("/avanslar", {"uretici_id": u["id"], "tutar": "100"}, rol=rol)
    if ad == "odeme_hazirla":
        u = api.uretici()
        api.fiyat()
        api.onayli_teslimat(u["id"])
        return api.post("/odemeler", {"uretici_id": u["id"], "yontem": "HAVALE"}, rol=rol)
    if ad == "stok_cikis":
        u = api.uretici()
        api.fiyat()
        api.onayli_teslimat(u["id"])
        return api.post("/stok/cikis", {"sinif": "1", "kg": "10", "gerekce": "SATIS"}, rol=rol)
    raise AssertionError(ad)


@pytest.mark.parametrize("ad,yetkili", YETKI_MATRISI, ids=[a for a, _ in YETKI_MATRISI])
@pytest.mark.parametrize("rol", TUM_ROLLER)
def test_KK42b_yetki_matrisi(api, ad, yetkili, rol):
    r = _islem(api, ad, rol)
    if rol in yetkili:
        assert r.kod in (200, 201), r
    else:
        assert r.kod == 403 and r.hata == "YETKISIZ", r


@pytest.mark.parametrize("yol,govde,rol", [
    ("/ureticiler", {"tckn": "10000000146"}, "KANTAR"),                    # ad/soyad eksik
    ("/fiyatlar", {"tarih": "2026-09-15", "sinif": "1"}, "YONETICI"),       # fiyat eksik
    ("/teslimatlar", {}, "KANTAR"),                                          # üretici eksik
    ("/avanslar", {"uretici_id": 1}, "MUHASEBE"),                            # tutar eksik
    ("/stok/cikis", {"sinif": "1", "gerekce": "SATIS"}, "DEPO"),             # kg eksik
])
def test_KK53_eksik_alan_400_doner_sistem_cokmez(api, yol, govde, rol):
    r = api.post(yol, govde, rol=rol)
    assert r.kod == 400 and r.hata in ("GECERSIZ_ISTEK", "GECERSIZ_TUTAR"), r
    assert api.get("/saglik").kod == 200


# ------------------------------------------------------------------ KK-04b (bağımsız incelemede bulunan hata)
def test_KK04b_gecersiz_guncelleme_hicbir_alani_degistirmez(api):
    """Ön koşul ihlali → hiçbir şey değişmez (10_Sozlesmeler §3): geçerli durum + geçersiz IBAN birlikte
    gönderilirse istek reddedilir ve üretici AKTIF kalır."""
    u = api.uretici()
    r = api.istek("PATCH", f"/ureticiler/{u['id']}", "YONETICI", {"durum": "PASIF", "iban": "TR00"})
    assert r.kod == 400 and r.hata == "GECERSIZ_IBAN"
    g = api.get(f"/ureticiler/{u['id']}").json
    assert g["durum"] == "AKTIF" and g["iban"] == u["iban"]
    assert api.post("/teslimatlar", {"uretici_id": u["id"]}, rol="KANTAR").kod == 201
