"""Test ortamı.

- FISTIK_URL ortam değişkeni verilirse testler o adresteki sistemi sınar
  (ör. hocanın hatalı sürümleri ya da başka bir uygulama). Bu durumda sistemin
  test modunda (/_test/sifirla açık) çalışıyor olması beklenir.
- Verilmezse referans uygulama ayrı bir süreç olarak (kara kutu) başlatılır.
  Başka bir uygulama klasörü FISTIK_UYGULAMA ile verilebilir (mutasyon testi bunu kullanır).
"""
import os
import socket
import subprocess
import sys
import time

import pytest
import requests

from yardimci import Istemci

BURASI = os.path.dirname(os.path.abspath(__file__))
VARSAYILAN_UYGULAMA = os.path.join(BURASI, "..", "05_Uygulama")


def _bos_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


@pytest.fixture(scope="session")
def taban_url():
    dis = os.environ.get("FISTIK_URL")
    if dis:
        yield dis
        return
    uyg = os.path.abspath(os.environ.get("FISTIK_UYGULAMA", VARSAYILAN_UYGULAMA))
    port = _bos_port()
    surec = subprocess.Popen([sys.executable, os.path.join(uyg, "calistir.py"), "--port", str(port), "--test"],
                             cwd=uyg, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    url = f"http://127.0.0.1:{port}"
    for _ in range(100):
        try:
            requests.get(url + "/saglik", timeout=0.5)
            break
        except requests.ConnectionError:
            time.sleep(0.1)
    else:
        surec.kill()
        pytest.exit("Sistem başlatılamadı")
    yield url
    surec.terminate()
    surec.wait(5)


@pytest.fixture()
def api(taban_url):
    i = Istemci(taban_url)
    r = i.post("/_test/sifirla", basliksiz=True)
    assert r.kod == 200, "Test modu (/_test/sifirla) açık olmalı"
    return i
