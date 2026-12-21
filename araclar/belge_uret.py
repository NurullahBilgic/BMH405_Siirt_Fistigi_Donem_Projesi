"""Tek kaynaktan belge üretimi + çapraz tutarlılık denetimi.

    python araclar/belge_uret.py

Üretir: belirsizlik kaydı (md, xlsx), Hafta 3 ödev S4, müşteri saati soruları, .feature dosyaları,
kabul kriterleri özeti, izlenebilirlik matrisi (md, xlsx).
Denetler (herhangi biri bozuksa çıkış kodu 1):
  1. Her kabul kriterinin doğrulama paketinde en az bir testi var.
  2. Paketteki her test adı listede bulunan bir kabul kriterine işaret ediyor.
  3. Kriterlerin andığı her belirsizlik ve her iş kuralı gerçekten var.
  4. 05_Is_Kurallari.md'deki her kural en az bir kabul kriterince sınanıyor.
  5. Her belirsizlik en az bir kabul kriterine bağlı.
"""
from __future__ import annotations

import os
import re
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from belirsizlik_verisi import B, TURLER  # noqa: E402
from kabul_kriteri_verisi import KK, OZELLIKLER  # noqa: E402

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
YOL = lambda *p: os.path.join(KOK, *p)  # noqa: E731




ESIK_B: set = set()  # main() içinde doldurulur

def test_durumu_sayisi():
    """pytest --collect-only ile gerçek test durumu sayısı (parametreler dahil)."""
    import subprocess
    r = subprocess.run([sys.executable, "-m", "pytest", "--collect-only", "-q", "-p", "no:cacheprovider"],
                       cwd=os.path.join(KOK, "04_Dogrulama_Paketi"), capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    m = re.search(r"(\d+) tests? collected", r.stdout)
    return m.group(1) if m else "?"

def yaz(yol, metin):
    os.makedirs(os.path.dirname(yol), exist_ok=True)
    with open(yol, "w", encoding="utf-8", newline="\n") as f:
        f.write(metin)


def kk_sirala(k):
    m = re.match(r"KK-(\d+)(\w*)", k)
    return int(m.group(1)), m.group(2)


KK.sort(key=lambda k: kk_sirala(k["id"]))
KK_IDS = {k["id"] for k in KK}
B_IDS = {b["no"] for b in B}

# --------------------------------------------------------------------------- denetimler
def testleri_oku():
    testler = []
    klasor = YOL("04_Dogrulama_Paketi")
    for ad in sorted(os.listdir(klasor)):
        if ad.startswith("test_") and ad.endswith(".py"):
            with open(os.path.join(klasor, ad), encoding="utf-8") as f:
                for satir in f:
                    m = re.match(r"def (test_\w+)\(", satir)
                    if m:
                        testler.append((ad, m.group(1)))
    return testler


def kurallari_oku():
    with open(YOL("02_Spesifikasyon", "05_Is_Kurallari.md"), encoding="utf-8") as f:
        return sorted(set(re.findall(r"\*\*(KURAL-[A-Z]\d+)", f.read())), key=lambda k: (k[6], int(k[7:])))


TESTLER = testleri_oku()
KURALLAR = kurallari_oku()
hatalar = []
kk_test = {}
for k in KK:
    eslesen = [(d, t) for d, t in TESTLER if t.startswith(k["test"])]
    if not eslesen:
        hatalar.append(f"{k['id']} için test yok ({k['test']}*)")
    kk_test[k["id"]] = eslesen
    for b in k["b"]:
        if b not in B_IDS:
            hatalar.append(f"{k['id']} olmayan belirsizliğe işaret ediyor: {b}")
    for r in k["kurallar"]:
        if not r.startswith("KS-") and r not in KURALLAR:
            hatalar.append(f"{k['id']} olmayan kurala işaret ediyor: {r}")
for d, t in TESTLER:
    for num in re.findall(r"KK(\d+\w?)", t.replace("_KK", " KK")):
        aday = "KK-" + num.rstrip("_")
        # KK51a..d ve KK52_KS01 gibi alt adları kökle eşle
        kok = re.match(r"KK-\d+b?", aday).group(0)
        if aday not in KK_IDS and kok not in KK_IDS and aday[:5] not in KK_IDS:
            hatalar.append(f"{d}::{t} listede olmayan kritere işaret ediyor: {aday}")
kural_kk = defaultdict(list)
for k in KK:
    for r in k["kurallar"]:
        kural_kk[r].append(k["id"])
kapsanmayan_kural = [r for r in KURALLAR if r not in kural_kk]
for r in kapsanmayan_kural:
    hatalar.append(f"{r} hiçbir kabul kriterince sınanmıyor")
b_kk = defaultdict(list)
for k in KK:
    for b in k["b"]:
        b_kk[b].append(k["id"])
for b in B:
    for kid in b["kk"]:
        if kid not in KK_IDS:
            hatalar.append(f"{b['no']} olmayan kritere işaret ediyor: {kid}")
    if not b["kk"] and b["no"] not in b_kk:
        hatalar.append(f"{b['no']} hiçbir kabul kriterine bağlı değil")
    if b["tur"] not in TURLER:
        hatalar.append(f"{b['no']} türü geçersiz: {b['tur']}")
    if len(b["yorumlar"]) < 2:
        hatalar.append(f"{b['no']} en az iki yorum içermeli")

MODUL = {"U": "servis.uretici_kaydet · dogrulama.py", "K": "alan.net_agirlik · servis.brut_tartim/dara_tartim",
         "Q": "alan.siniflandir · servis.kalite_gir", "F": "alan.uygulanacak_fiyat · servis.fiyat_gir",
         "O": "servis.teslimat_onayla", "S": "servis._stok_hareket · servis.stok_cikis",
         "A": "alan.avans_mahsubu · servis.avans_ver", "D": "alan.yasal_kesintiler · alan.odeme_hesapla",
         "P": "servis.odeme_hazirla · servis.odeme_islem · durumlar.py", "I": "servis.teslimat_iptal",
         "G": "api.py · servis._iz · alan.tl_yuvarla", "R": "servis.gunluk_rapor · servis.uretici_ekstresi",
         "KS": "api.py (tüm uç noktalar)"}


def modul(r):
    if r == "KS-10":
        return "servis.Sistem._kilit (RLock)"
    if r == "KS-05":
        return "servis._kaydet / _yukle (atomik yazma)"
    return MODUL["KS"] if r.startswith("KS-") else MODUL[r[6]]


# --------------------------------------------------------------------------- belirsizlik kaydı
UYARI = ("> ⚠️ Hocanın dağıttığı **problem tanımı belgesi** bu bilgisayarda bulunamadı. \"Cümle\" sütunu slayt 24'teki "
         "konu başlıklarından ve tipik müşteri anlatımından yazılmıştır. Belge elinize geçince her satırı belgedeki "
         "gerçek cümle (sayfa/satır) ile değiştirin; belgede olup burada olmayan cümleleri yeni satır olarak ekleyin.\n")


def kacis(s):
    return str(s).replace("|", "\\|").replace("\n", " ")


def belirsizlik_md():
    s = ["# Belirsizlik Kaydı", "",
         "> BMH-405 · Siirt Fıstığı Alım ve Üretici Ödeme Sistemi · Hafta 4 slayt 24 biçimi (No · Cümle · Tür · Olası yorumlar · Soru · Karar · Kaynak) "
         "+ *LLM'in sessiz varsayımı*, *öncelik* ve *izlenebilirlik* sütunları eklenmiştir.",
         "> Kural: Cevapsız kalan belirsizlik **AÇIK** diye işaretlenir; asla gizli bir varsayıma dönüşmez. "
         "**ÖNERİ** satırlarındaki karar grubun önerisidir, paydaş kararı değildir; müşteri saatinde teyit edilince **KARAR** olur "
         "ve *Kaynak* sütununa \"Müşteri saati N, tarih\" yazılır.", "", UYARI,
         "Üretim: `python araclar/belge_uret.py` (kaynak: `araclar/belirsizlik_verisi.py`). Excel sürümü: "
         "`08_Rapor_ve_Tablolar/Belirsizlik_Kaydi.xlsx`.", "",
         "## Özet", ""]
    tur_say = defaultdict(int)
    durum_say = defaultdict(int)
    for b in B:
        tur_say[b["tur"]] += 1
        durum_say[b["durum"]] += 1
    s.append(f"Toplam **{len(B)}** belirsizlik · " + " · ".join(f"{t}: {tur_say[t]}" for t in TURLER))
    s.append("")
    s.append("Durum: " + " · ".join(f"{d}: {n}" for d, n in sorted(durum_say.items())) +
             " · Öncelik 1 (en riskli): " + str(sum(1 for b in B if b["oncelik"] == 1)))
    s += ["", "## Kayıt", "",
          "| No | Konu | Cümle | Tür | Olası yorumlar | LLM'in sessiz varsayımı | Soru (müşteri saati) | Karar / öneri | Durum | Kaynak | Öncelik | Kural · KK |",
          "|---|---|---|---|---|---|---|---|---|---|:-:|---|"]
    for b in B:
        yorum = "<br>".join(f"({chr(97 + i)}) {kacis(y)}" for i, y in enumerate(b["yorumlar"]))
        s.append(f"| **{b['no']}** | {b['konu']} | {kacis(b['cumle'])} | {b['tur']} | {yorum} | {kacis(b['llm'])} | "
                 f"{kacis(b['soru'])} | {kacis(b['oneri'])} | **{b['durum']}** | {b['kaynak']} | {b['oncelik']} | "
                 f"{', '.join(b['kurallar'])}<br>{', '.join(b['kk'])} |")
    s += ["", "## Güncelleme günlüğü", "", "| Tarih | Müşteri saati | Değişen satırlar | Not |", "|---|---|---|---|",
          "| (H3) | — | B-01…B-35 | İlk kayıt (problem tanımı okuması + vurgu tekniği + LLM'e \"önce bana sor\" istemi) |",
          "| (H4) | MS1 | | Cevapları buraya işleyin: ÖNERİ → KARAR, Kaynak = \"MS1, gg.aa.yyyy\" |",
          "| (H5) | MS2 | | |", "| (H6–8) | MS3+ | | |", ""]
    return "\n".join(s)


def odev_s4_md():
    secilen = sorted(B, key=lambda b: (b["oncelik"], b["no"]))[:15]
    s = ["# Hafta 3 Ödevi · Soru 4 (Dönem projesi, 15 puan)", "",
         "> **Soru:** Problem tanımı belgesinde en az 10 belirsizlik bulunuz. Her biri için bir LLM'in sessizce "
         "yapabileceği bir varsayım yazınız. (Hafta 4 müşteri saatinde kullanılacak.)",
         "> **Puanlama (slayt notu):** her anlamlı belirsizlik 1 p, her belirsizlik için makul bir LLM varsayımı 0,5 p.", "",
         UYARI,
         "Aşağıda en riskli **15** belirsizlik verilmiştir (Hafta 3 kapanış slaytı en az 15 belirsizlik listelemeyi ister; "
         "tam liste: `03_Belirsizlik_Kaydi.md`, 35 kayıt). Bulma yöntemi: (1) slayt 24'teki 8 konunun her cümlesine "
         "vurgu tekniği (Gause & Weinberg), (2) altı belirsizlik türü kontrol listesi, (3) aynı istemi bir LLM'e "
         "\"bunu kodla\" ve \"önce bana sor\" diye ayrı ayrı verip çıktıları karşılaştırma (Hafta 4 slayt 22).", ""]
    for i, b in enumerate(secilen, 1):
        s += [f"## {i}. {b['no']} · {b['konu']} · *{b['tur']}*", "",
              f"**Cümle:** {b['cumle']}", "",
              "**Olası yorumlar:** " + " · ".join(f"({chr(97 + j)}) {y}" for j, y in enumerate(b["yorumlar"])), "",
              f"**Bir LLM'in sessizce yapacağı varsayım:** {b['llm']}", "",
              f"**Müşteriye soracağımız soru:** {b['soru']}", ""]
    s += ["---", "", f"Toplam: {len(secilen)} belirsizlik × 1 p + {len(secilen)} LLM varsayımı × 0,5 p "
          f"(ödev 10 belirsizlik istiyor; fazlası müşteri saati hazırlığıdır).", ""]
    return "\n".join(s)


def musteri_saati_md():
    s = ["# Müşteri Saati Soru Listeleri", "",
         "> Kurallar (Hafta 4 slayt 27): sorular **yazılı ve önceliklendirilmiş**; önce en riskli belirsizlik. "
         "Güçlü soru = **senaryo** verir, **seçenekleri açar**, **nedenini** sorar (slayt 25). Çözümü dayatan ya da "
         "evet/hayır ile kapanan soru sorulmaz. Cevap hemen belirsizlik kaydına işlenir; cevabı gereksinime "
         "dönüştürmek grubun işidir.", "",
         "> Gerçekçilik: Müşteri \"bilmiyorum\" ya da \"siz ne önerirsiniz?\" diyebilir. Bu durumda grubun önerisi "
         "(belirsizlik kaydındaki *Karar/öneri* sütunu) gerekçesiyle sunulur ve onayı istenir; onaylanmazsa satır AÇIK kalır.", ""]
    adlar = {"MS1": "Müşteri saati 1 (Hafta 4 Ders 2) — en riskli belirsizlikler",
             "MS2": "Müşteri saati 2 (Hafta 5 Ders 2) — kabul kriterlerini yazarken çıkanlar",
             "MS3": "Müşteri saati 3+ (Hafta 6–8) — kalan sınırlar ve kalite senaryoları"}
    for ms in ("MS1", "MS2", "MS3"):
        grup = sorted((b for b in B if b["ms"] == ms), key=lambda b: (b["oncelik"], b["no"]))
        s += [f"## {adlar[ms]}", ""]
        if ms == "MS2":
            s += ["Hafta 4 ödevi: *\"İkinci müşteri saati için üç yeni soru hazırlayın.\"* → ilk üç soru (★) bu ödevin cevabıdır.", ""]
        for i, b in enumerate(grup, 1):
            yildiz = " ★" if ms == "MS2" and i <= 3 else ""
            s += [f"**{i}. ({b['no']}, öncelik {b['oncelik']}){yildiz}** {b['soru']}", "",
                  f"- *Neden soruyoruz:* yanlış varsayım → {b['llm']}",
                  f"- *Açtığımız seçenekler:* " + " / ".join(b["yorumlar"]),
                  f"- *Cevap gelmezse önerimiz:* {b['oneri']}",
                  f"- *Cevabın değiştireceği yerler:* {', '.join(b['kurallar'])} · {', '.join(b['kk'])}", ""]
    s += ["## Cevap işleme kontrol listesi", "",
          "1. Cevabı ortak belgeden kopyalayıp belirsizlik kaydında *Karar* ve *Kaynak* sütunlarına yaz (durum: KARAR).",
          "2. `05_Is_Kurallari.md`'de ilgili kuralın etiketini ÖNERİ → KARAR yap; değer değiştiyse parametreyi güncelle.",
          "3. Etkilenen kabul kriterlerinin somut değerlerini güncelle (`araclar/kabul_kriteri_verisi.py`).",
          "4. Testleri güncelle, `python -m pytest` ve `python mutasyon/mutasyon_testi.py` çalıştır.",
          "5. Kararın gerekçesi önemliyse bir ADR yaz (`03_Karar_Kayitlari`).",
          "6. `python araclar/belge_uret.py` ile belgeleri yeniden üret; izlenebilirlik denetimi temiz geçmeli.", ""]
    return "\n".join(s)


# --------------------------------------------------------------------------- kabul kriterleri
def senaryolar(g):
    """Bir KK'nın Gherkin metnini senaryo bloklarına böler (bir KK birden çok tek-olaylı senaryo içerebilir)."""
    bloklar, simdiki = [], []
    for satir in g.strip("\n").split("\n"):
        if satir.lstrip().startswith(("Senaryo:", "Senaryo taslağı:")) and simdiki:
            bloklar.append(simdiki)
            simdiki = []
        if satir.strip() or simdiki:
            simdiki.append(satir)
    bloklar.append(simdiki)
    for blok in bloklar:                      # senaryolar arasındaki boş satırlar bloğun sonunda kalmasın
        while blok and not blok[-1].strip():
            blok.pop()
    return bloklar


def tek_olay_denetimi():
    """Hafta 5, slayt 23: "Her kriter yalnızca bir olayı sınar." Her senaryoda tam bir 'Eğer ki' olmalı ve
    olay adımı 'Ve' ile uzatılmamalı (ikinci olay gizlenmesin)."""
    sorun = []
    for k in KK:
        for i, blok in enumerate(senaryolar(k["g"]), 1):
            def adim(t):
                for a in ("Diyelim ki", "Eğer ki", "O zaman"):
                    if t.startswith(a):
                        return a
                return t.split(" ")[0]
            adimlar = [adim(s.strip()) for s in blok[1:] if s.strip() and not s.strip().startswith(("|", "Örnekler", "#"))]
            olay = sum(1 for a in adimlar if a == "Eğer ki")
            if olay != 1:
                sorun.append(f"{k['id']} senaryo {i}: {olay} 'Eğer ki' adımı var (tek olay olmalı)")
                continue
            j = adimlar.index("Eğer ki")
            if "O zaman" not in adimlar[j + 1:] or "O zaman" in adimlar[:j]:
                sorun.append(f"{k['id']} senaryo {i}: adım sırası Diyelim ki → Eğer ki → O zaman olmalı")
            if j + 1 < len(adimlar) and adimlar[j + 1] in ("Ve", "Ama"):
                sorun.append(f"{k['id']} senaryo {i}: olay adımı 'Ve' ile uzatılmış (ikinci olay)")
    return sorun


def esik_belirsizlikleri():
    """Parametre tablosunda (05 §1) değeri ÖNERİ/AÇIK olan eşiklerin belirsizlik numaraları."""
    md = open(YOL("02_Spesifikasyon", "05_Is_Kurallari.md"), encoding="utf-8").read()
    bolum = md.split("## 1. Parametreler")[1].split("\n## ")[0]
    return {b for satir in bolum.splitlines() if satir.startswith("| `") and ("ÖNERİ" in satir or "AÇIK" in satir)
            for b in re.findall(r"B-\d+", satir)}


def oneri_esikli(k):
    """Müşterinin henüz onaylamadığı bir sayıya (eşik/oran) dayanan kriter mi? (Hafta 4: sayıyı mühendis uyduramaz)"""
    return bool(set(k["b"]) & ESIK_B)


def feature_dosyalari():
    gruplar = defaultdict(list)
    for k in KK:
        gruplar[k["oz"]].append(k)
    for oz, ad in OZELLIKLER.items():
        s = ["# language: tr", f"# Kaynak: araclar/kabul_kriteri_verisi.py · Kurallar: 02_Spesifikasyon/05_Is_Kurallari.md", "",
             f"Özellik: {ad}", "  Siirt Fıstığı Alım ve Üretici Ödeme Sistemi — dışarıdan gözlenebilir davranış (HTTP/JSON arayüzü).", "",
             "  Geçmiş:", "    Diyelim ki parametreler 05_Is_Kurallari.md §1'deki varsayılan değerlerde",
             "    Ve tüm zamanlar Europe/Istanbul (+03:00) saatinde", "",
             "  # @öneri_eşik: senaryodaki sayı (eşik, oran, sınır) müşteri saatinde henüz teyit edilmedi;",
             "  # değer değişirse yalnızca parametre ve bu senaryonun sayıları güncellenir.", ""]
        for k in gruplar[oz]:
            etiket = f"  @{k['id']} @{k['moscow']} " + " ".join("@" + r for r in k["kurallar"]) + \
                     ("" if not k["b"] else " " + " ".join("@" + b for b in k["b"])) + \
                     (" @öneri_eşik" if oneri_esikli(k) else "")
            bloklar = senaryolar(k["g"])
            for i, satirlar in enumerate(bloklar, 1):
                no = f"{k['id']}" + (f" ({i}/{len(bloklar)})" if len(bloklar) > 1 else "")
                s.append(etiket)
                s.append("  " + satirlar[0].strip().replace("Senaryo taslağı:", f"Senaryo taslağı: {no} {k['baslik']} —", 1)
                         .replace("Senaryo:", f"Senaryo: {no} {k['baslik']} —", 1))
                for satir in satirlar[1:]:
                    s.append("  " + satir if satir.strip() else "")
                s.append("")
        yaz(YOL("02_Spesifikasyon", "kabul_kriterleri", f"{oz}.feature"), "\n".join(s))


def kabul_md():
    say = defaultdict(int)
    for k in KK:
        say[k["moscow"]] += 1
    s = ["# Kabul Kriterleri", "",
         "> Hafta 5: *\"Kabul kriterleri, teslim alırken neye bakacağınızı baştan yazmaktır.\"* Her kriter dışarıdan "
         "gözlenebilir, tek bir olayı sınar, somut değerler ve sınır değerleri içerir (Given-When-Then = Diyelim ki / "
         "Eğer ki / O zaman). Gherkin dosyaları: `kabul_kriterleri/*.feature`. Her kriterin kara kutu testi "
         "`04_Dogrulama_Paketi` içindedir; eşleme bu belgenin son sütunundadır ve `araclar/belge_uret.py` tarafından "
         "otomatik denetlenir.", "",
         f"Toplam **{len(KK)}** kriter · Must: {say['Must']} · Should: {say['Should']} · Could: {say['Could']} · "
         f"Bu kriterleri sınayan test fonksiyonu: {len({t for v in kk_test.values() for _, t in v})} "
         f"(parametrelerle birlikte {test_durumu_sayisi()} test durumu). KK-56 numarası değişiklik talebi provası "
         "(DT-2) için ayrılmıştır; prova ana dalda değil `06_Degisiklik_Talebi_Hazirligi/DT-2_prova.diff` içindedir.", "",
         f"**⚑ = `@öneri_eşik`** ({sum(1 for k in KK if oneri_esikli(k))} kriter): senaryodaki sayı (eşik, oran, sınır) grubun "
         "önerisidir, müşteri saatinde henüz teyit edilmedi (Hafta 4: *sayıyı mühendis uyduramaz*). Davranış "
         "(ör. \"eşiğin kendisi kabul\") kriterin özüdür; sayı değişirse yalnızca parametre ve senaryodaki değer güncellenir. "
         "Her senaryo tek bir olayı sınar; bir kriterin birden çok senaryosu olabilir ve `belge_uret.py` bunu denetler.", "",
         "| KK | Başlık | MoSCoW | İş kuralları | Belirsizlik | Kara kutu testi |", "|---|---|---|---|---|---|"]
    for k in KK:
        testler = "<br>".join(f"`{d}::{t}`" for d, t in kk_test[k["id"]])
        s.append(f"| **{k['id']}** | {k['baslik']}{' ⚑' if oneri_esikli(k) else ''} | {k['moscow']} | {', '.join(k['kurallar'])} | {', '.join(k['b']) or '—'} | {testler} |")
    s += ["", "## Kriterler (Gherkin)", ""]
    for oz, ad in OZELLIKLER.items():
        s += [f"### {ad}", ""]
        for k in (x for x in KK if x["oz"] == oz):
            s += [f"**{k['id']} — {k['baslik']}** *( {k['moscow']} · {', '.join(k['kurallar'])} )*", "", "```gherkin", k["g"], "```", ""]
    return "\n".join(s)


# --------------------------------------------------------------------------- izlenebilirlik
def izlenebilirlik_md():
    s = ["# İzlenebilirlik Matrisi", "",
         "> Belirsizlik → iş kuralı → kabul kriteri → kara kutu testi → kod. Değişiklik talebinde (Hafta 11) etki analizi "
         "bu tablodan başlar: değişen kuralın satırı, dokunulacak testleri ve kod modüllerini gösterir.", "",
         "## 1. İş kuralı → kabul kriteri → test → kod", "",
         "| İş kuralı | Kabul kriterleri | Test sayısı | Kod (modül.fonksiyon) |", "|---|---|:-:|---|"]
    for r in KURALLAR + ["KS-01", "KS-05", "KS-10"]:
        kks = kural_kk.get(r, [])
        nt = len({t for kid in kks for _, t in kk_test[kid]})
        s.append(f"| {r} | {', '.join(kks) or '**KAPSANMIYOR**'} | {nt} | {modul(r)} |")
    s += ["", "## 2. Belirsizlik → kural → kabul kriteri", "", "| Belirsizlik | Tür | Durum | Kurallar | Kabul kriterleri |", "|---|---|---|---|---|"]
    for b in B:
        kks = sorted(set(b["kk"]) | set(b_kk.get(b["no"], [])), key=kk_sirala)
        s.append(f"| {b['no']} | {b['tur']} | {b['durum']} | {', '.join(b['kurallar'])} | {', '.join(kks)} |")
    s += ["", "## 3. Denetim sonucu", ""]
    s += ["✅ Tüm denetimler geçti (her kriterin testi var, her test bir kritere bağlı, her kural en az bir kriterle sınanıyor, "
          "her belirsizlik bir kritere bağlı)."] if not hatalar else ["❌ Sorunlar:"] + [f"- {h}" for h in hatalar]
    s.append("")
    return "\n".join(s)


def excel():
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter

    def sayfa(ws, basliklar, satirlar, genislik):
        ws.append(basliklar)
        for c in ws[1]:
            c.font = Font(bold=True, color="FFFFFF")
            c.fill = PatternFill("solid", fgColor="4A6B2A")
            c.alignment = Alignment(wrap_text=True, vertical="center")
        for r in satirlar:
            ws.append(r)
        for i, g in enumerate(genislik, 1):
            ws.column_dimensions[get_column_letter(i)].width = g
        for row in ws.iter_rows(min_row=2):
            for c in row:
                c.alignment = Alignment(wrap_text=True, vertical="top")
        ws.freeze_panes = "B2"
        ws.auto_filter.ref = ws.dimensions

    wb = Workbook()
    ws = wb.active
    ws.title = "Belirsizlik Kaydı"
    sayfa(ws, ["No", "Konu", "Cümle", "Tür", "Olası yorumlar", "LLM'in sessiz varsayımı", "Soru", "Karar / öneri",
               "Durum", "Kaynak", "Öncelik", "Müşteri saati", "Kurallar", "Kabul kriterleri"],
          [[b["no"], b["konu"], b["cumle"], b["tur"], "\n".join(f"({chr(97 + i)}) {y}" for i, y in enumerate(b["yorumlar"])),
            b["llm"], b["soru"], b["oneri"], b["durum"], b["kaynak"], b["oncelik"], b["ms"], ", ".join(b["kurallar"]),
            ", ".join(b["kk"])] for b in B],
          [7, 14, 32, 11, 40, 36, 48, 40, 9, 12, 8, 9, 18, 18])
    renk = {"AÇIK": "F8D7DA", "ÖNERİ": "FFF3CD", "KARAR": "D4EDDA"}
    for row in ws.iter_rows(min_row=2):
        row[8].fill = PatternFill("solid", fgColor=renk.get(row[8].value, "FFFFFF"))
    wb.save(YOL("08_Rapor_ve_Tablolar", "Belirsizlik_Kaydi.xlsx"))

    wb = Workbook()
    ws = wb.active
    ws.title = "Kural-KK-Test-Kod"
    sayfa(ws, ["İş kuralı", "Kabul kriterleri", "Testler", "Kod"],
          [[r, ", ".join(kural_kk.get(r, [])), "\n".join(sorted({f"{d}::{t}" for kid in kural_kk.get(r, []) for d, t in kk_test[kid]})),
            modul(r)] for r in KURALLAR + ["KS-01", "KS-05", "KS-10"]], [12, 30, 80, 45])
    ws = wb.create_sheet("Kabul Kriterleri")
    sayfa(ws, ["KK", "Başlık", "MoSCoW", "Özellik", "Kurallar", "Belirsizlikler", "Testler", "Gherkin"],
          [[k["id"], k["baslik"], k["moscow"], OZELLIKLER[k["oz"]], ", ".join(k["kurallar"]), ", ".join(k["b"]),
            "\n".join(f"{d}::{t}" for d, t in kk_test[k["id"]]), k["g"]] for k in KK], [8, 40, 9, 22, 22, 18, 60, 90])
    ws = wb.create_sheet("Belirsizlik-KK")
    sayfa(ws, ["Belirsizlik", "Tür", "Durum", "Öncelik", "Kurallar", "Kabul kriterleri"],
          [[b["no"], b["tur"], b["durum"], b["oncelik"], ", ".join(b["kurallar"]),
            ", ".join(sorted(set(b["kk"]) | set(b_kk.get(b["no"], [])), key=kk_sirala))] for b in B], [10, 12, 9, 8, 30, 40])
    # kural x KK ızgarası
    ws = wb.create_sheet("Matris (kural x KK)")
    ws.append(["Kural \\ KK"] + [k["id"] for k in KK])
    for r in KURALLAR + ["KS-01", "KS-05", "KS-10"]:
        ws.append([r] + ["●" if r in k["kurallar"] else "" for k in KK])
    for c in ws[1]:
        c.font = Font(bold=True)
        c.alignment = Alignment(text_rotation=90)
    for i in range(2, len(KK) + 2):
        ws.column_dimensions[get_column_letter(i)].width = 3.5
    ws.column_dimensions["A"].width = 11
    ws.freeze_panes = "B2"
    wb.save(YOL("08_Rapor_ve_Tablolar", "Izlenebilirlik_Matrisi.xlsx"))


def durum_tutarliligi():
    """09_Durum_Makineleri.md'deki geçiş tabloları + Mermaid kaynakları ile durumlar.py'deki tablolar aynı
    (kaynak → hedef) çiftlerini içermeli. Spesifikasyon önce yazıldı; bu denetim kodun ondan sapmadığını gösterir."""
    sys.path.insert(0, YOL("05_Uygulama"))
    from fistik import durumlar as d
    md = open(YOL("02_Spesifikasyon", "09_Durum_Makineleri.md"), encoding="utf-8").read()
    bolum = {"Teslimat": md.split("## 1. Teslimat")[1].split("## 2.")[0],
             "Ödeme": md.split("## 2. Ödeme")[1].split("## 3.")[0]}
    kod = {"Teslimat": {(k, h) for o, ks in d.TESLIMAT_GECISLERI.items() for k in ks for h in d.TESLIMAT_HEDEF[o]},
           "Ödeme": {(k, h) for ks, h in d.ODEME_GECISLERI.values() for k in ks}}
    # kalite olayının hedefleri kaynağa göre ayrışmaz (aynı kaynaktan üç hedef); kod kümesi bu açılımı içerir
    mermaid = re.findall(r"```mermaid\n(.*?)```", md, re.S)
    sorun = []
    for i, (ad, metin) in enumerate(bolum.items()):
        tablo, onceki = set(), None
        for satir in metin.splitlines():
            h = [x.strip() for x in satir.strip().strip("|").split("|")]
            if len(h) < 4 or not re.fullmatch(r"[A-Z_ ,″]+", h[0] or "-") or h[0] == "(başlangıç)":
                continue
            kaynaklar = onceki if h[0] == "″" else [x.strip() for x in h[0].split(",")]
            onceki = kaynaklar
            tablo |= {(k, h[3]) for k in kaynaklar}
        mer = {(a, b) for a, b in re.findall(r"^\s*(\w+) --> (\w+)", mermaid[i], re.M) if a != "[*]" and b != "[*]"}
        for adi, kume in (("spesifikasyon tablosu", tablo), ("Mermaid kaynağı", mer)):
            for f in sorted(kod[ad] - kume):
                sorun.append(f"{ad}: koddaki geçiş {f[0]} → {f[1]} {adi}nda yok")
            for f in sorted(kume - kod[ad]):
                sorun.append(f"{ad}: {adi}ndaki geçiş {f[0]} → {f[1]} kodda yok")
    print(f"Durum makineleri: {len(kod['Teslimat'])} teslimat + {len(kod['Ödeme'])} ödeme geçişi; "
          f"spesifikasyon tablosu, Mermaid ve kod karşılaştırıldı")
    return sorun


def main():
    ESIK_B.update(esik_belirsizlikleri())
    yaz(YOL("01_Analiz", "03_Belirsizlik_Kaydi.md"), belirsizlik_md())
    yaz(YOL("01_Analiz", "04_Hafta3_Odev_S4.md"), odev_s4_md())
    yaz(YOL("01_Analiz", "05_Musteri_Saati_Sorulari.md"), musteri_saati_md())
    feature_dosyalari()
    yaz(YOL("02_Spesifikasyon", "06_Kabul_Kriterleri.md"), kabul_md())
    yaz(YOL("08_Rapor_ve_Tablolar", "Izlenebilirlik_Matrisi.md"), izlenebilirlik_md())
    excel()
    # Gherkin sözdizimi denetimi (resmî ayrıştırıcı, Türkçe anahtar sözcükler)
    try:
        from gherkin.parser import Parser
        senaryo = 0
        for ad in sorted(os.listdir(YOL("02_Spesifikasyon", "kabul_kriterleri"))):
            if ad.endswith(".feature"):
                try:
                    ag = Parser().parse(open(YOL("02_Spesifikasyon", "kabul_kriterleri", ad), encoding="utf-8").read())
                    senaryo += sum(1 for c in ag["feature"]["children"] if "scenario" in c)
                except Exception as e:  # noqa: BLE001
                    hatalar.append(f"Gherkin sözdizimi hatası {ad}: {e}")
        beklenen = sum(len(senaryolar(k["g"])) for k in KK)
        if senaryo != beklenen:
            hatalar.append(f"Gherkin senaryo sayısı {senaryo} ≠ beklenen {beklenen}")
        print(f"Gherkin: {senaryo} senaryo ayrıştırıldı")
    except ImportError:
        print("Uyarı: gherkin-official kurulu değil; Gherkin denetimi atlandı")
    hatalar.extend(durum_tutarliligi())
    hatalar.extend(tek_olay_denetimi())
    print(f"{len(B)} belirsizlik, {len(KK)} kabul kriteri, {len(TESTLER)} test fonksiyonu, {len(KURALLAR)} iş kuralı")
    if hatalar:
        print("DENETİM SORUNLARI:")
        for h in hatalar:
            print(" -", h)
        return 1
    print("Denetim: TEMİZ")
    return 0


if __name__ == "__main__":
    sys.exit(main())
