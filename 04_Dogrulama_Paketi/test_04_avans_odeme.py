"""Avans, yasal kesintiler ve ödeme (KURAL-A1..A2, D1..D2, P1..P6). Kabul kriterleri: KK-28..KK-38, KK-45."""
import pytest

from yardimci import D


def _odeme(api, u, yontem="HAVALE", **ek):
    g = {"uretici_id": u["id"], "yontem": yontem}
    g.update(ek)
    return api.post("/odemeler", g, rol="MUHASEBE")


def _tamamla(api, oid):
    assert api.post(f"/odemeler/{oid}/onay", rol="YONETICI").kod == 200
    assert api.post(f"/odemeler/{oid}/gonder", rol="MUHASEBE").kod == 200
    r = api.post(f"/odemeler/{oid}/sonuc", {"basarili": True}, rol="MUHASEBE")
    assert r.kod == 200
    return r.json


def test_KK28_odeme_hesabi_ve_para_korunumu(api):
    u = api.uretici()
    api.fiyat(fiyat="450.00")
    api.onayli_teslimat(u["id"], "1500", "500", nem="8.5", ym="1.5")      # 970,0 kg x 450 = 436.500,00
    r = _odeme(api, u)
    assert r.kod == 201, r
    o = r.json
    assert D(o["brut_tutar"]) == D("436500.00")
    assert D(o["kesintiler"]["stopaj"]) == D("8730.00")                    # %2
    assert D(o["kesintiler"]["borsa_tescil"]) == D("873.00")               # %0,2
    assert D(o["net_hak_edis"]) == D("426897.00")
    assert D(o["odenecek_tutar"]) == D("426897.00")
    toplam = D(o["toplam_kesinti"]) + D(o["avans_mahsup_toplam"]) + D(o["odenecek_tutar"])
    assert toplam == D(o["brut_tutar"])                                    # KURAL-D2


def test_KK28b_kurus_yuvarlama(api):
    u = api.uretici()
    api.fiyat(fiyat="10.33")
    api.onayli_teslimat(u["id"], "11.7", "10")                             # 1,7 kg x 10,33 = 17,561 -> 17,56
    o = _odeme(api, u).json
    assert D(o["brut_tutar"]) == D("17.56")
    assert D(o["kesintiler"]["stopaj"]) == D("0.35")                       # 0,3512 -> 0,35
    assert D(o["kesintiler"]["borsa_tescil"]) == D("0.04")                 # 0,03512 -> 0,04
    assert D(o["odenecek_tutar"]) == D("17.17")


def test_KK29_KK30_avans_fifo_mahsup_ve_devir(api):
    u = api.uretici()
    api.fiyat(fiyat="10.00")
    a1 = api.post("/avanslar", {"uretici_id": u["id"], "tutar": "1000", "zaman": "2026-03-01T10:00:00+03:00"},
                  rol="MUHASEBE").json
    a2 = api.post("/avanslar", {"uretici_id": u["id"], "tutar": "10000", "zaman": "2026-05-01T10:00:00+03:00"},
                  rol="MUHASEBE").json
    api.onayli_teslimat(u["id"], "1500", "500")                            # 10.000,00 brüt; net hak 9.780,00
    o = _odeme(api, u).json
    m = {x["avans_id"]: D(x["tutar"]) for x in o["avans_mahsuplari"]}
    assert m == {a1["id"]: D("1000.00"), a2["id"]: D("8780.00")}           # önce eski avans
    assert D(o["odenecek_tutar"]) == 0 and o["yontem"] == "MAHSUP"         # KK-30: asla negatif değil
    _tamamla(api, o["id"])
    e = api.get(f"/ureticiler/{u['id']}/ekstre").json
    assert D(e["kalan_avans_borcu"]) == D("1220.00")                       # devreden borç
    # devreden borç bir sonraki ödemede mahsup edilir
    api.onayli_teslimat(u["id"], "1500", "500")
    o2 = _odeme(api, u).json
    assert D(o2["avans_mahsup_toplam"]) == D("1220.00")
    assert D(o2["odenecek_tutar"]) == D("8560.00")


def test_KK31_havale_icin_iban_gerekir(api):
    u = api.uretici(iban=False)
    api.fiyat()
    api.onayli_teslimat(u["id"], "1500", "500")
    r = _odeme(api, u, "HAVALE")
    assert r.kod == 409 and r.hata == "IBAN_YOK"
    assert api.get(f"/teslimatlar?uretici_id={u['id']}").json[0]["durum"] == "ONAYLANDI"


@pytest.mark.parametrize("avans,kod", [("1000.00", 201), ("999.99", 409)])
def test_KK32_nakit_odeme_ust_siniri(api, avans, kod):
    api.istek("PUT", "/parametreler", "YONETICI", {"STOPAJ_ORANI": "0", "BORSA_TESCIL_ORANI": "0"})
    u = api.uretici()
    api.fiyat(fiyat="10.00")
    api.post("/avanslar", {"uretici_id": u["id"], "tutar": avans}, rol="MUHASEBE")
    api.onayli_teslimat(u["id"], "1300", "500")                            # 800 kg x 10 = 8.000,00
    r = _odeme(api, u, "NAKIT")                                            # ödenecek 7.000,00 / 7.000,01
    assert r.kod == kod, r
    if kod == 409:
        assert r.hata == "NAKIT_LIMIT_ASILDI"


def test_KK33_hazirlayan_onaylayamaz(api):
    u = api.uretici()
    api.fiyat()
    api.onayli_teslimat(u["id"], "1500", "500")
    o = api.post("/odemeler", {"uretici_id": u["id"], "yontem": "HAVALE"}, rol="MUHASEBE", kullanici="ayse").json
    r = api.post(f"/odemeler/{o['id']}/onay", rol="YONETICI", kullanici="ayse")
    assert r.kod == 403 and r.hata == "DORT_GOZ_IHLALI"
    assert api.post(f"/odemeler/{o['id']}/onay", rol="MUHASEBE").kod == 403          # rol yetkisiz
    assert api.post(f"/odemeler/{o['id']}/gonder", rol="MUHASEBE").kod == 409       # onaysız gönderilemez


def test_KK34_tamamlanan_teslimat_tekrar_odenemez(api):
    u = api.uretici()
    api.fiyat()
    t = api.onayli_teslimat(u["id"], "1500", "500")
    o = _odeme(api, u).json
    r = _odeme(api, u, teslimat_idler=[t["id"]])                           # aynı anda ikinci ödeme
    assert r.kod == 409
    _tamamla(api, o["id"])
    assert api.get(f"/teslimatlar/{t['id']}").json["durum"] == "ODENDI"
    r = _odeme(api, u, teslimat_idler=[t["id"]])
    assert r.kod == 409 and r.hata == "DURUM_GECERSIZ"
    r = api.post(f"/odemeler/{o['id']}/iptal", rol="YONETICI")                 # tamamlanan iptal edilemez
    assert r.kod == 409 and r.hata == "DURUM_GECERSIZ"


def test_KK35_odeme_iptali_teslimat_ve_avansi_geri_birakir(api):
    u = api.uretici()
    api.fiyat(fiyat="10.00")
    a = api.post("/avanslar", {"uretici_id": u["id"], "tutar": "500"}, rol="MUHASEBE").json
    t = api.onayli_teslimat(u["id"], "1500", "500")
    o = _odeme(api, u).json
    assert D(o["avans_mahsup_toplam"]) == D("500.00")
    r = api.post(f"/odemeler/{o['id']}/iptal", {"aciklama": "IBAN yanlış"}, rol="MUHASEBE")
    assert r.kod == 200 and r.json["durum"] == "IPTAL"
    assert api.get(f"/teslimatlar/{t['id']}").json["durum"] == "ONAYLANDI"
    o2 = _odeme(api, u).json                                               # aynı avans yeniden kullanılabilir
    assert o2["avans_mahsuplari"] == [{"avans_id": a["id"], "tutar": "500.00"}]


def test_KK36_basarisiz_gonderim_yeniden_denenir(api):
    u = api.uretici()
    api.fiyat()
    t = api.onayli_teslimat(u["id"], "1500", "500")
    o = _odeme(api, u).json
    api.post(f"/odemeler/{o['id']}/onay", rol="YONETICI")
    api.post(f"/odemeler/{o['id']}/gonder", rol="MUHASEBE")
    r = api.post(f"/odemeler/{o['id']}/sonuc", {"basarili": False, "aciklama": "Banka hatası"}, rol="MUHASEBE")
    assert r.json["durum"] == "BASARISIZ"
    assert api.get(f"/teslimatlar/{t['id']}").json["durum"] == "ODEMEDE"
    assert api.post(f"/odemeler/{o['id']}/gonder", rol="MUHASEBE").json["durum"] == "GONDERILDI"
    r = api.post(f"/odemeler/{o['id']}/sonuc", {"basarili": True}, rol="MUHASEBE")
    assert r.json["durum"] == "TAMAMLANDI"
    assert api.get(f"/teslimatlar/{t['id']}").json["durum"] == "ODENDI"


def test_KK37_KK38_odenecek_teslimat_ve_sahiplik(api):
    u1, u2 = api.uretici(), api.uretici()
    r = _odeme(api, u1)
    assert r.kod == 409 and r.hata == "ODENECEK_TESLIMAT_YOK"
    api.fiyat()
    t2 = api.onayli_teslimat(u2["id"], "1500", "500")
    r = _odeme(api, u1, teslimat_idler=[t2["id"]])
    assert r.kod == 409 and r.hata == "TESLIMAT_BASKA_URETICININ"


def test_KK45_makbuz_yalnizca_tamamlanan_odeme_icin(api):
    u = api.uretici()
    api.fiyat()
    t = api.onayli_teslimat(u["id"], "1500", "500")
    o = _odeme(api, u).json
    assert api.get(f"/odemeler/{o['id']}/makbuz").kod == 409
    _tamamla(api, o["id"])
    m = api.get(f"/odemeler/{o['id']}/makbuz").json
    assert m["tckn"] == u["tckn"] and m["satirlar"][0]["fis_no"] == t["fis_no"]
    assert D(m["odenen_tutar"]) == D(o["odenecek_tutar"])
