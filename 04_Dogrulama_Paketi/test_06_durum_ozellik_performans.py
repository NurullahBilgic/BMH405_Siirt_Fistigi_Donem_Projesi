"""Durum makinesi geçersiz geçişleri (09_Durum_Makineleri.md), özellik tabanlı testler (Hafta 11:
hypothesis) ve kalite senaryosu KS-01 (yanıt süresi). Kabul kriterleri: KK-49..KK-52."""
import time
from decimal import Decimal, ROUND_HALF_UP

import pytest
from hypothesis import HealthCheck, given, settings, strategies as st

from yardimci import D

OZ = settings(max_examples=40, deadline=None,
              suppress_health_check=[HealthCheck.function_scoped_fixture, HealthCheck.too_slow])


# ------------------------------------------------------------------ KK-49 durum makinesi
def _yeni_teslimat(api, u):
    r = api.post("/teslimatlar", {"uretici_id": u["id"], "plaka": "56 AB 1",
                                  "zaman": "2026-09-15T09:00:00+03:00"}, rol="KANTAR")
    return r.json["id"]


def test_KK49_teslimat_gecersiz_gecisler(api):
    u = api.uretici()
    api.fiyat()
    tid = _yeni_teslimat(api, u)
    # ACIK durumunda: dara, kalite, onay yapılamaz
    assert api.post(f"/teslimatlar/{tid}/dara-tartim", {"kg": "5000"}, rol="KANTAR").hata == "DURUM_GECERSIZ"
    assert api.kalite(tid).hata == "DURUM_GECERSIZ"
    assert api.post(f"/teslimatlar/{tid}/onay").hata == "DURUM_GECERSIZ"
    # BRUT_TARTILDI: ikinci brüt yapılamaz
    api.post(f"/teslimatlar/{tid}/brut-tartim", {"kg": "12000", "zaman": "2026-09-15T09:00:00+03:00"}, rol="KANTAR")
    assert api.post(f"/teslimatlar/{tid}/brut-tartim", {"kg": "12000"}, rol="KANTAR").hata == "DURUM_GECERSIZ"
    # ONAYLANDI: kalite yeniden girilemez, ikinci onay yapılamaz
    t = api.onayli_teslimat(u["id"])
    assert api.kalite(t["id"]).hata == "DURUM_GECERSIZ"
    assert api.post(f"/teslimatlar/{t['id']}/onay").hata == "DURUM_GECERSIZ"
    # REDDEDILDI: onaylanamaz
    r = api.tartilmis_teslimat(u["id"])
    api.kalite(r["id"], afl=True)
    assert api.post(f"/teslimatlar/{r['id']}/onay").hata == "DURUM_GECERSIZ"
    # IPTAL: tekrar iptal edilemez, tartılamaz
    i = _yeni_teslimat(api, u)
    assert api.post(f"/teslimatlar/{i}/iptal", {"gerekce": "deneme"}, rol="KANTAR").kod == 200
    assert api.post(f"/teslimatlar/{i}/iptal", {"gerekce": "deneme"}, rol="YONETICI").hata == "DURUM_GECERSIZ"
    assert api.post(f"/teslimatlar/{i}/brut-tartim", {"kg": "12000"}, rol="KANTAR").hata == "DURUM_GECERSIZ"


def test_KK50_odeme_gecersiz_gecisler(api):
    u = api.uretici()
    api.fiyat(fiyat="10.00")
    api.onayli_teslimat(u["id"], "1500", "500")
    o = api.post("/odemeler", {"uretici_id": u["id"], "yontem": "HAVALE"}, rol="MUHASEBE").json
    oid = o["id"]
    assert api.post(f"/odemeler/{oid}/gonder", rol="MUHASEBE").hata == "DURUM_GECERSIZ"      # onaysız gönderim
    assert api.post(f"/odemeler/{oid}/sonuc", {"basarili": True}, rol="MUHASEBE").hata == "DURUM_GECERSIZ"
    assert api.get(f"/odemeler/{oid}/makbuz").kod == 409                                    # tamamlanmadan makbuz yok
    api.post(f"/odemeler/{oid}/onay")
    api.post(f"/odemeler/{oid}/gonder", rol="MUHASEBE")
    assert api.post(f"/odemeler/{oid}/iptal", {"gerekce": "x"}, rol="YONETICI").hata == "DURUM_GECERSIZ"  # bankada
    api.post(f"/odemeler/{oid}/sonuc", {"basarili": True}, rol="MUHASEBE")
    assert api.post(f"/odemeler/{oid}/onay").hata == "DURUM_GECERSIZ"
    # ödenmiş teslimat iptal edilemez
    tid = o["teslimat_idler"][0]
    assert api.post(f"/teslimatlar/{tid}/iptal", {"gerekce": "x"}, rol="YONETICI").hata == "DURUM_GECERSIZ"


# ------------------------------------------------------------------ KK-51 özellikler
def _q(x, adim):
    return Decimal(x).quantize(Decimal(adim), rounding=ROUND_HALF_UP)


@OZ
@given(dara=st.integers(1000, 20000), net=st.integers(10, 30000), cuval=st.integers(0, 200),
       nem=st.decimals("0", "15", places=1), ym=st.decimals("0", "12", places=1),
       kapali=st.decimals("0", "60", places=1))
def test_KK51a_agirlik_ve_kalite_degismezleri(api, dara, net, cuval, nem, ym, kapali):
    """Değişmez: 0 <= fire, fire + ödemeye esas = net (kabulde); ödemeye esas <= net; tutar = esas x fiyat."""
    brut = dara + net + cuval // 2 + 1
    if brut > 60000:
        return
    api.sifirla()
    u = api.uretici()
    for sinif in ("1", "2", "3"):
        api.fiyat(sinif=sinif, fiyat="451.37")
    t = api.tartilmis_teslimat(u["id"], str(brut), str(dara), cuval=cuval)
    beklenen_net = _q(Decimal(brut) - Decimal(dara) - Decimal(cuval) * Decimal("0.5"), "0.1")
    assert D(t["net_kg"]) == beklenen_net
    k = api.kalite(t["id"], nem=str(nem), ym=str(ym), kapali=str(kapali)).json
    if k["durum"] == "REDDEDILDI":
        assert nem > 12 or ym > 10 or kapali > 50
        return
    assert D(k["fire_kg"]) >= 0
    assert D(k["fire_kg"]) + D(k["odemeye_esas_kg"]) == D(k["net_kg"])
    assert D(k["odemeye_esas_kg"]) <= D(k["net_kg"])
    assert D(k["tutar"]) == _q(D(k["odemeye_esas_kg"]) * Decimal("451.37"), "0.01")


@OZ
@given(tutarlar=st.lists(st.integers(1, 50000), min_size=1, max_size=3),
       avanslar=st.lists(st.integers(1, 3_000_000), max_size=3))
def test_KK51b_para_korunumu_ve_avans(api, tutarlar, avanslar):
    """Değişmez (KURAL-D2): brüt = kesintiler + mahsup + ödenecek; ödenecek >= 0; mahsup <= toplam avans."""
    api.sifirla()
    u = api.uretici()
    for a in avanslar:
        assert api.post("/avanslar", {"uretici_id": u["id"], "tutar": str(a)}, rol="MUHASEBE").kod == 201
    api.fiyat(fiyat="10.00")
    for kg in tutarlar:
        api.onayli_teslimat(u["id"], str(1000 + kg), "1000")
    o = api.post("/odemeler", {"uretici_id": u["id"], "yontem": "HAVALE"}, rol="MUHASEBE").json
    kes = sum(D(v) for v in o["kesintiler"].values())
    assert D(o["brut_tutar"]) == kes + D(o["avans_mahsup_toplam"]) + D(o["odenecek_tutar"])
    assert D(o["odenecek_tutar"]) >= 0
    assert D(o["avans_mahsup_toplam"]) <= sum(avanslar)
    assert D(o["brut_tutar"]) == sum(D(kg) * 10 for kg in tutarlar)


@OZ
@given(giris=st.lists(st.integers(1, 5000), min_size=1, max_size=4),
       cikis=st.lists(st.integers(1, 8000), max_size=4))
def test_KK51c_stok_asla_negatif_olmaz(api, giris, cikis):
    api.sifirla()
    u = api.uretici()
    api.fiyat()
    for kg in giris:
        api.onayli_teslimat(u["id"], str(1000 + kg), "1000")
    toplam = Decimal(sum(giris))
    for kg in cikis:
        r = api.post("/stok/cikis", {"sinif": "1", "kg": str(kg), "gerekce": "SATIS"}, rol="DEPO")
        if kg <= toplam:
            assert r.kod == 200
            toplam -= kg
        else:
            assert r.hata == "YETERSIZ_STOK"
    s = api.get("/stok").json
    assert D(s["siniflar"]["1"]) == toplam >= 0


@OZ
@given(nem=st.decimals("0", "12", places=1), ym=st.decimals("0", "10", places=1),
       artis=st.decimals("0.1", "2", places=1))
def test_KK51d_kalite_kotulesince_odeme_artmaz(api, nem, ym, artis):
    """Monotonluk: diğer her şey aynıyken yabancı madde artarsa ödemeye esas kg artmaz."""
    api.sifirla()
    u = api.uretici()
    api.fiyat()
    sonuc = []
    for y in (ym, min(ym + artis, Decimal("10.0"))):
        t = api.tartilmis_teslimat(u["id"], "11000", "1000")
        sonuc.append(D(api.kalite(t["id"], nem=str(nem), ym=str(y)).json["odemeye_esas_kg"]))
    assert sonuc[1] <= sonuc[0]


# ------------------------------------------------------------------ KK-52 kalite senaryosu KS-01
@pytest.mark.performans
def test_KK52_KS01_kantar_yanit_suresi(api):
    """KS-01: Hasat yoğunluğunda (art arda 100 tartım) kantar işlemi p95 < 500 ms."""
    u = api.uretici()
    sureler = []
    for i in range(100):
        tid = _yeni_teslimat(api, u)
        bas = time.perf_counter()
        r = api.post(f"/teslimatlar/{tid}/brut-tartim", {"kg": "12000"}, rol="KANTAR")
        sureler.append(time.perf_counter() - bas)
        assert r.kod == 200
    sureler.sort()
    assert sureler[94] < 0.5, f"p95={sureler[94]:.3f}s"


# ------------------------------------------------------------------ KK-55 kalite senaryosu KS-10
def test_KK55_KS10_eszamanli_stok_cikisi_tutarli(api):
    """KS-10: 20 depo görevlisi aynı anda 100'er kg çıkış yapmaya çalışır; stok 1 000 kg.
    Tam 10 istek başarılı olmalı, stok 0 kalmalı, asla negatife düşmemeli."""
    from concurrent.futures import ThreadPoolExecutor

    from yardimci import Istemci
    u = api.uretici()
    api.fiyat()
    api.onayli_teslimat(u["id"], "1500", "500")                            # 1 000,0 kg sınıf 1

    def cik(_):
        return Istemci(api.url).post("/stok/cikis", {"sinif": "1", "kg": "100", "gerekce": "SATIS"}, rol="DEPO").kod

    with ThreadPoolExecutor(max_workers=20) as h:
        kodlar = list(h.map(cik, range(20)))
    assert kodlar.count(200) == 10 and kodlar.count(409) == 10, kodlar
    assert D(api.get("/stok").json["siniflar"]["1"]) == 0
