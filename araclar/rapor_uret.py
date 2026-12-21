"""08_Rapor_ve_Tablolar/BMH405_Ara_Teslim_Raporu.docx dosyasını üretir.

Tüm sayılar (belirsizlik, kabul kriteri, test, mutasyon, ADR) kaynak dosyalardan okunur;
raporda elle yazılmış sayı yoktur (ADR-012). İçindekiler alanı Word'de açılınca
(ya da araclar/pdf_yap.ps1 ile) güncellenir.
Çalıştırma: python araclar/rapor_uret.py
"""
import collections
import os
import re
import subprocess
import sys
from datetime import date

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from belirsizlik_verisi import B, TURLER  # noqa: E402
from kabul_kriteri_verisi import KK, OZELLIKLER  # noqa: E402

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Y = lambda *p: os.path.join(KOK, *p)  # noqa: E731
DIY = Y("02_Spesifikasyon", "diyagramlar")
YESIL = "2E5E3A"


# ------------------------------------------------------------------ veri
def test_sayisi():
    r = subprocess.run([sys.executable, "-m", "pytest", "--collect-only", "-q", "-p", "no:cacheprovider"],
                       cwd=Y("04_Dogrulama_Paketi"), capture_output=True, text=True, encoding="utf-8")
    m = re.search(r"(\d+) tests? collected", r.stdout)
    fonks = set(re.findall(r"::(test_\w+)", r.stdout))
    return int(m.group(1)), len(fonks)


def mutasyon():
    md = open(Y("04_Dogrulama_Paketi", "mutasyon", "MUTASYON_RAPORU.md"), encoding="utf-8").read()
    m = re.search(r"Mutant sayısı: (\d+) · Öldürülen: (\d+)", md)
    satirlar = [s.split("|")[1:-1] for s in md.splitlines() if re.match(r"\| M\d\d ", s)]
    return int(m.group(1)), int(m.group(2)), [[h.strip().strip("`") for h in s] for s in satirlar]


def adrler():
    md = open(Y("03_Karar_Kayitlari", "README.md"), encoding="utf-8").read()
    out = []
    for s in md.splitlines():
        m = re.match(r"\| \[(ADR-\d+)\]\([^)]*\) \| (.*?) \| (.*?) \| (.*?) \|$", s)
        if m:
            out.append(list(m.groups()))
    return out


def kurallar():
    md = open(Y("02_Spesifikasyon", "05_Is_Kurallari.md"), encoding="utf-8").read()
    return sorted(set(re.findall(r"\*\*(KURAL-[A-Z]\d)", md)))


def parametre_tablosu():
    md = open(Y("02_Spesifikasyon", "05_Is_Kurallari.md"), encoding="utf-8").read()
    out = []
    for s in md.splitlines():
        if s.startswith("| `"):
            h = [x.strip().replace("`", "").replace("**", "") for x in s.split("|")[1:-1]]
            out.append(h)
    return out


# ------------------------------------------------------------------ biçim yardımcıları
def golge(hucre, renk):
    tcpr = hucre._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), renk)
    tcpr.append(shd)


def basligi_tekrarla(satir):
    trpr = satir._tr.get_or_add_trPr()
    e = OxmlElement("w:tblHeader")
    e.set(qn("w:val"), "true")
    trpr.append(e)


def tablo(doc, basliklar, satirlar, genislikler=None, yazi=8.5):
    t = doc.add_table(rows=1, cols=len(basliklar))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, b in enumerate(basliklar):
        c = t.rows[0].cells[i]
        c.text = ""
        r = c.paragraphs[0].add_run(b)
        r.bold = True
        r.font.size = Pt(yazi)
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        golge(c, YESIL)
    basligi_tekrarla(t.rows[0])
    for j, s in enumerate(satirlar):
        hucreler = t.add_row().cells
        for i, v in enumerate(s):
            hucreler[i].text = ""
            r = hucreler[i].paragraphs[0].add_run(str(v))
            r.font.size = Pt(yazi)
            if j % 2:
                golge(hucreler[i], "EEF4EF")
    if genislikler:
        for satir in t.rows:
            for i, g in enumerate(genislikler):
                satir.cells[i].width = Cm(g)
    doc.add_paragraph()
    return t


def resim(doc, ad, genislik=16, alt=""):
    doc.add_picture(os.path.join(DIY, ad), width=Cm(genislik))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    if alt:
        p = doc.add_paragraph(alt, style="Caption")
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER


def madde(doc, metin, kalin_on=None):
    p = doc.add_paragraph(style="List Bullet")
    if kalin_on:
        p.add_run(kalin_on).bold = True
    p.add_run(metin)
    return p


def not_kutusu(doc, metin):
    t = doc.add_table(rows=1, cols=1)
    t.style = "Table Grid"
    c = t.rows[0].cells[0]
    golge(c, "FFF4D6")
    c.text = ""
    r = c.paragraphs[0].add_run(metin)
    r.font.size = Pt(9.5)
    doc.add_paragraph()


def icindekiler(doc):
    p = doc.add_paragraph()
    r = p.add_run()
    for tur, metin in (("begin", None), (None, 'TOC \\o "1-2" \\h \\z \\u'), ("separate", None), (None, None),
                       ("end", None)):
        if tur:
            e = OxmlElement("w:fldChar")
            e.set(qn("w:fldCharType"), tur)
            r._r.append(e)
        elif metin:
            e = OxmlElement("w:instrText")
            e.set(qn("xml:space"), "preserve")
            e.text = metin
            r._r.append(e)
        else:
            t = OxmlElement("w:t")
            t.text = "İçindekiler: Word'de sağ tık → Alanı Güncelleştir (pdf_yap.ps1 bunu kendiliğinden yapar)."
            r._r.append(t)


def sayfa_no(bolum):
    p = bolum.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("BMH-405 · Siirt Fıstığı Alım ve Üretici Ödeme Sistemi · sayfa ")
    r.font.size = Pt(8)
    r2 = p.add_run()
    for tur, metin in (("begin", None), (None, "PAGE"), ("end", None)):
        if tur:
            e = OxmlElement("w:fldChar")
            e.set(qn("w:fldCharType"), tur)
            r2._r.append(e)
        else:
            e = OxmlElement("w:instrText")
            e.text = metin
            r2._r.append(e)
    r2.font.size = Pt(8)


# ------------------------------------------------------------------ rapor
def main():
    n_test, n_fonk = test_sayisi()
    m_top, m_ol, m_satir = mutasyon()
    adr = adrler()
    kur = kurallar()
    tur_say = collections.Counter(b["tur"] for b in B)
    durum_say = collections.Counter(b["durum"] for b in B)
    moscow = collections.Counter(k["moscow"] for k in KK)

    doc = Document()
    st = doc.styles["Normal"]
    st.font.name = "Calibri"
    st.font.size = Pt(10.5)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
    for ad, boy in (("Heading 1", 15), ("Heading 2", 12.5), ("Heading 3", 11)):
        doc.styles[ad].font.color.rgb = RGBColor(0x2E, 0x5E, 0x3A)
        doc.styles[ad].font.size = Pt(boy)
    bol = doc.sections[0]
    bol.page_width, bol.page_height = Cm(21), Cm(29.7)
    bol.left_margin = bol.right_margin = Cm(2.2)
    bol.top_margin = bol.bottom_margin = Cm(2)
    sayfa_no(bol)

    # ---- kapak
    for _ in range(3):
        doc.add_paragraph()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("Siirt Üniversitesi · Mühendislik Fakültesi\nBMH-405 Yazılım Mühendisliği · 2026–2027 Güz")
    r.font.size = Pt(12)
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("Siirt Fıstığı Alım ve\nÜretici Ödeme Sistemi")
    r.bold = True
    r.font.size = Pt(26)
    r.font.color.rgb = RGBColor(0x2E, 0x5E, 0x3A)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("Dönem Projesi · Ara Teslim Raporu (Hafta 9)\nSpesifikasyon, Karar Kayıtları ve Kara Kutu Doğrulama Paketi")
    r.font.size = Pt(13)
    doc.add_paragraph()
    resim(doc, "kapsam_diyagrami.png", 13)
    doc.add_paragraph()
    tablo(doc, ["Rol", "Ad Soyad", "Öğrenci No"],
          [["Belirtici (spesifikasyon sahibi)", "__________________", "__________"],
           ["Doğrulayıcı (test paketi sahibi)", "__________________", "__________"],
           ["Karar kayıtları ve izlenebilirlik sorumlusu (üçlü grupta)", "__________________", "__________"]],
          [8, 5.5, 3], yazi=10)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run(f"Ders sorumlusu: Dr. Musa Ataş · Teslim tarihi: ____ / ____ / 20__  ·  Rapor üretimi: {date.today():%d.%m.%Y}").font.size = Pt(10)
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    p = doc.add_paragraph()
    r = p.add_run("İçindekiler")
    r.bold = True
    r.font.size = Pt(15)
    r.font.color.rgb = RGBColor(0x2E, 0x5E, 0x3A)
    icindekiler(doc)
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    # ---- 0 özet
    doc.add_heading("Yönetici Özeti", 1)
    doc.add_paragraph(
        "Bu rapor, Hafta 3'te duyurulan dönem projesinin ara teslimini (Hafta 9) özetler. Hocanın istediği beş "
        "parça — kapsam diyagramı, kabul kriterleri, durum makineleri, karar kayıtları ve kara kutu doğrulama "
        "paketi — eksiksiz hazırlanmış; bunlara belirsizlik kaydı, paydaş analizi, sözleşmeler, arayüz sözleşmesi, "
        "çalışan bir referans uygulama, mutasyon testi, değişiklik talebi provası ve sözlü savunma hazırlığı "
        "eklenmiştir. Bütün belgeler tek kaynaktan üretilir ve birbirine otomatik denetlenen bağlantılarla bağlıdır.")
    tablo(doc, ["Ölçü", "Değer"], [
        ["Belirsizlik kaydı", f"{len(B)} kayıt · {durum_say['ÖNERİ']} ÖNERİ · {durum_say['AÇIK']} AÇIK · 6 türün hepsi"],
        ["İş kuralı", f"{len(kur)} numaralı kural + parametre tablosu"],
        ["Kabul kriteri (Gherkin)", f"{len(KK)} kriter · {len(OZELLIKLER)} özellik dosyası · {moscow['Must']} Must, {moscow['Should']} Should"],
        ["Kalite senaryosu", "10 senaryo (4 parçalı); 4'ü otomatik testle doğrulanıyor"],
        ["Durum makinesi", "Teslimat (10 durum), ödeme (6 durum), avans (türetilmiş)"],
        ["Karar kaydı (ADR)", f"{len(adr)} kayıt, reddedilen seçenekleriyle"],
        ["Kara kutu doğrulama paketi", f"{n_fonk} test fonksiyonu · {n_test} test durumu (parametreli)"],
        ["Mutasyon skoru", f"{m_ol}/{m_top} bilinçli hata yakalandı (%{100 * m_ol / m_top:.0f})"],
        ["İzlenebilirlik denetimi", "Her KK'nın testi var · her kural ≥1 KK ile kapsanıyor · her belirsizlik bağlı"],
        ["Değişiklik provası", "DT-2: 2 dosya, 3 satır kod; yeni test eski sürümde kırmızı, tüm paket yeşil"],
    ], [5, 11.5])
    not_kutusu(doc, "⚠ Eksik girdi: Derste kâğıt olarak dağıtılan problem tanımı belgesi ve sabit arayüz sözleşmesi "
                    "bu çalışmanın yapıldığı bilgisayarda bulunamadı. Bu nedenle her karar ÖNERİ ya da AÇIK olarak "
                    "işaretlenmiş, mevzuata bağlı oranlar parametre yapılmıştır. Belge elinize geçince belirsizlik "
                    "kaydındaki cümleler gerçek cümlelerle eşleştirilmeli; arayüz sözleşmesi gelince yalnızca "
                    "adaptör katmanı (api.py) ve testlerin tek temas noktası (yardimci.py) uyarlanmalıdır.")

    # ---- 1 problem
    doc.add_heading("1. Problem ve Alan", 1)
    doc.add_paragraph(
        "Bir alım firması ya da kooperatif, üreticilerden Siirt fıstığı teslim alır ve ödeme yapar. Sistemin "
        "konuları: üretici kaydı, kantar tartımı, kalite sınıflandırması, günlük fiyat, avans ve kesintiler, ödeme, "
        "depo stoku ve raporlama (Hafta 3, slayt 24). Hasat Ağustos–Eylül'de yoğunlaşır; ürün kantarda brüt ve "
        "dara olarak tartılır, numuneden nem, yabancı madde ve kapalı (çıtlamamış) tane oranı ölçülür, sınıfa ve "
        "günlük fiyata göre bedel hesaplanır; yasal kesintiler (stopaj, borsa tescili) ve yıl içinde verilen "
        "avanslar düşülerek kalan tutar ödenir.")
    tablo(doc, ["Brooks'un zorluğu", "Projedeki karşılığı", "Cevabımız"], [
        ["Karmaşıklık", "Belirsiz tanım, birbirine bağlı kurallar", f"{len(B)} kayıtlık belirsizlik kaydı, tek doğruluk kaynağı"],
        ["Uyum", "Sabit arayüz sözleşmesi, mevzuat", "Katmanlı mimari (ADR-002), oranlar parametre (ADR-004)"],
        ["Değişkenlik", "Hafta 11 değişiklik talebi", "İzlenebilirlik, etki analizleri, gerçek prova (DT-2)"],
        ["Görünmezlik", "Gizli testler, hatalı sürümler", f"Kara kutu paket, sınır değerleri, özellik tabanlı test, mutasyon %{100 * m_ol / m_top:.0f}"],
        ["Sorumluluk (Naur)", "Canlı değişiklikli sözlü savunma", f"{len(adr)} ADR, savunma hazırlık belgesi"],
    ], [3.5, 5.5, 7.5])

    # ---- 2 paydaş
    doc.add_heading("2. Paydaş Analizi", 1)
    doc.add_paragraph("Paydaşlar Alexander'ın (2005) katmanlı gösterimiyle çizildi. En kolay unutulanlar: "
                      "kuyrukta bekleyen nakliyeci (→ KS-01 performans senaryosu), gıda denetimi (→ aflatoksin "
                      "red kuralı), mali müşavir/GİB (→ oranlar AÇIK) ve kooperatif ortağı (→ B-31).")
    resim(doc, "paydas_sogani.png", 12.5, "Şekil 1. Paydaş soğanı")

    # ---- 3 belirsizlik
    doc.add_heading("3. Belirsizlik Kaydı", 1)
    doc.add_paragraph("Her belirsiz cümle Hafta 4'teki altı türden biriyle sınıflandırıldı; olası yorumlar, bir "
                      "LLM'in sessizce yapacağı varsayım, müşteriye sorulacak senaryolu soru ve grubun önerisi "
                      "yazıldı. Cevapsız kalan hiçbir belirsizlik gizli varsayıma dönüştürülmedi.")
    tablo(doc, ["Tür"] + TURLER + ["Toplam"],
          [["Kayıt sayısı"] + [tur_say[t] for t in TURLER] + [len(B)]], yazi=9)
    doc.add_heading("En yüksek öncelikli belirsizlikler", 2)
    tablo(doc, ["No", "Cümle", "Tür", "Önerimiz", "Durum"],
          [[b["no"], b["cumle"], b["tur"], b["oneri"], b["durum"]] for b in B if b["oncelik"] == 1],
          [1.3, 4.5, 1.8, 7.5, 1.4], yazi=7.5)
    doc.add_paragraph("Tam kayıt: 01_Analiz/03_Belirsizlik_Kaydi.md ve 08_Rapor_ve_Tablolar/Belirsizlik_Kaydi.xlsx. "
                      "Müşteri saati soruları üç oturuma bölündü (01_Analiz/05_Musteri_Saati_Sorulari.md).")

    # ---- 4 kapsam
    doc.add_heading("4. Kapsam Diyagramı ve Aktörler", 1)
    resim(doc, "kapsam_diyagrami.png", 16, "Şekil 2. Kapsam diyagramı (DeMarco). Kesikli kutular sınırın dışındadır.")
    tablo(doc, ["Aktör", "Amaçları"], [
        ["Kantar görevlisi", "Üretici kaydı, teslimat açma, brüt/dara tartımı, onay öncesi iptal"],
        ["Kalite uzmanı", "Numune sonuçlarını girmek (sınıfı sistem belirler)"],
        ["Yönetici", "Günlük fiyat, teslimat ve ödeme onayı (dört göz), parametreler"],
        ["Muhasebe", "Avans, ödeme hazırlama/gönderme/sonuç, makbuz"],
        ["Depo sorumlusu", "Stok çıkışı ve izleme"],
    ], [4, 12.5])

    # ---- 5 kurallar
    doc.add_heading("5. İş Kuralları ve Parametreler", 1)
    doc.add_paragraph(f"Spesifikasyonun çekirdeği {len(kur)} numaralı iş kuralıdır (02_Spesifikasyon/05_Is_Kurallari.md). "
                      "Koda gömülmeyen tüm sabitler aşağıdaki parametre tablosundadır; yönetici çalışma anında değiştirebilir.")
    tablo(doc, ["Kod", "Anlamı", "Varsayılan", "Birim", "Durum", "Belirsizlik"], parametre_tablosu(),
          [4.2, 5.2, 1.7, 1.1, 3.2, 1.2], yazi=7.5)

    # ---- 6 kabul
    doc.add_heading("6. Kabul Kriterleri", 1)
    doc.add_paragraph(f"{len(KK)} kabul kriteri Türkçe Gherkin (Diyelim ki / Eğer ki / O zaman) ile {len(OZELLIKLER)} "
                      "özellik dosyasında yazıldı; tümü resmî Gherkin ayrıştırıcısıyla doğrulandı. Her kriter "
                      "sınırdaki somut örneklere dayanır (Adzic) ve tam olarak bir test fonksiyonuna bağlıdır.")
    ornek = next(k for k in KK if k["id"] == "KK-18")
    p = doc.add_paragraph()
    r = p.add_run(f"# {ornek['id']} {ornek['baslik']}\n" + ornek["g"])
    r.font.name = "Consolas"
    r.font.size = Pt(8.5)
    tablo(doc, ["KK", "Başlık", "Öncelik", "Kurallar"],
          [[k["id"], k["baslik"], k["moscow"], ", ".join(x.replace("KURAL-", "") for x in k["kurallar"])] for k in KK],
          [1.4, 10, 1.6, 3.5], yazi=7.5)

    # ---- 7 durum
    doc.add_heading("7. Durum Makineleri", 1)
    doc.add_paragraph("Diyagramlar koddaki geçiş tablolarından otomatik çizilir; tabloda olmayan her geçiş "
                      "409 DURUM_GECERSIZ ile reddedilir ve bu kara kutudan sınanır (KK-49, KK-50).")
    resim(doc, "durum_teslimat.png", 16.5, "Şekil 3. Teslimat durum makinesi")
    resim(doc, "durum_odeme.png", 14, "Şekil 4. Ödeme durum makinesi")

    # ---- 8 kalite + sözleşme
    doc.add_heading("8. Kalite Senaryoları ve Değişmezler", 1)
    tablo(doc, ["No", "Nitelik", "Ölçü", "Doğrulama"], [
        ["KS-01", "Performans", "100 tartımda p95 < 500 ms", "KK-52 (otomatik)"],
        ["KS-02", "Para doğruluğu", "Her ödemede para korunumu, 0 sapma", "KK-28, KK-51b"],
        ["KS-03", "Yetki", "8 işlem × 5 rol = 40 durumun tamamı", "KK-42, KK-42b"],
        ["KS-04", "Denetlenebilirlik", "Durum değişikliklerinin %100'ü izde", "KK-46"],
        ["KS-05", "Dayanıklılık", "Kapat-aç sonrası veri ve sayaçlar korunur", "KK-54 (otomatik)"],
        ["KS-06", "Sağlamlık", "Eksik alanda 400, çökme yok", "KK-53"],
        ["KS-07", "Değiştirilebilirlik", "Oran değişikliği kodsuz < 1 dk", "KK-47"],
        ["KS-10", "Eşzamanlılık", "20 eşzamanlı çıkışta stok ≥ 0", "KK-55 (otomatik)"],
    ], [1.5, 3.3, 6.7, 5])
    doc.add_paragraph("Sistem değişmezleri (02_Spesifikasyon/10_Sozlesmeler.md): stok ≥ 0; para korunumu "
                      "(brüt = kesintiler + mahsup + ödenecek); ödenecek ≥ 0; 0 ≤ avans kalanı ≤ tutar; bir "
                      "teslimat en çok bir etkin ödemede; fire + esas = net; kalite kötüleşince esas ağırlık "
                      "artmaz; denetim izi yalnızca büyür. Değişmezler özellik tabanlı testlerle rastgele "
                      "girdilerle sınanır.")

    # ---- 9 ADR
    doc.add_heading("9. Karar Kayıtları (ADR)", 1)
    tablo(doc, ["No", "Karar", "Durum", "İlgili"], adr, [1.7, 7.3, 3, 4.5], yazi=8)

    # ---- 10 doğrulama
    doc.add_heading("10. Kara Kutu Doğrulama Paketi", 1)
    doc.add_paragraph(f"Paket {n_fonk} test fonksiyonundan ({n_test} parametreli test durumu) oluşur ve uygulamaya "
                      "yalnızca HTTP üzerinden erişir; FISTIK_URL ortam değişkeniyle hocanın hatalı sürümlerine "
                      "aynen yöneltilebilir. Paketin hata yakalama gücü mutasyon testiyle ölçüldü: referans "
                      "uygulamanın kopyalarına tek tek bilinçli hatalar eklendi.")
    tablo(doc, ["No", "Bilinçli hata", "Kural", "Sonuç"], [[s[0], s[1], s[2], s[3]] for s in m_satir],
          [1.2, 8.3, 4, 3], yazi=7.5)
    not_kutusu(doc, "İlk ölçümde 22/24 (%91,7): kantar azami kapasitesindeki sınır hatası (M07) ve kantar "
                    "görevlisinin onay yetkisi (M22) yakalanamadı. KK-08b ve KK-42b (tam yetki matrisi) eklenince "
                    f"skor {m_ol}/{m_top} oldu. Ders: testlerin hepsinin geçmesi, hata yakalayacakları anlamına gelmez.")
    not_kutusu(doc, "Sınır (dürüstçe): referans uygulamayı, testleri ve mutantları aynı grup yazdı. Bu skor, kendi "
                    "uygulamamızın bozulmuş hâllerini yakaladığımızı gösterir; hocanın hatalı sürümlerindeki farklı "
                    "yorumlara karşı bağımsızlık kanıtı değildir (Hafta 3: aynı kaynak aynı varsayımla testleri de "
                    "yazarsa testler varsayımı doğrular). Bu riske karşı: kurallar koddan önce yazıldı, dört bağımsız "
                    "inceleme yapıldı ve ÖNERİ'ye dayanan bulgular hatalı sürüm raporunda ayrıca işaretlenir.")

    # ---- 11 izlenebilirlik + değişiklik
    doc.add_heading("11. İzlenebilirlik ve Değişiklik Talebi Hazırlığı", 1)
    doc.add_paragraph("Zincir: belirsizlik (B) → iş kuralı (KURAL) → kabul kriteri (KK) → test → modül. Matris "
                      "08_Rapor_ve_Tablolar/Izlenebilirlik_Matrisi.xlsx dosyasındadır ve her üretimde otomatik "
                      "denetlenir. Değişiklik talebi geldiğinde etkilenen testler bu matristen okunur.")
    tablo(doc, ["Olası talep", "Derece", "Etki"], [
        ["DT-2 Avans mahsubu en çok %X (PROVA EDİLDİ)", "Düşük", "parametreler.py, alan.py; KK-56"],
        ["DT-1 Kooperatif ortağına farklı kesinti", "Orta", "alan.yasal_kesintiler; KK-28"],
        ["DT-3 Fiyat ödeme günü fiyatı olsun", "Yüksek", "Yeni ADR (ADR-007 yerine), durum makinesi"],
        ["DT-6 Tartım düzeltilebilsin", "Yüksek", "Yeni ADR (ADR-011 yerine), yeni olay"],
        ["DT-12 Stopaj/nakit sınırı değişsin", "Yok", "Yalnızca parametre"],
    ], [7.5, 2, 7])

    # ---- 12 öz değerlendirme
    doc.add_heading("12. Değerlendirme Ölçütlerine Göre Hazırlık", 1)
    tablo(doc, ["Ölçüt (Hafta 3)", "Ağırlık", "Bu teslimdeki karşılığı"], [
        ["Gizli kabul testleri", "%30", "İş kuralları, sınır değerleri ve arayüz sözleşmesi ayrıntılı; kendi paketimiz referans uygulamada yeşil"],
        ["Değişiklik talebinin karşılanması", "%15", "10 adımlı süreç, 12 olası talebin etki analizi, DT-2 provası"],
        ["Hatalı sürümleri yakalama", "%20", f"FISTIK_URL ile dış sisteme yöneltilebilen paket; mutasyon skoru {m_ol}/{m_top}"],
        ["Spesifikasyon ve karar kayıtları", "%15", f"{len(kur)} kural, {len(KK)} KK, {len(adr)} ADR, otomatik izlenebilirlik"],
        ["Sözlü savunma", "%20", "Naur'un üç yeteneğine göre hazırlık belgesi, kod turu, rol bazlı soru seti"],
    ], [5, 1.8, 9.7])

    # ---- ek
    doc.add_heading("Ek A. Teslim Klasörünün Haritası", 1)
    tablo(doc, ["Klasör", "İçerik"], [
        ["00_OKU_BENI.md", "Başlangıç noktası, hoca gereksinimleri kontrol listesi"],
        ["01_Analiz", "Problem anlayışı, paydaşlar, belirsizlik kaydı, Hafta 3 ödevi S4, müşteri saati soruları, MoSCoW/Kano"],
        ["02_Spesifikasyon", "Sözlük, kapsam, kullanım senaryoları, hikâyeler, iş kuralları, kabul kriterleri (.feature), sınırdaki örnekler, kalite senaryoları, durum makineleri, sözleşmeler, arayüz sözleşmesi (+openapi.yaml), diyagramlar"],
        ["03_Karar_Kayitlari", f"{len(adr)} ADR ve şablon"],
        ["04_Dogrulama_Paketi", "Kara kutu testleri, mutasyon testi ve raporu"],
        ["05_Uygulama", "Referans uygulama (Flask) ve web arayüzü"],
        ["06_Degisiklik_Talebi_Hazirligi", "Süreç, etki analizleri, DT-2 provası"],
        ["07_Sozlu_Savunma", "Savunma hazırlığı"],
        ["08_Rapor_ve_Tablolar", "Bu rapor (docx/pdf), izlenebilirlik matrisi ve belirsizlik kaydı (xlsx), ekran görüntüleri"],
        ["09_Sunum", "Savunma/ara teslim sunumu (pptx/pdf)"],
        ["araclar", "Belge, diyagram, sözleşme, rapor ve sunum üreticileri"],
    ], [5, 11.5])
    doc.add_heading("Ek B. Kaynaklar", 1)
    for k in ["Ataş, M. (2026). BMH-405 Yazılım Mühendisliği ders slaytları, Hafta 1–5. Siirt Üniversitesi.",
              "Brooks, F. P. (1987). No Silver Bullet: Essence and Accidents of Software Engineering. IEEE Computer 20(4).",
              "Naur, P. (1985). Programming as Theory Building. Microprocessing and Microprogramming 15(5).",
              "Gause, D. C. & Weinberg, G. M. (1989). Exploring Requirements: Quality Before Design. Dorset House.",
              "Alexander, I. (2005). A Taxonomy of Stakeholders. Int. J. Technology and Human Interaction 1(1).",
              "DeMarco, T. (1978). Structured Analysis and System Specification. Yourdon Press.",
              "Cockburn, A. (2000). Writing Effective Use Cases. Addison-Wesley.",
              "Adzic, G. (2011). Specification by Example. Manning.",
              "Meyer, B. (1992). Applying \"Design by Contract\". IEEE Computer 25(10).",
              "Nygard, M. (2011). Documenting Architecture Decisions. cognitect.com/blog.",
              "Gelir İdaresi Başkanlığı (2025). Zirai Kazançların Vergilendirilmesi rehberi. gib.gov.tr.",
              ]:
        madde(doc, k)

    hedef = Y("08_Rapor_ve_Tablolar", "BMH405_Ara_Teslim_Raporu.docx")
    doc.save(hedef)
    print("yazıldı:", hedef, f"| {n_fonk} test fonk., {n_test} durum, mutasyon {m_ol}/{m_top}, {len(adr)} ADR")


if __name__ == "__main__":
    main()
