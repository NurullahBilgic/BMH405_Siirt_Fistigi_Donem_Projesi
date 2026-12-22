"""Kalite senaryosu KS-05 (dayanıklılık): sistem kapanıp yeniden açılınca veri kaybolmaz.
Kabul kriteri: KK-54. Bu test kendi sunucusunu test modu KAPALI ve geçici bir veri dosyasıyla başlatır;
FISTIK_URL ile dış bir sisteme karşı çalışırken atlanır (dış sistemi yeniden başlatamayız)."""
import os
import subprocess
import sys
import time

import pytest
import requests

from conftest import VARSAYILAN_UYGULAMA, _bos_port
from yardimci import D, Istemci


def _baslat(uyg, veri, port):
    p = subprocess.Popen([sys.executable, os.path.join(uyg, "calistir.py"), "--port", str(port), "--veri", veri,
                          "--baslik-kimligi"],
                         cwd=uyg, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(100):
        try:
            requests.get(f"http://127.0.0.1:{port}/saglik", timeout=0.5)
            return p
        except requests.ConnectionError:
            time.sleep(0.1)
    p.kill()
    pytest.fail("sunucu başlamadı")


@pytest.mark.skipif(bool(os.environ.get("FISTIK_URL") or os.environ.get("FISTIK_KOMUT")),
                    reason="dış sistemin veri dosyası ve yeniden başlatılması paketin denetiminde değil")
def test_KK54_KS05_yeniden_baslatinca_veri_korunur(tmp_path):
    uyg = os.path.abspath(os.environ.get("FISTIK_UYGULAMA", VARSAYILAN_UYGULAMA))
    veri = str(tmp_path / "veri.json")
    port = _bos_port()
    p = _baslat(uyg, veri, port)
    try:
        api = Istemci(f"http://127.0.0.1:{port}")
        assert api.post("/_test/sifirla", basliksiz=True).kod == 404     # test modu kapalı
        u = api.uretici()
        api.fiyat(fiyat="450.00")
        api.post("/avanslar", {"uretici_id": u["id"], "tutar": "1000"}, rol="MUHASEBE")
        t = api.onayli_teslimat(u["id"], "1500", "500", nem="8.5", ym="1.5")
        once_stok = api.get("/stok").json
        once_gecmis = api.get(f"/teslimatlar/{t['id']}/gecmis").json
    finally:
        p.terminate()
        p.wait(5)
    assert os.path.exists(veri) and not os.path.exists(veri + ".tmp")     # atomik yazma artığı yok
    p = _baslat(uyg, veri, port)
    try:
        api = Istemci(f"http://127.0.0.1:{port}")
        g = api.get(f"/teslimatlar/{t['id']}").json
        assert g["durum"] == "ONAYLANDI" and D(g["tutar"]) == D("436500.00")
        assert isinstance(g["tutar"], str) and g["tutar"] == "436500.00"   # Decimal kayıpsız
        assert api.get("/stok").json == once_stok
        assert api.get(f"/teslimatlar/{t['id']}/gecmis").json == once_gecmis
        # sayaçlar da korunur: yeni fiş numarası çakışmaz
        t2 = api.onayli_teslimat(u["id"], "1500", "500")
        assert t2["fis_no"] != t["fis_no"]
        o = api.post("/odemeler", {"uretici_id": u["id"], "yontem": "HAVALE"}, rol="MUHASEBE").json
        assert D(o["avans_mahsup_toplam"]) == D("1000.00")                # avans da korunmuş
    finally:
        p.terminate()
        p.wait(5)
