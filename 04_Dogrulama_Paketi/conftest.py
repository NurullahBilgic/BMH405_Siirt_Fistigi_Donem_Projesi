"""Test ortamı: paket hangi sistemi, nasıl temiz bir başlangıçla sınar?

Sınanan sistem (öncelik sırasıyla):
- FISTIK_URL   : zaten çalışan bir sistem (ör. hocanın hatalı sürümü). Testlerden önce temiz başlangıç için
                 /_test/sifirla sunmalıdır; sunmuyorsa FISTIK_KOMUT kullanın.
- FISTIK_KOMUT : sistemi başlatan komut, {port} yer tutucusuyla. Örnek:
                 $env:FISTIK_KOMUT = "python C:\\hoca\\surum3\\app.py --port {port}"
                 Sistem /_test/sifirla sunmuyorsa paket her testten önce sistemi YENİDEN BAŞLATIR
                 (daha yavaş ama hiçbir sıfırlama uç noktası gerektirmez).
- (hiçbiri)    : referans uygulama ayrı bir süreç olarak (kara kutu) test modunda başlatılır.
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


class SinananSistem:
    """Sınanan sistemi başlatır, ayakta olduğunu bekler, gerekirse yeniden başlatır."""

    def __init__(self):
        self.dis_url = os.environ.get("FISTIK_URL")
        self.komut = os.environ.get("FISTIK_KOMUT")
        self.uyg = os.path.abspath(os.environ.get("FISTIK_UYGULAMA", VARSAYILAN_UYGULAMA))
        self.surec = None
        self.url = self.dis_url
        self.port = None
        self.sifirlama_var = None

    def baslat(self):
        if self.dis_url:
            return
        port = self.port = self.port or _bos_port()    # yeniden başlatmada aynı adres
        self.url = f"http://127.0.0.1:{port}"
        if self.komut:
            self.surec = subprocess.Popen(self.komut.format(port=port), shell=True,
                                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        else:
            self.surec = subprocess.Popen([sys.executable, os.path.join(self.uyg, "calistir.py"), "--port",
                                           str(port), "--test"], cwd=self.uyg,
                                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for _ in range(200):
            try:
                requests.get(self.url + "/saglik", timeout=0.5)     # herhangi bir HTTP yanıtı = ayakta
                return
            except (requests.ConnectionError, requests.Timeout):
                if self.surec.poll() is not None:
                    break
                time.sleep(0.1)
        self.durdur()
        pytest.exit(f"Sınanan sistem başlatılamadı ({self.komut or self.uyg})", returncode=3)

    def durdur(self):
        if self.surec and self.surec.poll() is None:
            if self.komut and os.name == "nt":     # shell=True: kabuğun altındaki süreci de kapat
                subprocess.run(["taskkill", "/F", "/T", "/PID", str(self.surec.pid)],
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            else:
                self.surec.terminate()
            try:
                self.surec.wait(5)
            except subprocess.TimeoutExpired:
                self.surec.kill()
        self.surec = None

    def temiz_baslangic(self):
        """Her testten önce: /_test/sifirla varsa onu kullan, yoksa (başlatabiliyorsak) yeniden başlat."""
        if self.sifirlama_var is not False:
            r = Istemci(self.url).post("/_test/sifirla", basliksiz=True)
            self.sifirlama_var = r.kod == 200
            if self.sifirlama_var:
                return
        if self.dis_url:
            pytest.exit("FISTIK_URL'deki sistem /_test/sifirla sunmuyor; testler birbirini etkiler. "
                        "Sistemi paketin başlatabilmesi için FISTIK_KOMUT kullanın (bkz. conftest.py).",
                        returncode=4)
        self.durdur()
        self.baslat()


@pytest.fixture(scope="session")
def sistem():
    s = SinananSistem()
    s.baslat()
    yield s
    s.durdur()


@pytest.fixture(scope="session")
def taban_url(sistem):
    return sistem.url


@pytest.fixture()
def api(sistem):
    sistem.temiz_baslangic()
    i = Istemci(sistem.url)
    i.sifirla = sistem.temiz_baslangic
    return i
