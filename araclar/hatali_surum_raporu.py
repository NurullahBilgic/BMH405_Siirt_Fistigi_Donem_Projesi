"""Hatalı sürüm bulgu raporu (notun %20'si: "hocanın hatalı sürümlerini yakalama").

Kara kutu paketini verilen bir sürüme karşı çalıştırır, başarısız her testi
test → kabul kriteri → iş kuralı → belirsizlik zinciriyle eşler ve teslim edilebilir bir rapor yazar.
Her bulgu için kuralın durumuna bakar:
  - kural KARAR (paydaşça kesinleşmiş) ya da değişmez ise  → "HATA (yüksek güven)"
  - kural yalnızca ÖNERİ/AÇIK ise                          → "HATA ya da yorum farkı": sürüm, müşterinin
    bizden farklı verdiği bir kararı uyguluyor olabilir; rapora yazmadan önce müşteri kararını kontrol edin.

Kullanım (proje kökünden):
    python araclar/hatali_surum_raporu.py --ad surum3 --url http://127.0.0.1:5050
    python araclar/hatali_surum_raporu.py --ad surum3 --komut "python C:\\hoca\\surum3\\app.py --port {port}"
    python araclar/hatali_surum_raporu.py --ad deneme --uygulama C:\\yol\\uygulama_kopyasi   (calistir.py'li klasör)
Çıktı: 04_Dogrulama_Paketi/bulgular/<ad>.md
"""
import argparse
import os
import re
import subprocess
import sys
import tempfile
import time
import xml.etree.ElementTree as ET

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAKET = os.path.join(KOK, "04_Dogrulama_Paketi")
sys.path.insert(0, os.path.join(KOK, "araclar"))
from kabul_kriteri_verisi import KK  # noqa: E402


def kural_durumlari():
    """05_Is_Kurallari.md: KURAL-xx → ÖNERİ / AÇIK / KARAR / değişmez."""
    md = open(os.path.join(KOK, "02_Spesifikasyon", "05_Is_Kurallari.md"), encoding="utf-8").read()
    durum = {}
    for blok in re.split(r"\n(?=- \*\*KURAL-)", md):
        m = re.match(r"- \*\*(KURAL-[A-Z]\d+)", blok)
        if not m:
            continue
        b = blok.split("\n## ")[0]
        if "değişmez" in b.lower() and "ÖNERİ (değişmez" in b:
            durum[m.group(1)] = "DEĞİŞMEZ"
        elif "KARAR" in b and "ÖNERİ" not in b:
            durum[m.group(1)] = "KARAR"
        elif "AÇIK" in b:
            durum[m.group(1)] = "AÇIK"
        else:
            durum[m.group(1)] = "ÖNERİ"
    return durum


def kk_bul(test_adi):
    ad = test_adi.split("[")[0]
    adaylar = [k for k in KK if ad.startswith(k["test"])]
    return max(adaylar, key=lambda k: len(k["test"])) if adaylar else None


def calistir(a, junit):
    ortam = dict(os.environ, PYTHONIOENCODING="utf-8")
    for k in ("FISTIK_URL", "FISTIK_KOMUT", "FISTIK_UYGULAMA"):
        ortam.pop(k, None)
    if a.url:
        ortam["FISTIK_URL"] = a.url
    if a.komut:
        ortam["FISTIK_KOMUT"] = a.komut
    if a.uygulama:
        ortam["FISTIK_UYGULAMA"] = os.path.abspath(a.uygulama)
    komut = [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-m", "not performans",
             f"--junitxml={junit}", "--tb=short"]
    bas = time.time()
    r = subprocess.run(komut, cwd=PAKET, env=ortam, capture_output=True, text=True, encoding="utf-8",
                       errors="replace")
    return r, time.time() - bas


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ad", required=True, help="Sürümün adı (rapor dosya adı olur)")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--url")
    g.add_argument("--komut")
    g.add_argument("--uygulama")
    a = ap.parse_args()

    junit = os.path.join(tempfile.mkdtemp(prefix="fistik_bulgu_"), "sonuc.xml")
    r, sure = calistir(a, junit)
    if not os.path.exists(junit):
        print(r.stdout[-3000:], r.stderr[-2000:])
        sys.exit("Paket çalışmadı (sistem başlatılamadı ya da sıfırlanamadı?)")
    kok = ET.parse(junit).getroot()
    durum = kural_durumlari()
    toplam, bulgular, atlanan = 0, [], 0
    for tc in kok.iter("testcase"):
        toplam += 1
        if tc.find("skipped") is not None:
            atlanan += 1
            continue
        hata = tc.find("failure") if tc.find("failure") is not None else tc.find("error")
        if hata is None:
            continue
        ad = tc.get("name")
        kk = kk_bul(ad)
        metin = (hata.get("message") or hata.text or "").strip()
        ilk = next((s.strip() for s in metin.splitlines() if s.strip()), "")[:220]
        kurallar = kk["kurallar"] if kk else []
        kesin = [k for k in kurallar if durum.get(k) in ("KARAR", "DEĞİŞMEZ")]
        guven = "HATA (yüksek güven)" if kesin or not kurallar else "HATA ya da yorum farkı"
        bulgular.append(dict(test=f"{tc.get('classname', '').split('.')[-1]}.py::{ad}", kk=kk, ilk=ilk,
                             guven=guven, kurallar=kurallar, metin=metin))

    kk_say = len({b["kk"]["id"] for b in bulgular if b["kk"]})
    satir = [f"# Hatalı sürüm bulgu raporu — `{a.ad}`", "",
             f"Tarih: {time.strftime('%Y-%m-%d %H:%M')} · Sınanan: `{a.url or a.komut or a.uygulama}` · "
             f"Süre: {sure:.0f} sn", "",
             f"**{toplam} test durumundan {len(bulgular)} başarısız, {atlanan} atlandı → "
             f"{kk_say} kabul kriteri çiğneniyor.**", "",
             "Güven sütunu: kuralı paydaşça kesinleşmiş (KARAR) ya da değişmez olan bulgular *yüksek güven*dir. "
             "Yalnızca grubun ÖNERİ'sine dayanan bulgularda sürüm, müşterinin bizden farklı verdiği bir kararı "
             "uyguluyor olabilir: rapora yazmadan önce müşteri saati kayıtlarını kontrol edin (Hafta 4).", "",
             "## Özet", "",
             "| # | Kabul kriteri | Kural(lar) | Belirsizlik | Güven | Başarısız test | İlk hata satırı |",
             "|---|---|---|---|---|---|---|"]
    for i, b in enumerate(bulgular, 1):
        kk = b["kk"]
        satir.append(f"| {i} | {kk['id'] + ' ' + kk['baslik'] if kk else '—'} | "
                     f"{', '.join(f'{k} ({durum.get(k, "?")})' for k in b['kurallar']) or '—'} | "
                     f"{', '.join(kk['b']) if kk and kk['b'] else '—'} | {b['guven']} | `{b['test']}` | "
                     f"`{b['ilk'].replace('|', '¦')}` |")
    if not bulgular:
        satir.append("| — | Hiçbir test başarısız olmadı | | | | | |")
    satir += ["", "## Ayrıntı (kabul kriteri ve gözlenen)", ""]
    goruldu = set()
    for b in bulgular:
        kk = b["kk"]
        if not kk or kk["id"] in goruldu:
            continue
        goruldu.add(kk["id"])
        ilgili = [x["test"] for x in bulgular if x["kk"] and x["kk"]["id"] == kk["id"]]
        satir += [f"### {kk['id']} — {kk['baslik']}", "",
                  f"- Başarısız testler: {', '.join(f'`{t}`' for t in ilgili)}",
                  f"- Kurallar: {', '.join(kk['kurallar'])} · Belirsizlik: {', '.join(kk['b']) or '—'}", "",
                  "Beklenen (kabul kriteri):", "", "```gherkin", kk["g"].strip(), "```", "",
                  "Gözlenen (ilk başarısız testin çıktısı):", "", "```",
                  "\n".join(b["metin"].splitlines()[:12]), "```", "",
                  "Tahmini hata: `____________` (ör. sınırda `>` yerine `>=`) · Tekrar üretme: "
                  f"`python -m pytest -k {kk['test'].rstrip('_')}`", ""]
    satir += ["---", "Bu rapor `araclar/hatali_surum_raporu.py` ile üretildi. Notlandırmaya giden bulgu tablosu "
              "`04_Dogrulama_Paketi/README.md` içindeki şablona aktarılır."]
    os.makedirs(os.path.join(PAKET, "bulgular"), exist_ok=True)
    cikti = os.path.join(PAKET, "bulgular", f"{a.ad}.md")
    open(cikti, "w", encoding="utf-8").write("\n".join(satir) + "\n")
    print(f"{toplam} test, {len(bulgular)} başarısız, {kk_say} KK · yazıldı: {cikti}")


if __name__ == "__main__":
    main()
