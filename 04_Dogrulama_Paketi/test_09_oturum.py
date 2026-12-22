"""KK-62: kullanıcı adı ve şifreyle giriş; rol giriş yapılan hesaptan gelir (KURAL-G7, ADR-016).

Test modunda hesap /_test/hesap ile kurulur. Bu kanca yoksa (başka bir sürüm) giriş testleri atlanır.
Şifresiz isteğin reddi, paketin kendi başlattığı normal kipteki (test modu kapalı) bir sunucuda denenir.
"""
import os
import subprocess
import sys
import time
import uuid

import pytest
import requests

from conftest import VARSAYILAN_UYGULAMA, _bos_port
from yardimci import Istemci


def _hesap(api, rol="KANTAR", sifre="Dogru-Sifre-1"):
    kul = "test." + uuid.uuid4().hex[:10]
    r = requests.post(api.url + "/_test/hesap", json={"kullanici": kul, "rol": rol, "sifre": sifre}, timeout=10)
    if r.status_code == 404:
        pytest.skip("Sınanan sürüm test hesabı kancası (/_test/hesap) sunmuyor")
    assert r.status_code == 201
    return kul, sifre


def _giris(api, kul, sifre):
    return requests.post(api.url + "/oturum", json={"kullanici": kul, "sifre": sifre}, timeout=10)


def _yetkili(api, anahtar, yontem, yol, govde=None, ek=None):
    baslik = {"Authorization": "Bearer " + anahtar}
    baslik.update(ek or {})
    return requests.request(yontem, api.url + yol, json=govde, headers=baslik, timeout=10)


def test_KK62_dogru_sifreyle_giris_rol_hesaptan_gelir(api):
    kul, sifre = _hesap(api, "KANTAR")
    r = _giris(api, kul, sifre)
    assert r.status_code == 201
    j = r.json()
    assert j["kullanici"] == kul and j["rol"] == "KANTAR" and j["anahtar"]
    assert sifre not in r.text
    o = _yetkili(api, j["anahtar"], "GET", "/oturum")
    assert o.status_code == 200 and o.json() == {"kullanici": kul, "rol": "KANTAR"}


def test_KK62_rol_basligi_oturumdaki_rolu_degistiremez(api):
    kul, sifre = _hesap(api, "KANTAR")
    anahtar = _giris(api, kul, sifre).json()["anahtar"]
    once = api.get("/parametreler").json
    r = _yetkili(api, anahtar, "PUT", "/parametreler", {"NAKIT_ODEME_UST_LIMIT": "1.00"},
                 {"X-Kullanici": "mudur.hasan", "X-Rol": "YONETICI"})
    assert r.status_code == 403 and r.json()["hata_kodu"] == "YETKISIZ"
    assert api.get("/parametreler").json == once


@pytest.mark.parametrize("kim", ["yanlis_sifre", "olmayan_kullanici"])
def test_KK62_yanlis_bilgiyle_giris_reddedilir(api, kim):
    kul, sifre = _hesap(api)
    if kim == "olmayan_kullanici":
        kul = "yok." + uuid.uuid4().hex[:8]
    r = _giris(api, kul, "Yanlis-Sifre-9")
    assert r.status_code == 401
    assert r.json()["hata_kodu"] == "GIRIS_HATALI" and "anahtar" not in r.json()


def test_KK62_bes_hatali_denemeden_sonra_hesap_kilitlenir(api):
    kul, sifre = _hesap(api)
    for _ in range(5):
        assert _giris(api, kul, "Yanlis-Sifre-9").status_code == 401
    r = _giris(api, kul, sifre)
    assert r.status_code == 429 and r.json()["hata_kodu"] == "GIRIS_KILITLI"


def test_KK62_ayni_anda_gelen_denemeler_de_sinira_sayilir(api):
    from concurrent.futures import ThreadPoolExecutor
    kul, sifre = _hesap(api)
    with ThreadPoolExecutor(20) as h:
        kodlar = list(h.map(lambda _: _giris(api, kul, "Yanlis-Sifre-9").status_code, range(20)))
    assert kodlar.count(401) <= 5 and set(kodlar) <= {401, 429}
    assert _giris(api, kul, sifre).status_code == 429


def test_KK62_cikistan_sonra_anahtar_gecersizdir(api):
    kul, sifre = _hesap(api)
    anahtar = _giris(api, kul, sifre).json()["anahtar"]
    assert _yetkili(api, anahtar, "POST", "/oturum/kapat").status_code == 200
    r = _yetkili(api, anahtar, "GET", "/ureticiler")
    assert r.status_code == 401 and r.json()["hata_kodu"] == "KIMLIK_YOK"


def test_KK62_uydurma_anahtar_reddedilir(api):
    r = _yetkili(api, "uydurma-anahtar", "GET", "/ureticiler")
    assert r.status_code == 401 and r.json()["hata_kodu"] == "KIMLIK_YOK"


@pytest.mark.skipif(bool(os.environ.get("FISTIK_URL") or os.environ.get("FISTIK_KOMUT")),
                    reason="normal kipte başlatma yalnızca referans uygulama için yapılabilir")
def test_KK62_normal_kipte_sifresiz_basliklar_reddedilir(tmp_path):
    uyg = os.path.abspath(os.environ.get("FISTIK_UYGULAMA", VARSAYILAN_UYGULAMA))
    port = _bos_port()
    p = subprocess.Popen([sys.executable, os.path.join(uyg, "calistir.py"), "--port", str(port),
                          "--veri", str(tmp_path / "veri.json")],
                         cwd=uyg, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        url = f"http://127.0.0.1:{port}"
        for _ in range(100):
            try:
                requests.get(url + "/saglik", timeout=0.5)
                break
            except requests.ConnectionError:
                time.sleep(0.1)
        api = Istemci(url)
        r = api.post("/ureticiler", {"tckn": "10000000146", "ad": "Ali", "soyad": "Veli"}, rol="YONETICI")
        assert r.kod == 401 and r.json["hata_kodu"] == "KIMLIK_YOK"
        assert api.post("/_test/hesap", {"kullanici": "x", "rol": "YONETICI", "sifre": "x"}, basliksiz=True).kod == 404
        assert not os.path.exists(tmp_path / "veri.json")
    finally:
        p.terminate()
        p.wait(5)
