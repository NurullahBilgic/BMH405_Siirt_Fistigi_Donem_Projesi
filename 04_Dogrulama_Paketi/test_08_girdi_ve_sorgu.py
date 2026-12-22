"""Girdi doğrulama, sorgu süzgeçleri ve arayüz düzeyindeki hatalar (KK-57 … KK-60).

Bu dosya kod kapsamı ölçümünün (araclar/kapsam_olc.py) gösterdiği boşluklardan doğdu: geçerli IBAN
güncellemesi, teslimat sorgu süzgeçleri, TCKN'nin 10. hane sağlaması ve birçok "yanlış tip" dalı hiç
denenmiyordu. Testler yine kara kutudur: yalnızca HTTP üzerinden konuşur.
"""
import pytest

from yardimci import gecerli_iban, gecerli_tckn


def _anlik(api):
    """Hatalı isteğin hiçbir şeyi değiştirmediğini göstermek için sistemin görünen durumu."""
    return (api.get("/stok").json, api.get("/ureticiler").json, api.get("/teslimatlar").json)


# ------------------------------------------------------------------ KK-57
def test_KK57_gecerli_iban_guncellemesi_kaydedilir(api):
    u = api.uretici()
    yeni = gecerli_iban()
    yazim = " ".join(yeni[i:i + 4] for i in range(0, len(yeni), 4)).lower()   # "tr12 3456 ..."
    r = api.istek("PATCH", f"/ureticiler/{u['id']}", "YONETICI", {"iban": yazim})
    assert r.kod == 200, r
    assert api.get(f"/ureticiler/{u['id']}").json["iban"] == yeni

    api.fiyat()
    api.onayli_teslimat(u["id"])
    o = api.post("/odemeler", {"uretici_id": u["id"], "yontem": "HAVALE"}, rol="MUHASEBE")
    assert o.kod == 201 and o.json["iban"] == yeni
    assert api.post(f"/odemeler/{o.json['id']}/iptal", rol="YONETICI").kod == 200

    r = api.istek("PATCH", f"/ureticiler/{u['id']}", "YONETICI", {"kooperatif_ortagi": True, "telefon": "0532"})
    assert r.kod == 200 and r.json["kooperatif_ortagi"] is True and r.json["telefon"] == "0532"
    iz = api.get(f"/ureticiler/{u['id']}/gecmis")
    assert iz.kod == 200, iz
    olaylar = [g["olay"] for g in iz.json]
    assert olaylar[0] == "kayit" and {"iban", "kooperatif_ortagi", "telefon"} <= set(olaylar)
    assert all(g["kullanici"] and g["rol"] for g in iz.json)

    assert api.istek("PATCH", f"/ureticiler/{u['id']}", "YONETICI", {"iban": None}).kod == 200
    r = api.post("/odemeler", {"uretici_id": u["id"], "yontem": "HAVALE"}, rol="MUHASEBE")
    assert r.kod == 409 and r.hata == "IBAN_YOK"


# ------------------------------------------------------------------ KK-58
def test_KK58_teslimat_sorgusu_suzgecleri(api):
    a, b = api.uretici(), api.uretici()
    api.fiyat("2026-09-15")
    api.fiyat("2026-09-16")
    a15 = api.onayli_teslimat(a["id"])
    red = api.tartilmis_teslimat(a["id"])
    assert api.kalite(red["id"], nem="20.0").json["durum"] == "REDDEDILDI"
    a16 = api.onayli_teslimat(a["id"], brut_zaman="2026-09-16T10:00:00+03:00")
    b15 = api.onayli_teslimat(b["id"])
    acik = api.post("/teslimatlar", {"uretici_id": b["id"]}, rol="KANTAR").json

    def idler(**suzgec):
        r = api.get("/teslimatlar", **suzgec)
        assert r.kod == 200, r
        return {t["id"] for t in r.json}

    assert idler(uretici_id=a["id"], durum="ONAYLANDI", tarih="2026-09-15") == {a15["id"]}
    assert idler(uretici_id=a["id"]) == {a15["id"], red["id"], a16["id"]}
    assert idler(durum="REDDEDILDI") == {red["id"]}
    assert idler(tarih="2026-09-15") == {a15["id"], red["id"], b15["id"]}      # açık teslimat güne ait değil
    assert idler(tarih="2026-09-16") == {a16["id"]}
    assert acik["id"] in idler(durum="ACIK")
    assert idler(uretici_id=b["id"], tarih="2026-09-16") == set()

    for yol in ("/teslimatlar/abc", "/teslimatlar/99999", "/ureticiler/abc", "/odemeler/abc"):
        r = api.get(yol)
        assert r.kod == 404 and r.hata == "BULUNAMADI", (yol, r)


# ------------------------------------------------------------------ KK-59
def _tckn_10_hane_bozuk():
    """10. hane sağlaması tutmayan ama 11. hane (ilk 10 hanenin toplamı) tutarlı olan TCKN:
    böylece yalnızca 10. hane kontrolü onu reddedebilir."""
    d = [int(c) for c in gecerli_tckn()]
    d[9] = (d[9] + 1) % 10
    d[10] = sum(d[:10]) % 10
    return "".join(map(str, d))


DURUMLAR = [
    ("uretici_tckn10", 400, "GECERSIZ_TCKN"),
    ("dara_cuval_metin", 400, "GECERSIZ_TARTIM"),
    ("kalite_aflatoksin_metin", 400, "GECERSIZ_KALITE"),
    ("avans_sifir", 400, "GECERSIZ_TUTAR"),
    ("avans_negatif", 400, "GECERSIZ_TUTAR"),
    ("stok_sinif4", 400, "GECERSIZ_ISTEK"),
    ("stok_kg_sifir", 400, "GECERSIZ_ISTEK"),
    ("odeme_yontem_cek", 400, "GECERSIZ_ISTEK"),
    ("odeme_sonuc_metin", 400, "GECERSIZ_ISTEK"),
    ("parametre_kesinti_toplami", 400, "GECERSIZ_PARAMETRE"),
    ("parametre_oran_100_ustu", 400, "GECERSIZ_PARAMETRE"),
    ("parametre_negatif", 400, "GECERSIZ_PARAMETRE"),
    ("uretici_durum_gecersiz", 400, "GECERSIZ_ISTEK"),
    ("fiyat_tarih_bicimi", 400, "GECERSIZ_FIYAT"),
    ("fiyat_sinif_gecersiz", 400, "GECERSIZ_FIYAT"),
    ("brut_yuvarlaninca_sifir", 400, "GECERSIZ_TARTIM"),
    ("dara_cuval_kesirli", 400, "GECERSIZ_TARTIM"),
    ("dara_cuval_true", 400, "GECERSIZ_TARTIM"),
    ("kalite_aflatoksin_eksik", 400, "GECERSIZ_ISTEK"),
    ("uretici_kooperatif_metin", 400, "GECERSIZ_ISTEK"),
    ("stok_kg_yuvarlaninca_sifir", 400, "GECERSIZ_ISTEK"),
    ("brut_kg_nan", 400, "GECERSIZ_TARTIM"),
    ("brut_kg_true", 400, "GECERSIZ_TARTIM"),
    ("zaman_bicimsiz", 400, "GECERSIZ_ISTEK"),
]


@pytest.mark.parametrize("durum,http,kod", DURUMLAR, ids=[d[0] for d in DURUMLAR])
def test_KK59_hatali_girdi_reddedilir_ve_hicbir_sey_degismez(api, durum, http, kod):
    u = api.uretici()
    api.fiyat()
    onayli = api.onayli_teslimat(u["id"])
    tartilmis = api.tartilmis_teslimat(u["id"])
    acik = api.post("/teslimatlar", {"uretici_id": u["id"]}, rol="KANTAR").json
    api.post(f"/teslimatlar/{acik['id']}/brut-tartim", {"kg": "9000"}, rol="KANTAR")
    bos = api.post("/teslimatlar", {"uretici_id": u["id"]}, rol="KANTAR").json      # brüt bekleyen
    odeme = api.post("/odemeler", {"uretici_id": u["id"], "yontem": "HAVALE",
                                   "teslimat_idler": [onayli["id"]]}, rol="MUHASEBE").json
    for olay, rol in (("onay", "YONETICI"), ("gonder", "MUHASEBE")):
        assert api.post(f"/odemeler/{odeme['id']}/{olay}", rol=rol).kod == 200
    once = _anlik(api)
    param_once = api.get("/parametreler").json

    istekler = {
        "uretici_tckn10": lambda: api.post("/ureticiler", {"tckn": _tckn_10_hane_bozuk(), "ad": "A", "soyad": "B"},
                                           rol="KANTAR"),
        "dara_cuval_metin": lambda: api.post(f"/teslimatlar/{acik['id']}/dara-tartim",
                                             {"kg": "4000", "cuval_adedi": "iki"}, rol="KANTAR"),
        "kalite_aflatoksin_metin": lambda: api.post(f"/teslimatlar/{tartilmis['id']}/kalite",
                                                    {"nem": "6", "yabanci_madde": "0", "kapali_oran": "5",
                                                     "aflatoksin_supheli": "evet"}, rol="KALITE"),
        "avans_sifir": lambda: api.post("/avanslar", {"uretici_id": u["id"], "tutar": "0"}, rol="MUHASEBE"),
        "avans_negatif": lambda: api.post("/avanslar", {"uretici_id": u["id"], "tutar": "-5"}, rol="MUHASEBE"),
        "stok_sinif4": lambda: api.post("/stok/cikis", {"sinif": "4", "kg": "1", "gerekce": "SATIS"}, rol="DEPO"),
        "stok_kg_sifir": lambda: api.post("/stok/cikis", {"sinif": "1", "kg": "0", "gerekce": "SATIS"}, rol="DEPO"),
        "odeme_yontem_cek": lambda: api.post("/odemeler", {"uretici_id": u["id"], "yontem": "CEK"}, rol="MUHASEBE"),
        "odeme_sonuc_metin": lambda: api.post(f"/odemeler/{odeme['id']}/sonuc", {"basarili": "evet"},
                                              rol="MUHASEBE"),
        "parametre_kesinti_toplami": lambda: api.istek("PUT", "/parametreler", "YONETICI",
                                                       {"STOPAJ_ORANI": "60", "SGK_KESINTI_ORANI": "50"}),
        "parametre_oran_100_ustu": lambda: api.istek("PUT", "/parametreler", "YONETICI", {"STOPAJ_ORANI": "101"}),
        "parametre_negatif": lambda: api.istek("PUT", "/parametreler", "YONETICI", {"CUVAL_DARA_KG": "-1"}),
        "uretici_durum_gecersiz": lambda: api.istek("PATCH", f"/ureticiler/{u['id']}", "YONETICI",
                                                    {"durum": "SILINDI"}),
        "fiyat_tarih_bicimi": lambda: api.post("/fiyatlar", {"tarih": "15/09/2026", "sinif": "1", "fiyat": "450"}),
        "brut_yuvarlaninca_sifir": lambda: api.post(f"/teslimatlar/{bos['id']}/brut-tartim", {"kg": "0.04"},
                                                    rol="KANTAR"),
        "dara_cuval_kesirli": lambda: api.post(f"/teslimatlar/{acik['id']}/dara-tartim",
                                               {"kg": "4000", "cuval_adedi": 1.5}, rol="KANTAR"),
        "dara_cuval_true": lambda: api.post(f"/teslimatlar/{acik['id']}/dara-tartim",
                                            {"kg": "4000", "cuval_adedi": True}, rol="KANTAR"),
        "kalite_aflatoksin_eksik": lambda: api.post(f"/teslimatlar/{tartilmis['id']}/kalite",
                                                    {"nem": "6", "yabanci_madde": "0", "kapali_oran": "5"},
                                                    rol="KALITE"),
        "uretici_kooperatif_metin": lambda: api.post("/ureticiler", {"tckn": gecerli_tckn(), "ad": "A", "soyad": "B",
                                                                    "kooperatif_ortagi": "false"}, rol="KANTAR"),
        "stok_kg_yuvarlaninca_sifir": lambda: api.post("/stok/cikis", {"sinif": "1", "kg": "0.04",
                                                                       "gerekce": "SATIS"}, rol="DEPO"),
        "brut_kg_nan": lambda: api.post(f"/teslimatlar/{bos['id']}/brut-tartim", {"kg": "NaN"}, rol="KANTAR"),
        "brut_kg_true": lambda: api.post(f"/teslimatlar/{bos['id']}/brut-tartim", {"kg": True}, rol="KANTAR"),
        "zaman_bicimsiz": lambda: api.post(f"/teslimatlar/{bos['id']}/brut-tartim", {"kg": "9000", "zaman": "dün"},
                                           rol="KANTAR"),
        "fiyat_sinif_gecersiz": lambda: api.post("/fiyatlar", {"tarih": "2026-09-15", "sinif": "RED",
                                                               "fiyat": "450"}),
    }
    r = istekler[durum]()
    assert (r.kod, r.hata) == (http, kod), r
    assert r.json.get("mesaj"), "hata yanıtında açıklayıcı mesaj olmalı"
    assert _anlik(api) == once
    assert api.get("/parametreler").json == param_once
    assert api.get(f"/odemeler/{odeme['id']}").json["durum"] == "GONDERILDI"


# ------------------------------------------------------------------ KK-60
def test_KK60_arayuz_duzeyi_hatalar_json_doner(api):
    r = api.get("/boyle-bir-yol-yok")
    assert r.kod == 404 and r.hata == "BULUNAMADI"
    r = api.istek("DELETE", "/teslimatlar", "YONETICI")
    assert r.kod == 405 and r.hata == "GECERSIZ_ISTEK"
    r = api.post("/ureticiler", [{"tckn": gecerli_tckn()}], rol="KANTAR")
    assert r.kod == 400 and r.hata == "GECERSIZ_ISTEK"
    assert api.get("/ureticiler").json == []
    r = api.get("/raporlar/gunluk")
    assert r.kod == 400 and r.hata == "GECERSIZ_ISTEK"
    for y in (api.get("/boyle-bir-yol-yok"), api.istek("DELETE", "/teslimatlar", "YONETICI"),
              api.post("/ureticiler", [{"tckn": gecerli_tckn()}], rol="KANTAR"), api.get("/raporlar/gunluk")):
        assert set(y.json) >= {"hata_kodu", "mesaj"}


# ------------------------------------------------------------------ KK-61
def test_KK61_ekstre_avans_bakiyeleri_tutarli(api):
    u = api.uretici()
    api.fiyat()
    api.post("/avanslar", {"uretici_id": u["id"], "tutar": "1000"}, rol="MUHASEBE")
    api.onayli_teslimat(u["id"])
    e = api.get(f"/ureticiler/{u['id']}/ekstre").json
    assert (e["kalan_avans_borcu"], e["acik_avans_bakiyesi"], e["ayrilmis_avans_mahsubu"]) == \
        ("1000.00", "1000.00", "0.00")
    o = api.post("/odemeler", {"uretici_id": u["id"], "yontem": "HAVALE"}, rol="MUHASEBE").json
    e = api.get(f"/ureticiler/{u['id']}/ekstre").json        # hazırlandı: mahsup ayrıldı ama kesinleşmedi
    assert (e["kalan_avans_borcu"], e["acik_avans_bakiyesi"], e["ayrilmis_avans_mahsubu"]) == \
        ("1000.00", "0.00", "1000.00")
    for olay, rol, g in (("onay", "YONETICI", None), ("gonder", "MUHASEBE", None),
                         ("sonuc", "MUHASEBE", {"basarili": True})):
        assert api.post(f"/odemeler/{o['id']}/{olay}", g, rol=rol).kod == 200
    e = api.get(f"/ureticiler/{u['id']}/ekstre").json
    assert (e["kalan_avans_borcu"], e["acik_avans_bakiyesi"], e["ayrilmis_avans_mahsubu"]) == \
        ("0.00", "0.00", "0.00")


# ------------------------------------------------------------------ KK-63 ödeme listesi
def _iki_odeme(api):
    u1, u2 = api.uretici(), api.uretici()
    api.fiyat()
    api.onayli_teslimat(u1["id"])
    api.onayli_teslimat(u2["id"])
    o1 = api.post("/odemeler", {"uretici_id": u1["id"], "yontem": "HAVALE"}, rol="MUHASEBE").json
    for olay, rol in (("onay", "YONETICI"), ("gonder", "MUHASEBE")):
        assert api.post(f"/odemeler/{o1['id']}/{olay}", rol=rol).kod == 200
    assert api.post(f"/odemeler/{o1['id']}/sonuc", {"basarili": True}, rol="MUHASEBE").kod == 200
    o2 = api.post("/odemeler", {"uretici_id": u2["id"], "yontem": "HAVALE"}, rol="MUHASEBE").json
    return u1, u2, o1, o2


def test_KK63_odeme_listesi_yeniden_eskiye(api):
    _, _, o1, o2 = _iki_odeme(api)
    r = api.get("/odemeler", rol="KANTAR")
    assert r.kod == 200
    assert [o["id"] for o in r.json] == [o2["id"], o1["id"]]


@pytest.mark.parametrize("suzgec", ["uretici", "tamamlandi", "hazirlandi"])
def test_KK63_odeme_listesi_suzulur(api, suzgec):
    u1, _, o1, o2 = _iki_odeme(api)
    params = {"uretici": {"uretici_id": u1["id"]}, "tamamlandi": {"durum": "TAMAMLANDI"},
              "hazirlandi": {"durum": "HAZIRLANDI"}}[suzgec]
    beklenen = o2["id"] if suzgec == "hazirlandi" else o1["id"]
    r = api.get("/odemeler", **params)
    assert r.kod == 200 and [o["id"] for o in r.json] == [beklenen]
