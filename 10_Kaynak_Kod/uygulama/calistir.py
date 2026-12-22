import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fistik.api import uygulama_olustur

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=5000)
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--test", action="store_true", help="Bellek içi test modu")
    ap.add_argument("--bellek", action="store_true",
                    help="Veri dosyası olmadan bellekte çalış ama /_test/sifirla SUNMA (sıfırlamasız bir sürümü taklit eder)")
    ap.add_argument("--veri", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "veri.json"))
    a = ap.parse_args()
    app = uygulama_olustur(veri_dosyasi=None if a.bellek else a.veri, test_modu=a.test)
    print(f"Siirt Fıstığı Alım Sistemi çalışıyor: http://{a.host}:{a.port}  (test modu: {a.test})")
    app.run(host=a.host, port=a.port, debug=False, threaded=True)
