"""Raporlama (KURAL-R1..R3), denetim izi (KURAL-G4), parametreler (ADR-004), uçtan uca senaryo.
Kabul kriterleri: KK-43, KK-44, KK-46, KK-47, KK-48."""
from yardimci import D


def test_KK43_gunluk_rapor(api):
    u = api.uretici()
    api.fiyat(fiyat="100.00")
    api.fiyat(sinif="2", fiyat="80.00")
    api.onayli_teslimat(u["id"], "1500", "500")                                   # 1000 kg S1 -> 100.000
    api.onayli_teslimat(u["id"], "1500", "500", kapali="20")                      # 1000 kg S2 ->  80.000
    red = api.tartilmis_teslimat(u["id"], "1500", "500")
    api.kalite(red["id"], afl=True)
    ip = api.tartilmis_teslimat(u["id"], "1500", "500")
    api.post(f"/teslimatlar/{ip['id']}/iptal", {"gerekce": "Çift kayıt"}, rol="KANTAR")
    bekleyen = api.tartilmis_teslimat(u["id"], "1500", "500")                     # onaysız: rapora girmez
    api.kalite(bekleyen["id"])
    api.fiyat(tarih="2026-09-16", fiyat="100.00")
    api.onayli_teslimat(u["id"], "1500", "500", brut_zaman="2026-09-16T09:00:00+03:00")  # başka gün
    r = api.get("/raporlar/gunluk", tarih="2026-09-15").json
    assert r["onayli_teslimat_sayisi"] == 2
    assert D(r["toplam_net_kg"]) == D("2000.0")
    assert D(r["toplam_brut_tutar"]) == D("180000.00")
    assert D(r["siniflar"]["1"]["brut_tutar"]) == D("100000.00")
    assert D(r["siniflar"]["2"]["odemeye_esas_kg"]) == D("1000.0")
    assert r["reddedilen_sayisi"] == 1 and r["iptal_sayisi"] == 1


def test_KK44_uretici_ekstresi(api):
    u = api.uretici()
    api.fiyat(fiyat="10.00")
    api.post("/avanslar", {"uretici_id": u["id"], "tutar": "2000"}, rol="MUHASEBE")
    api.onayli_teslimat(u["id"], "1500", "500")
    o = api.post("/odemeler", {"uretici_id": u["id"], "yontem": "HAVALE"}, rol="MUHASEBE").json
    api.post(f"/odemeler/{o['id']}/onay")
    api.post(f"/odemeler/{o['id']}/gonder", rol="MUHASEBE")
    api.post(f"/odemeler/{o['id']}/sonuc", {"basarili": True}, rol="MUHASEBE")
    e = api.get(f"/ureticiler/{u['id']}/ekstre").json
    assert D(e["toplam_hak_edis"]) == D("10000.00")
    assert D(e["toplam_avans"]) == D("2000.00") and D(e["kalan_avans_borcu"]) == 0
    assert D(e["toplam_odenen"]) == D("7780.00")                                  # 9780 - 2000
    assert len(e["teslimatlar"]) == 1 and len(e["odemeler"]) == 1


def test_KK46_denetim_izi(api):
    u = api.uretici()
    api.fiyat()
    t = api.onayli_teslimat(u["id"], "1500", "500")
    g = api.get(f"/teslimatlar/{t['id']}/gecmis").json
    olaylar = [x["olay"] for x in g]
    for beklenen in ["ac", "brut_tartim", "dara_tartim", "kalite", "fiyat", "onay"]:
        assert beklenen in olaylar
    onay = [x for x in g if x["olay"] == "onay"][0]
    assert onay["kullanici"] == "mudur.hasan" and onay["onceki"] == "FIYATLANDI"


def test_KK47_parametre_degisikligi_ve_yetkisi(api):
    once = api.get("/parametreler").json
    r = api.istek("PUT", "/parametreler", "MUHASEBE", {"STOPAJ_ORANI": "4"})
    assert r.kod == 403
    assert api.istek("PUT", "/parametreler", "YONETICI", {"YOK_BOYLE": "1"}).kod == 400
    assert api.istek("PUT", "/parametreler", "YONETICI", {"SINIF1_KAPALI_UST": "30"}).kod == 400  # sıra bozulu
    assert api.get("/parametreler").json == once                       # reddedilen istekler hiçbir şeyi değiştirmezr
    assert api.istek("PUT", "/parametreler", "YONETICI", {"STOPAJ_ORANI": "4"}).kod == 200
    u = api.uretici()
    api.fiyat(fiyat="10.00")
    api.onayli_teslimat(u["id"], "1500", "500")
    o = api.post("/odemeler", {"uretici_id": u["id"], "yontem": "HAVALE"}, rol="MUHASEBE").json
    assert D(o["kesintiler"]["stopaj"]) == D("400.00")


def test_KK48_uctan_uca_hasat_gunu(api):
    """Bir hasat gününün tamamı: kayıt -> avans -> fiyat -> tartım -> kalite -> onay -> ödeme -> makbuz -> stok çıkışı."""
    u = api.uretici(ad="Fatma", soyad="Yıldız")
    api.post("/avanslar", {"uretici_id": u["id"], "tutar": "50000"}, rol="MUHASEBE")
    api.fiyat(fiyat="450.00", gecerlilik="2026-09-15T07:00:00+03:00")
    t = api.tartilmis_teslimat(u["id"], "14250", "9100", cuval=100,
                               brut_zaman="2026-09-15T08:10:00+03:00",
                               dara_zaman="2026-09-15T08:40:00+03:00")
    assert D(t["net_kg"]) == D("5100.0")
    k = api.kalite(t["id"], nem="7.4", ym="0.8", kapali="8").json
    assert k["sinif"] == "1" and D(k["fire_kg"]) == D("61.2")                    # %1,2 -> 61,2 kg
    assert D(k["odemeye_esas_kg"]) == D("5038.8") and D(k["tutar"]) == D("2267460.00")
    api.post(f"/teslimatlar/{t['id']}/onay")
    o = api.post("/odemeler", {"uretici_id": u["id"], "yontem": "HAVALE"}, rol="MUHASEBE").json
    assert D(o["kesintiler"]["stopaj"]) == D("45349.20")
    assert D(o["kesintiler"]["borsa_tescil"]) == D("4534.92")
    assert D(o["avans_mahsup_toplam"]) == D("50000.00")
    assert D(o["odenecek_tutar"]) == D("2167575.88")
    api.post(f"/odemeler/{o['id']}/onay")
    api.post(f"/odemeler/{o['id']}/gonder", rol="MUHASEBE")
    api.post(f"/odemeler/{o['id']}/sonuc", {"basarili": True}, rol="MUHASEBE")
    assert api.get(f"/odemeler/{o['id']}/makbuz").kod == 200
    s = api.post("/stok/cikis", {"sinif": "1", "kg": "5000", "gerekce": "SEVK"}, rol="DEPO").json
    assert D(s["siniflar"]["1"]) == D("38.8")
