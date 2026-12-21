"""Kara kutu paketinin referans uygulamada hangi satırları çalıştırdığını ölçer (kod kapsamı).

Kara kutu paketi uygulamanın içini bilmez; bu araç yalnızca "paket neyi hiç denemiyor?" sorusuna
bakmak için vardır. Uygulamaya dokunmaz: sunucuyu coverage altında ayrı bir süreçte başlatır,
paketi FISTIK_URL ile ona yöneltir, sonra sunucuyu düzgünce kapatıp raporu yazar.

Kullanım (proje kökünden):
    python araclar/kapsam_olc.py
Çıktı: 04_Dogrulama_Paketi/KAPSAM_RAPORU.md  (+ ayrıntılı HTML: %TEMP%/fistik_kapsam_html)
"""
import os
import socket
import subprocess
import sys
import tempfile
import time

import requests

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UYG = os.path.join(KOK, "05_Uygulama")
PAKET = os.path.join(KOK, "04_Dogrulama_Paketi")
GECICI = tempfile.mkdtemp(prefix="fistik_kapsam_")
VERI = os.path.join(GECICI, ".coverage")
DUR = os.path.join(GECICI, "dur")

SUNUCU = r'''
import os, sys, threading, time
import coverage
cov = coverage.Coverage(data_file=sys.argv[3], source=[os.path.join(sys.argv[1], "fistik")])
cov.start()
sys.path.insert(0, sys.argv[1])
from fistik.api import uygulama_olustur
app = uygulama_olustur(test_modu=True)
threading.Thread(target=lambda: app.run(host="127.0.0.1", port=int(sys.argv[2]), threaded=True),
                 daemon=True).start()
while not os.path.exists(sys.argv[4]):
    time.sleep(0.2)
cov.stop(); cov.save(); os._exit(0)
'''


def bos_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def main():
    port = bos_port()
    betik = os.path.join(GECICI, "sunucu.py")
    open(betik, "w", encoding="utf-8").write(SUNUCU)
    surec = subprocess.Popen([sys.executable, betik, UYG, str(port), VERI, DUR],
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    url = f"http://127.0.0.1:{port}"
    for _ in range(150):
        try:
            requests.get(url + "/saglik", timeout=0.5)
            break
        except requests.ConnectionError:
            time.sleep(0.1)
    ortam = dict(os.environ, FISTIK_URL=url)
    r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-m", "not performans"],
                       cwd=PAKET, env=ortam, capture_output=True, text=True, encoding="utf-8", errors="replace")
    ozet = [s for s in r.stdout.splitlines() if " passed" in s or " failed" in s]
    open(DUR, "w").close()
    surec.wait(30)

    import coverage
    cov = coverage.Coverage(data_file=VERI)
    cov.load()
    html = os.path.join(tempfile.gettempdir(), "fistik_kapsam_html")
    cov.html_report(directory=html)
    satirlar = ["# Kod Kapsamı Raporu (kara kutu paketi → referans uygulama)", "",
                f"Tarih: {time.strftime('%Y-%m-%d %H:%M')}  ",
                f"Paket sonucu: {ozet[-1].strip() if ozet else '?'} (performans testi hariç; KK-54 yeniden başlatma "
                "testi dış sunucuda atlanır)", "",
                "Kara kutu paket uygulamanın kodunu görmez; bu ölçüm yalnızca *paketin hiç denemediği* kod "
                "yollarını bulmak içindir. Kapsam tek başına kalite ölçüsü değildir — yakalama gücünü "
                "mutasyon testi ölçer (`mutasyon/MUTASYON_RAPORU.md`).", "",
                "| Modül | Satır | Çalışmayan | Kapsam | Çalışmayan satırlar |", "|---|---:|---:|---:|---|"]
    top_s = top_k = 0
    for dosya in sorted(cov.get_data().measured_files()):
        _, calisabilir, _, eksik, eksik_metin = cov.analysis2(dosya)
        ad = os.path.relpath(dosya, UYG).replace("\\", "/")
        n, k = len(calisabilir), len(eksik)
        top_s += n
        top_k += k
        yuzde = 100 * (n - k) / n if n else 100
        satirlar.append(f"| `{ad}` | {n} | {k} | %{yuzde:.1f} | {eksik_metin or '—'} |")
    satirlar.append(f"| **Toplam** | **{top_s}** | **{top_k}** | **%{100 * (top_s - top_k) / top_s:.1f}** | |")
    satirlar += ["", "## Çalışmayan satırların yorumu", "",
                 "Aşağıdaki açıklama `araclar/kapsam_olc.py` içindeki YORUM sözlüğünden gelir; yeni bir boşluk "
                 "çıktığında ya test yazılır ya da neden gerekmediği buraya yazılır.", ""]
    satirlar += [f"- {y}" for y in YORUM]
    satirlar += ["", "Yeniden üretmek için: `python araclar/kapsam_olc.py` (ayrıntılı HTML rapor: "
                 "`%TEMP%/fistik_kapsam_html/index.html`)."]
    cikti = os.path.join(PAKET, "KAPSAM_RAPORU.md")
    open(cikti, "w", encoding="utf-8").write("\n".join(satirlar) + "\n")
    print("\n".join(satirlar[:12 + len(cov.get_data().measured_files()) + 1]))
    print("yazıldı:", cikti)


YORUM = [
    "`servis.py` kalıcılık bölümü (`_kaydet`, `_yukle`, dosyadan okuma): bu ölçümde sunucu test modunda "
    "(bellekte) çalışır. Bu kod KK-54 (`test_07_kalicilik.py`) ile, test modu kapalı ayrı bir sunucu "
    "sürecinde sınanır; o test dış sunucuya karşı atlandığı için burada görünmez. **Beklenen.**",
    "`api.py` KeyError / ValueError / TypeError yakalayıcıları: servis katmanı bu hataları zaten iş kuralı "
    "hatasına çevirdiği için normalde ulaşılmaz; beklenmedik bir hatanın 500 yerine JSON 400 dönmesi için "
    "**savunma amaçlı** duruyor.",
    "`api.py` `/` ve `/web/...`: tarayıcı arayüzünün statik dosyaları; arayüz sözleşmesinin parçası değil, "
    "ekran görüntüleriyle (`08_Rapor_ve_Tablolar/ekran_goruntuleri`) gösterildi.",
    "`dogrulama.py` IBAN'ın metin olmaması: servis katmanı IBAN'ı her zaman metne çevirdiği için HTTP "
    "üzerinden ulaşılamaz; fonksiyon tek başına kullanıldığında korur.",
    "Kalan tekil satırlar ölçümden sonra eklenen KK-59 satırlarıyla (NaN, true, biçimsiz zaman, "
    "saat dilimsiz zaman) kapatıldı; güncel durum için aracı yeniden çalıştırın.",
]

if __name__ == "__main__":
    main()
