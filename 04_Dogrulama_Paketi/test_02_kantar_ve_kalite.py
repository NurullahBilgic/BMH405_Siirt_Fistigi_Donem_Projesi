"""Kantar tartımı (KURAL-K1..K5) ve kalite sınıflandırması (KURAL-Q1..Q5).
Kabul kriterleri: KK-06..KK-17. Sınır değerleri 02_Spesifikasyon/07_Sinirdaki_Ornekler.md tablolarından alınmıştır."""
import pytest

from yardimci import D

Z = "2026-09-15T09:00:00+03:00"


def _teslimat(api, u):
    r = api.post("/teslimatlar", {"uretici_id": u["id"], "zaman": Z}, rol="KANTAR")
    assert r.kod == 201
    return r.json


def test_KK06_net_agirlik_cuval_darasi_dahil(api):
    u = api.uretici()
    t = api.tartilmis_teslimat(u["id"], brut="12500", dara="8000", cuval=60)
    assert t["durum"] == "TARTILDI"
    assert D(t["net_kg"]) == D("4470.0")          # 12500 - 8000 - 60 x 0,5


@pytest.mark.parametrize("brut,dara,cuval,kabul", [
    ("10000", "9999", 0, True),     # net 1,0 kg = asgari -> kabul
    ("10000", "9999.1", 0, False),  # net 0,9 kg -> red
    ("10000", "10000", 0, False),   # dara = brüt -> red
    ("10000", "10001", 0, False),   # dara > brüt -> red
    ("10000", "0", 0, False),       # dara 0 -> red
    ("10000", "9000", 2000, False), # çuval darası neti eksiye düşürür -> red
    ("10000", "9000", -1, False),   # negatif çuval -> red
])
def test_KK07_tartim_sinirlari(api, brut, dara, cuval, kabul):
    u = api.uretici()
    t = _teslimat(api, u)
    assert api.post(f"/teslimatlar/{t['id']}/brut-tartim", {"kg": brut, "zaman": Z}, rol="KANTAR").kod == 200
    r = api.post(f"/teslimatlar/{t['id']}/dara-tartim", {"kg": dara, "cuval_adedi": cuval, "zaman": Z},
                 rol="KANTAR")
    if kabul:
        assert r.kod == 200 and r.json["durum"] == "TARTILDI", r
    else:
        assert r.kod == 400 and r.hata == "GECERSIZ_TARTIM", r
        assert api.get(f"/teslimatlar/{t['id']}").json["durum"] == "BRUT_TARTILDI"


@pytest.mark.parametrize("brut,kod", [("60000", 200), ("60000.1", 400), ("0", 400), ("-5", 400)])
def test_KK08_kantar_kapasitesi(api, brut, kod):
    u = api.uretici()
    t = _teslimat(api, u)
    r = api.post(f"/teslimatlar/{t['id']}/brut-tartim", {"kg": brut, "zaman": Z}, rol="KANTAR")
    assert r.kod == kod, r


@pytest.mark.parametrize("brut,dara,kabul", [("60000", "20000", True), ("60000.0", "59999", True)])
def test_KK08b_azami_brut_ile_net_hesaplanir(api, brut, dara, kabul):
    """Sınır değer (Hafta 10): kantarın tam kapasitesindeki tartım, net hesabında da kabul edilmeli.
    Mutasyon testi (M07) bu sınırın yalnızca brüt adımında sınandığını ortaya çıkardı."""
    u = api.uretici()
    t = _teslimat(api, u)
    assert api.post(f"/teslimatlar/{t['id']}/brut-tartim", {"kg": brut, "zaman": Z}, rol="KANTAR").kod == 200
    r = api.post(f"/teslimatlar/{t['id']}/dara-tartim", {"kg": dara, "zaman": Z}, rol="KANTAR")
    assert (r.kod == 200) is kabul, r
    assert r.json["durum"] == "TARTILDI"
    assert D(r.json["net_kg"]) == D(brut) - D(dara)


def test_KK09_ayni_gun_iki_teslimat_ayri_fis_ayri_fiyat(api):
    """Slayttaki örnek belirsizlik: aynı üretici aynı gün iki kez teslimat yaparsa (B-02)."""
    u = api.uretici()
    api.fiyat(sinif="1", fiyat="450.00", gecerlilik="2026-09-15T08:00:00+03:00")
    api.fiyat(sinif="1", fiyat="470.00", gecerlilik="2026-09-15T13:00:00+03:00")
    t1 = api.tartilmis_teslimat(u["id"], "1500", "500", brut_zaman="2026-09-15T09:00:00+03:00")
    t2 = api.tartilmis_teslimat(u["id"], "1500", "500", brut_zaman="2026-09-15T14:00:00+03:00")
    assert t1["fis_no"] != t2["fis_no"]
    r1, r2 = api.kalite(t1["id"]).json, api.kalite(t2["id"]).json
    assert D(r1["birim_fiyat"]) == D("450.00") and D(r2["birim_fiyat"]) == D("470.00")
    assert D(r1["tutar"]) == D("450000.00") and D(r2["tutar"]) == D("470000.00")


def test_KK10_dara_bruttan_once_olamaz(api):
    u = api.uretici()
    t = _teslimat(api, u)
    api.post(f"/teslimatlar/{t['id']}/brut-tartim", {"kg": "5000", "zaman": Z}, rol="KANTAR")
    r = api.post(f"/teslimatlar/{t['id']}/dara-tartim",
                 {"kg": "3000", "zaman": "2026-09-15T08:59:59+03:00"}, rol="KANTAR")
    assert r.kod == 400 and r.hata == "GECERSIZ_TARTIM"


def test_KK11_ikinci_brut_tartim_ve_sirasiz_islem(api):
    u = api.uretici()
    t = _teslimat(api, u)
    # dara, brütten önce yapılamaz
    r = api.post(f"/teslimatlar/{t['id']}/dara-tartim", {"kg": "3000", "zaman": Z}, rol="KANTAR")
    assert r.kod == 409 and r.hata == "DURUM_GECERSIZ"
    api.post(f"/teslimatlar/{t['id']}/brut-tartim", {"kg": "5000", "zaman": Z}, rol="KANTAR")
    r = api.post(f"/teslimatlar/{t['id']}/brut-tartim", {"kg": "6000", "zaman": Z}, rol="KANTAR")
    assert r.kod == 409 and r.hata == "DURUM_GECERSIZ"
    assert D(api.get(f"/teslimatlar/{t['id']}").json["brut_kg"]) == D("5000")


@pytest.mark.parametrize("kapali,sinif", [
    ("0", "1"), ("10.0", "1"), ("10.1", "2"), ("25.0", "2"), ("25.1", "3"), ("50.0", "3"), ("50.1", "RED"),
])
def test_KK12_sinif_sinirlari(api, kapali, sinif):
    u = api.uretici()
    t = api.tartilmis_teslimat(u["id"], "1500", "500")
    r = api.kalite(t["id"], kapali=kapali)
    assert r.kod == 200 and r.json["sinif"] == sinif, r


@pytest.mark.parametrize("nem,ym,afl,red", [
    ("12.0", "0", False, False), ("12.1", "0", False, True),
    ("6", "10.0", False, False), ("6", "10.1", False, True),
    ("6", "0", True, True),
])
def test_KK13_red_esikleri(api, nem, ym, afl, red):
    u = api.uretici()
    t = api.tartilmis_teslimat(u["id"], "1500", "500")
    r = api.kalite(t["id"], nem=nem, ym=ym, afl=afl)
    assert r.kod == 200
    assert (r.json["durum"] == "REDDEDILDI") is red
    assert (r.json["sinif"] == "RED") is red


def test_KK14_fire_kesintisi(api):
    u = api.uretici()
    t = api.tartilmis_teslimat(u["id"], "1500", "500")        # net 1000,0
    r = api.kalite(t["id"], nem="8.5", ym="1.5", kapali="5")
    assert D(r.json["kesinti_orani"]) == D("3.0")               # %1,5 + (8,5 - 7,0) = %3
    assert D(r.json["fire_kg"]) == D("30.0")
    assert D(r.json["odemeye_esas_kg"]) == D("970.0")


@pytest.mark.parametrize("nem,esas", [("7.0", "1000.0"), ("6.9", "1000.0"), ("7.1", "999.0")])
def test_KK15_nem_toleransi_siniri(api, nem, esas):
    u = api.uretici()
    t = api.tartilmis_teslimat(u["id"], "1500", "500")
    r = api.kalite(t["id"], nem=nem, ym="0")
    assert D(r.json["odemeye_esas_kg"]) == D(esas)


@pytest.mark.parametrize("alan,deger", [("nem", "100.1"), ("yabanci_madde", "-1"), ("kapali_oran", "abc")])
def test_KK16_gecersiz_kalite_degerleri(api, alan, deger):
    u = api.uretici()
    t = api.tartilmis_teslimat(u["id"], "1500", "500")
    g = {"nem": "6", "yabanci_madde": "0", "kapali_oran": "5", "aflatoksin_supheli": False, alan: deger}
    r = api.post(f"/teslimatlar/{t['id']}/kalite", g, rol="KALITE")
    assert r.kod == 400 and r.hata == "GECERSIZ_KALITE"
    assert api.get(f"/teslimatlar/{t['id']}").json["durum"] == "TARTILDI"


def test_KK17_reddedilen_teslimat_onaylanamaz_stok_degismez(api):
    u = api.uretici()
    api.fiyat()
    t = api.tartilmis_teslimat(u["id"], "1500", "500")
    assert api.kalite(t["id"], afl=True).json["durum"] == "REDDEDILDI"
    r = api.post(f"/teslimatlar/{t['id']}/onay", rol="YONETICI")
    assert r.kod == 409 and r.hata == "DURUM_GECERSIZ"
    assert D(api.get("/stok").json["toplam_kg"]) == 0
    r = api.post("/odemeler", {"uretici_id": u["id"], "yontem": "HAVALE"}, rol="MUHASEBE")
    assert r.kod == 409 and r.hata == "ODENECEK_TESLIMAT_YOK"
    # reddedilen teslimata tekrar kalite girilemez
    assert api.kalite(t["id"]).kod == 409
