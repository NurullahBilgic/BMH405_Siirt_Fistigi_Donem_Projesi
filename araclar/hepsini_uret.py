"""Tek komutla: tüm üretilen belgeleri yeniden üretir ve tüm denetimleri çalıştırır.

    python araclar/hepsini_uret.py            # belgeler + denetimler + test paketi
    python araclar/hepsini_uret.py --hizli    # test paketi ve PDF hariç

Sıra: belirsizlik/KK belgeleri (+izlenebilirlik, Gherkin denetimi) → arayüz sözleşmesi (+uygulama ile
iki yönlü denetim + gerçek yanıtların şemaya uygunluğu) → diyagramlar → test paketi → kod kapsamı → rapor → sunum → PDF (Word/PowerPoint varsa).
Bir adım başarısız olursa durur ve sıfırdan farklı çıkış kodu döner.
"""
import os
import subprocess
import sys

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HIZLI = "--hizli" in sys.argv
ORTAM = dict(os.environ, PYTHONIOENCODING="utf-8")

ADIMLAR = [
    ("Belirsizlik, kabul kriteri ve izlenebilirlik belgeleri", [sys.executable, "araclar/belge_uret.py"], KOK),
    ("Arayüz sözleşmesi (OpenAPI)", [sys.executable, "araclar/openapi_uret.py"], KOK),
    ("Diyagramlar", [sys.executable, "araclar/diyagram_ciz.py"], KOK),
]
if not HIZLI:
    ADIMLAR.append(("Kara kutu doğrulama paketi", [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"],
                    os.path.join(KOK, "04_Dogrulama_Paketi")))
    ADIMLAR.append(("Kod kapsamı ölçümü", [sys.executable, "araclar/kapsam_olc.py"], KOK))
ADIMLAR += [
    ("Ara teslim raporu (docx)", [sys.executable, "araclar/rapor_uret.py"], KOK),
    ("Sunum (pptx)", [sys.executable, "araclar/sunum_uret.py"], KOK),
    ("Yorumsuz kod kopyası (10_Kaynak_Kod)", [sys.executable, "araclar/kod_kopyasi_uret.py"], KOK),
]
if not HIZLI and os.name == "nt":
    ADIMLAR.append(("PDF dönüşümü", ["powershell", "-ExecutionPolicy", "Bypass", "-File", "araclar/pdf_yap.ps1"], KOK))


def sayilari_esitle():
    """Elle yazılmış belgelerdeki sayıları (test, KK, ADR…) gerçek değerlerle eşitler; eskimiş sayı kalmaz."""
    import re
    sys.path.insert(0, os.path.join(KOK, "araclar"))
    from belirsizlik_verisi import B
    from kabul_kriteri_verisi import KK
    from rapor_uret import adrler, kurallar, test_sayisi
    n_test, n_fonk = test_sayisi()
    n_kk, n_adr, n_kur, n_b = len(KK), len(adrler()), len(kurallar()), len(B)
    from belge_uret import senaryolar
    n_sen = sum(len(senaryolar(k["g"])) for k in KK)
    rapor = open(os.path.join(KOK, "04_Dogrulama_Paketi", "mutasyon", "MUTASYON_RAPORU.md"), encoding="utf-8").read()
    m = re.search(r"Mutant sayısı: (\d+) · Öldürülen: (\d+)", rapor)
    m_top, m_ol = m.group(1), m.group(2)
    kr = os.path.join(KOK, "04_Dogrulama_Paketi", "KAPSAM_RAPORU.md")
    km = re.search(r"\*\*Toplam\*\* \|[^%]*%([\d.]+)", open(kr, encoding="utf-8").read()) if os.path.exists(kr) else None
    kapsam = km.group(1).replace(".", ",") if km else "?"
    import yaml
    api_belge = yaml.safe_load(open(os.path.join(KOK, "02_Spesifikasyon", "openapi.yaml"), encoding="utf-8"))
    n_islem = sum(len(o) for o in api_belge["paths"].values())
    kurallar_ = [(r"\b\d+ test fonksiyonu", f"{n_fonk} test fonksiyonu"),
                 (r"\b\d+ test durumu", f"{n_test} test durumu"),
                 (r"\b\d+ kabul kriteri", f"{n_kk} kabul kriteri"),
                 (r"\b\d+ Gherkin senaryosu", f"{n_sen} Gherkin senaryosu"),
                 (r"\(\d+ senaryo, resmî", f"({n_sen} senaryo, resmî"),
                 (r"\*\*kabul kriterleri\*\* \(\d+, Gherkin\)", f"**kabul kriterleri** ({n_kk}, Gherkin)"),
                 (r"\*\*\d+ ADR\*\*", f"**{n_adr} ADR**"),
                 (r"ADR-001…\d+", f"ADR-001…{n_adr:03d}"),
                 (r"Kod kapsamı \(kara kutu paketi → referans uygulama\): %[\d,]+",
                  "Kod kapsamı (kara kutu paketi → referans uygulama): %" + kapsam),
                 (r"OpenAPI 3.0 şemasına uygun; \d+ işlem", f"OpenAPI 3.0 şemasına uygun; {n_islem} işlem"),
                 (r"\b\d+ kuralın hepsi", f"{n_kur} kuralın hepsi"),
                 (r"\b\d+ kural, \d+ KK", f"{n_kur} kural, {n_kk} KK"),
                 (r"\b\d+ belirsizliğin hepsi", f"{n_b} belirsizliğin hepsi"),
                 (r"mutasyon testi \(\d+/\d+\)", f"mutasyon testi ({m_ol}/{m_top})"),
                 (r"Mutasyon testi: \d+/\d+ bilinçli", f"Mutasyon testi: {m_ol}/{m_top} bilinçli"),
                 (r"mutasyon testi \d+/\d+", f"mutasyon testi {m_ol}/{m_top}")]
    dosyalar = ["00_OKU_BENI.md", "00_Hoca_Gereksinim_Kontrol_Listesi.md", "01_Analiz/01_Problem_Anlayisi.md",
                "03_Karar_Kayitlari/ADR-012.md", "04_Dogrulama_Paketi/README.md"]
    for d in dosyalar:
        yol = os.path.join(KOK, d)
        eski = open(yol, encoding="utf-8").read()
        yeni = eski
        for desen, deger in kurallar_:
            yeni = re.sub(desen, deger, yeni)
        if yeni != eski:
            open(yol, "w", encoding="utf-8").write(yeni)
            print("sayılar güncellendi:", d)
    print(f"Sayılar: {n_b} belirsizlik, {n_kur} kural, {n_kk} KK ({n_sen} senaryo), {n_fonk} test fonksiyonu, {n_test} test durumu, {n_adr} ADR")


ADIMLAR.insert(3, ("Belgelerdeki sayıların eşitlenmesi", [sys.executable, "araclar/hepsini_uret.py", "--sayi"], KOK))
if "--sayi" in sys.argv:
    sayilari_esitle()
    sys.exit(0)

for ad, komut, yer in ADIMLAR:
    print(f"\n=== {ad} ===", flush=True)
    r = subprocess.run(komut, cwd=yer, env=ORTAM)
    if r.returncode != 0:
        print(f"\n!!! BAŞARISIZ: {ad} (çıkış kodu {r.returncode})")
        sys.exit(r.returncode)
print("\nTümü tamam.")
