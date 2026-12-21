"""Günlük fiyat (KURAL-F1..F4), onay (KURAL-O1), depo stoku (KURAL-S1..S3), iptal (KURAL-I1..I2).
Kabul kriterleri: KK-18..KK-27, KK-39..KK-41."""
import pytest

from yardimci import D


def test_KK18_tartimdan_sonraki_fiyat_degisikligi_etkilemez(api):
    """Slayttaki örnek belirsizlik: tartımdan sonra fiyat değişirse hangi fiyat geçerli? (B-04)"""
    u = api.uretici()
    api.fiyat(fiyat="450.00", gecerlilik="2026-09-15T08:00:00+03:00")
    t = api.tartilmis_teslimat(u["id"], "1500", "500", brut_zaman="2026-09-15T09:00:00+03:00")
    api.fiyat(fiyat="500.00", gecerlilik="2026-09-15T10:00:00+03:00")   # tartımdan sonra
    r = api.kalite(t["id"])                                               # sınıflandırma daha sonra
    assert D(r.json["birim_fiyat"]) == D("450.00")
    t2 = api.tartilmis_teslimat(u["id"], "1500", "500", brut_zaman="2026-09-15T10:30:00+03:00")
    assert D(api.kalite(t2["id"]).json["birim_fiyat"]) == D("500.00")


def test_KK19_gecerlilik_ani_tartim_anina_esitse_yeni_fiyat(api):
    u = api.uretici()
    api.fiyat(fiyat="450.00", gecerlilik="2026-09-15T08:00:00+03:00")
    api.fiyat(fiyat="455.00", gecerlilik="2026-09-15T09:00:00+03:00")
    t = api.tartilmis_teslimat(u["id"], "1500", "500", brut_zaman="2026-09-15T09:00:00+03:00")
    assert D(api.kalite(t["id"]).json["birim_fiyat"]) == D("455.00")


def test_KK20_KK24_fiyat_yoksa_bekler_gelince_fiyatlanir(api):
    u = api.uretici()
    t = api.tartilmis_teslimat(u["id"], "1500", "500", brut_zaman="2026-09-15T07:00:00+03:00")
    r = api.kalite(t["id"])
    assert r.json["durum"] == "FIYAT_BEKLIYOR" and r.json["tutar"] is None
    assert api.post(f"/teslimatlar/{t['id']}/onay").hata == "DURUM_GECERSIZ"     # KK-24
    api.fiyat(fiyat="440.00", gecerlilik="2026-09-15T08:00:00+03:00")           # tartımdan sonra ama günün ilki
    g = api.get(f"/teslimatlar/{t['id']}").json
    assert g["durum"] == "FIYATLANDI" and D(g["birim_fiyat"]) == D("440.00")
    api.fiyat(fiyat="460.00", gecerlilik="2026-09-15T12:00:00+03:00")
    assert D(api.get(f"/teslimatlar/{t['id']}").json["birim_fiyat"]) == D("440.00")
    # başka sınıfın fiyatı bekleyen teslimatı fiyatlamaz
    t2 = api.tartilmis_teslimat(u["id"], "1500", "500", brut_zaman="2026-09-15T07:30:00+03:00")
    r2 = api.kalite(t2["id"], kapali="20").json                                  # %20 kapalı = sınıf 2
    assert r2["sinif"] == "2" and r2["durum"] == "FIYAT_BEKLIYOR"


def test_KK21_gece_yarisi_siniri(api):
    u = api.uretici()
    api.fiyat(tarih="2026-09-16", fiyat="500.00")
    t = api.tartilmis_teslimat(u["id"], "1500", "500", brut_zaman="2026-09-15T23:59:59+03:00")
    assert api.kalite(t["id"]).json["durum"] == "FIYAT_BEKLIYOR"
    api.fiyat(tarih="2026-09-15", fiyat="450.00")
    assert D(api.get(f"/teslimatlar/{t['id']}").json["birim_fiyat"]) == D("450.00")
    t2 = api.tartilmis_teslimat(u["id"], "1500", "500", brut_zaman="2026-09-16T00:00:00+03:00")
    assert D(api.kalite(t2["id"]).json["birim_fiyat"]) == D("500.00")
    # UTC verilen zaman İstanbul saatine çevrilir: 21:00Z = 00:00 (+03) ertesi gün
    t3 = api.tartilmis_teslimat(u["id"], "1500", "500", brut_zaman="2026-09-15T21:00:00Z")
    assert D(api.kalite(t3["id"]).json["birim_fiyat"]) == D("500.00")
    # Saat dilimi verilmeyen zaman İstanbul saati kabul edilir (UTC sanılsaydı 02:30 / 16 Eylül olurdu)
    t4 = api.tartilmis_teslimat(u["id"], "1500", "500", brut_zaman="2026-09-15T23:30:00")
    assert D(api.kalite(t4["id"]).json["birim_fiyat"]) == D("450.00")


@pytest.mark.parametrize("fiyat,sinif,kod", [("0", "1", 400), ("-1", "1", 400), ("450", "4", 400),
                                              ("x", "1", 400), ("0.01", "3", 201)])
def test_KK22_fiyat_dogrulama(api, fiyat, sinif, kod):
    r = api.post("/fiyatlar", {"tarih": "2026-09-15", "sinif": sinif, "fiyat": fiyat})
    assert r.kod == kod, r


def test_KK22b_geriye_donuk_fiyat_surumu_reddedilir(api):
    api.fiyat(fiyat="450", gecerlilik="2026-09-15T10:00:00+03:00")
    r = api.post("/fiyatlar", {"tarih": "2026-09-15", "sinif": "1", "fiyat": "460",
                               "gecerlilik_baslangic": "2026-09-15T09:00:00+03:00"})
    assert r.kod == 409 and r.hata == "FIYAT_SIRASI_GECERSIZ"
    r = api.post("/fiyatlar", {"tarih": "2026-09-15", "sinif": "1", "fiyat": "460",
                               "gecerlilik_baslangic": "2026-09-16T09:00:00+03:00"})
    assert r.kod == 400
    # son sürümle AYNI başlangıç da reddedilir (eşitlikte yeni sürüm eskisini sessizce geçersiz kılardı)
    r = api.post("/fiyatlar", {"tarih": "2026-09-15", "sinif": "1", "fiyat": "999",
                               "gecerlilik_baslangic": "2026-09-15T10:00:00+03:00"})
    assert r.kod == 409 and r.hata == "FIYAT_SIRASI_GECERSIZ"


def test_KK22c_tartimdan_sonra_girilen_guncelleme_teslimati_etkilemez(api):
    u = api.uretici()
    g = {"tarih": "2026-09-15", "sinif": "1"}
    assert api.post("/fiyatlar", {**g, "fiyat": "450.00", "zaman": "2026-09-15T07:00:00+03:00"}).kod == 201
    t = api.tartilmis_teslimat(u["id"], "1500", "500", brut_zaman="2026-09-15T09:00:00+03:00")
    r = api.post("/fiyatlar", {**g, "fiyat": "500.00", "zaman": "2026-09-15T15:00:00+03:00"})
    assert r.kod == 201 and r.json["gecerlilik"].startswith("2026-09-15T15:00:00"), r
    for bas in ("2026-09-15T00:00:00+03:00", "2026-09-15T10:00:00+03:00", "2026-09-15T15:00:00+03:00"):
        r = api.post("/fiyatlar", {**g, "fiyat": "999.00", "gecerlilik_baslangic": bas,
                                   "zaman": "2026-09-15T15:30:00+03:00"})
        assert r.kod == 409 and r.hata == "FIYAT_SIRASI_GECERSIZ", (bas, r)
    # son sürümden (15:00) SONRA ama giriş anından (17:00) ÖNCE başlayan sürüm de geriye dönüktür
    r = api.post("/fiyatlar", {**g, "fiyat": "999.00", "gecerlilik_baslangic": "2026-09-15T16:00:00+03:00",
                               "zaman": "2026-09-15T17:00:00+03:00"})
    assert r.kod == 409 and r.hata == "FIYAT_SIRASI_GECERSIZ", r
    k = {"nem": "6.0", "yabanci_madde": "0.0", "kapali_oran": "5.0", "aflatoksin_supheli": False}
    r = api.post(f"/teslimatlar/{t['id']}/kalite", {**k, "zaman": "2026-09-15T16:00:00+03:00"}, rol="KALITE")
    assert r.json["birim_fiyat"] == "450.00", r
    r = api.post(f"/teslimatlar/{t['id']}/kalite", {**k, "zaman": "2026-09-15T17:00:00+03:00"}, rol="KALITE")
    assert r.json["birim_fiyat"] == "450.00", r


def test_KK23_onay_stoka_odemeye_esas_agirligi_ekler(api):
    u = api.uretici()
    api.fiyat()
    api.onayli_teslimat(u["id"], "1500", "500", nem="8.5", ym="1.5")      # 970,0 kg sınıf 1
    api.fiyat(sinif="2")
    api.onayli_teslimat(u["id"], "1500", "500", kapali="20")               # 1000,0 kg sınıf 2
    s = api.get("/stok").json
    assert D(s["siniflar"]["1"]) == D("970.0") and D(s["siniflar"]["2"]) == D("1000.0")
    assert D(s["toplam_kg"]) == D("1970.0")


def test_KK25_dort_goz_kaliteyi_giren_onaylayamaz(api):
    u = api.uretici()
    api.fiyat()
    t = api.tartilmis_teslimat(u["id"], "1500", "500")
    api.kalite(t["id"], kullanici="hasan")
    r = api.post(f"/teslimatlar/{t['id']}/onay", rol="YONETICI", kullanici="hasan")
    assert r.kod == 403 and r.hata == "DORT_GOZ_IHLALI"
    r = api.post(f"/teslimatlar/{t['id']}/onay", rol="YONETICI", kullanici="mudur")
    assert r.kod == 200 and r.json["durum"] == "ONAYLANDI"


def test_KK26_depo_kapasitesi_siniri(api):
    assert api.istek("PUT", "/parametreler", "YONETICI", {"DEPO_KAPASITE_KG": "1001"}).kod == 200
    u = api.uretici()
    api.fiyat()
    api.onayli_teslimat(u["id"], "1500", "500")                            # 1000,0 kg
    t = api.tartilmis_teslimat(u["id"], "11", "10")                        # 1,0 kg -> tam 1001
    api.kalite(t["id"])
    assert api.post(f"/teslimatlar/{t['id']}/onay").kod == 200
    t = api.tartilmis_teslimat(u["id"], "11", "10")                        # 1,0 kg -> 1002 > kapasite
    api.kalite(t["id"])
    r = api.post(f"/teslimatlar/{t['id']}/onay")
    assert r.kod == 409 and r.hata == "DEPO_KAPASITESI_ASILDI"
    assert api.get(f"/teslimatlar/{t['id']}").json["durum"] == "FIYATLANDI"
    s = api.get("/stok").json                                              # KURAL-R3 stok raporu
    assert D(s["toplam_kg"]) == D("1001.0") and D(s["kapasite_kg"]) == D("1001")
    assert D(s["doluluk_yuzde"]) == D("100.00")


def test_KK27_stok_cikisi_negatife_dusemez(api):
    u = api.uretici()
    api.fiyat()
    api.onayli_teslimat(u["id"], "1500", "500")                            # 1000,0 kg
    r = api.post("/stok/cikis", {"sinif": "1", "kg": "1000.1", "gerekce": "SATIS"}, rol="DEPO")
    assert r.kod == 409 and r.hata == "YETERSIZ_STOK"
    r = api.post("/stok/cikis", {"sinif": "2", "kg": "1", "gerekce": "SATIS"}, rol="DEPO")
    assert r.kod == 409
    # geçersiz istekler (stok 1 000,0 kg iken): yetkisiz rol ve tanımsız gerekçe, stok değişmez
    assert api.post("/stok/cikis", {"sinif": "1", "kg": "10", "gerekce": "SATIS"}, rol="MUHASEBE").kod == 403
    assert api.post("/stok/cikis", {"sinif": "1", "kg": "10", "gerekce": "HEDIYE"}, rol="DEPO").kod == 400
    assert D(api.get("/stok").json["siniflar"]["1"]) == D("1000.0")
    r = api.post("/stok/cikis", {"sinif": "1", "kg": "1000.0", "gerekce": "SEVK"}, rol="DEPO")
    assert r.kod == 200 and D(r.json["siniflar"]["1"]) == 0


def test_KK39_iptal_gerekcesi_zorunlu(api):
    u = api.uretici()
    t = api.tartilmis_teslimat(u["id"], "1500", "500")
    for g in [{}, {"gerekce": ""}, {"gerekce": "   "}]:
        r = api.post(f"/teslimatlar/{t['id']}/iptal", g, rol="KANTAR")
        assert r.kod == 400 and r.hata == "GEREKCE_ZORUNLU"
        assert api.get(f"/teslimatlar/{t['id']}").json["durum"] == "TARTILDI"
    r = api.post(f"/teslimatlar/{t['id']}/iptal", {"gerekce": "Yanlış üretici seçildi"}, rol="KANTAR")
    assert r.kod == 200 and r.json["durum"] == "IPTAL"
    assert api.post(f"/teslimatlar/{t['id']}/iptal", {"gerekce": "tekrar"}, rol="KANTAR").kod == 409


def test_KK40_onayli_teslimat_iptali_stoktan_duser(api):
    u = api.uretici()
    api.fiyat()
    t = api.onayli_teslimat(u["id"], "1500", "500")
    r = api.post(f"/teslimatlar/{t['id']}/iptal", {"gerekce": "Kantar arızası"}, rol="KANTAR")
    assert r.kod == 403
    assert D(api.get("/stok").json["toplam_kg"]) == D("1000.0")
    r = api.post(f"/teslimatlar/{t['id']}/iptal", {"gerekce": "Kantar arızası"}, rol="YONETICI")
    assert r.kod == 200 and r.json["durum"] == "IPTAL"
    assert D(api.get("/stok").json["toplam_kg"]) == 0


def test_KK40b_stok_cikmissa_onayli_iptal_reddedilir(api):
    u = api.uretici()
    api.fiyat()
    t = api.onayli_teslimat(u["id"], "1500", "500")
    api.post("/stok/cikis", {"sinif": "1", "kg": "500", "gerekce": "SATIS"}, rol="DEPO")
    r = api.post(f"/teslimatlar/{t['id']}/iptal", {"gerekce": "Hata"}, rol="YONETICI")
    assert r.kod == 409 and r.hata == "YETERSIZ_STOK"
    assert api.get(f"/teslimatlar/{t['id']}").json["durum"] == "ONAYLANDI"


def test_KK41_odemedeki_teslimat_iptal_edilemez(api):
    u = api.uretici()
    api.fiyat()
    t = api.onayli_teslimat(u["id"], "1500", "500")
    assert api.post("/odemeler", {"uretici_id": u["id"], "yontem": "HAVALE"}, rol="MUHASEBE").kod == 201
    r = api.post(f"/teslimatlar/{t['id']}/iptal", {"gerekce": "Hata"}, rol="YONETICI")
    assert r.kod == 409 and r.hata == "DURUM_GECERSIZ"
