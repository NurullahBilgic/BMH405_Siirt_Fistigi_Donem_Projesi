"""09_Sunum/BMH405_Ara_Teslim_Sunumu.pptx üretir (16:9, konuşmacı notlu).
Sayılar rapor_uret.py'deki okuyuculardan gelir. Çalıştırma: python araclar/sunum_uret.py"""
import collections
import os
import sys

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Cm, Pt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from belirsizlik_verisi import B, TURLER  # noqa: E402
from kabul_kriteri_verisi import KK  # noqa: E402
from rapor_uret import DIY, Y, adrler, kurallar, mutasyon, test_sayisi  # noqa: E402

YESIL = RGBColor(0x2E, 0x5E, 0x3A)
ACIK = RGBColor(0xEE, 0xF4, 0xEF)
GRI = RGBColor(0x44, 0x44, 0x44)
FISTIK = RGBColor(0x9C, 0xB8, 0x3A)

prs = Presentation()
prs.slide_width, prs.slide_height = Cm(33.867), Cm(19.05)
BOS = prs.slide_layouts[6]


def kutu(s, x, y, w, h, metin, boy=16, renk=GRI, kalin=False, hiza=PP_ALIGN.LEFT, dolgu=None):
    sh = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Cm(x), Cm(y), Cm(w), Cm(h)) if dolgu else \
        s.shapes.add_textbox(Cm(x), Cm(y), Cm(w), Cm(h))
    if dolgu:
        sh.fill.solid()
        sh.fill.fore_color.rgb = dolgu
        sh.line.fill.background()
    tf = sh.text_frame
    tf.word_wrap = True
    if dolgu:
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE if hiza == PP_ALIGN.CENTER else MSO_ANCHOR.TOP
        tf.margin_left = tf.margin_right = tf.margin_top = Cm(0.5)
    for i, satir in enumerate(metin.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = hiza
        r = p.add_run()
        r.text = satir
        r.font.size = Pt(boy)
        r.font.bold = kalin
        r.font.color.rgb = renk
        r.font.name = "Calibri"
    return sh


def slayt(baslik, not_metni="", alt=None):
    s = prs.slides.add_slide(BOS)
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Cm(2.6))
    bar.fill.solid()
    bar.fill.fore_color.rgb = YESIL
    bar.line.fill.background()
    kutu(s, 1.2, 0.45, 30, 1.8, baslik, 28, RGBColor(0xFF, 0xFF, 0xFF), True)
    kutu(s, 1.2, 18.0, 31, 0.8, alt or "BMH-405 · Siirt Fıstığı Alım ve Üretici Ödeme Sistemi · Ara teslim", 10,
         RGBColor(0x88, 0x88, 0x88))
    n = len(prs.slides)
    kutu(s, 31, 18.0, 2, 0.8, str(n), 10, RGBColor(0x88, 0x88, 0x88), hiza=PP_ALIGN.RIGHT)
    if not_metni:
        s.notes_slide.notes_text_frame.text = not_metni
    return s


def maddeler(s, x, y, w, h, liste, boy=18):
    tb = s.shapes.add_textbox(Cm(x), Cm(y), Cm(w), Cm(h))
    tf = tb.text_frame
    tf.word_wrap = True
    for i, m in enumerate(liste):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(8)
        if isinstance(m, tuple):
            r = p.add_run()
            r.text = m[0]
            r.font.bold = True
            r.font.size = Pt(boy)
            r.font.color.rgb = YESIL
            m = m[1]
        r = p.add_run()
        r.text = ("• " if not p.runs else "") + m
        r.font.size = Pt(boy)
        r.font.color.rgb = GRI
    return tb


def resim(s, ad, x, y, w=None, h=None):
    return s.shapes.add_picture(os.path.join(DIY, ad), Cm(x), Cm(y), Cm(w) if w else None, Cm(h) if h else None)


def tablo(s, x, y, w, basliklar, satirlar, boy=12, genislik=None):
    t = s.shapes.add_table(len(satirlar) + 1, len(basliklar), Cm(x), Cm(y), Cm(w),
                           Cm(0.9 * (len(satirlar) + 1))).table
    for i, b in enumerate(basliklar):
        c = t.cell(0, i)
        c.text = b
        c.fill.solid()
        c.fill.fore_color.rgb = YESIL
        for p in c.text_frame.paragraphs:
            for r in p.runs:
                r.font.size, r.font.bold, r.font.color.rgb = Pt(boy), True, RGBColor(0xFF, 0xFF, 0xFF)
    for j, satir in enumerate(satirlar, 1):
        for i, v in enumerate(satir):
            c = t.cell(j, i)
            c.text = str(v)
            c.fill.solid()
            c.fill.fore_color.rgb = ACIK if j % 2 else RGBColor(0xFF, 0xFF, 0xFF)
            for p in c.text_frame.paragraphs:
                for r in p.runs:
                    r.font.size, r.font.color.rgb = Pt(boy), GRI
    if genislik:
        for i, g in enumerate(genislik):
            t.columns[i].width = Cm(g)
    return t


def main():
    n_test, n_fonk = test_sayisi()
    m_top, m_ol, _ = mutasyon()
    adr = adrler()
    kur = kurallar()
    tur = collections.Counter(b["tur"] for b in B)
    durum = collections.Counter(b["durum"] for b in B)

    # 1 kapak
    s = prs.slides.add_slide(BOS)
    bg = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid()
    bg.fill.fore_color.rgb = YESIL
    bg.line.fill.background()
    kutu(s, 2, 3.2, 30, 1.2, "BMH-405 Yazılım Mühendisliği · Dönem Projesi · Ara Teslim (Hafta 9)", 18,
         RGBColor(0xDD, 0xEE, 0xDD))
    kutu(s, 2, 4.8, 30, 4.5, "Siirt Fıstığı Alım ve\nÜretici Ödeme Sistemi", 48, RGBColor(0xFF, 0xFF, 0xFF), True)
    kutu(s, 2, 10.2, 30, 1.2, "Spesifikasyon · Karar kayıtları · Kara kutu doğrulama paketi", 20, FISTIK)
    kutu(s, 2, 13.2, 30, 3, "Belirtici: ____________   Doğrulayıcı: ____________   İzlenebilirlik: ____________\n"
         "Ders sorumlusu: Dr. Musa Ataş · Siirt Üniversitesi · 2026–2027 Güz", 16, RGBColor(0xDD, 0xEE, 0xDD))
    s.notes_slide.notes_text_frame.text = ("Kendimizi ve rollerimizi tanıtıyoruz. 10 dakikada: problem, belirsizlikler, "
                                           "kapsam, kurallar ve kabul kriterleri, durum makineleri, kararlar, doğrulama paketi.")

    # 2 problem
    s = slayt("Problem: kooperatif üreticiden fıstık alıyor, ödüyor",
              "Slayt 24'teki sekiz konu. Problem tanımı bilerek belirsiz; işimiz belirsizliği görünür kılmak. "
              "Eksik girdi uyarısını dürüstçe söylüyoruz.")
    maddeler(s, 1.5, 3.3, 17, 13, [
        ("Konular: ", "üretici kaydı · kantar · kalite sınıfı · günlük fiyat · avans ve kesintiler · ödeme · depo · rapor"),
        ("Slayttaki örnek belirsizlik 1: ", "aynı üretici aynı gün iki kez gelirse? → ayrı teslimat, ayrı fiş (ADR-008)"),
        ("Slayttaki örnek belirsizlik 2: ", "tartımdan sonra fiyat değişirse? → brüt tartım anındaki fiyat (ADR-007)"),
        ("İlkemiz: ", "cevapsız belirsizlik AÇIK kalır, asla gizli varsayıma dönüşmez"),
    ], 18)
    kutu(s, 19.5, 3.6, 13, 7.5, "Teslim edilen\n\n"
         f"{len(B)} belirsizlik  ·  {len(kur)} iş kuralı\n{len(KK)} kabul kriteri  ·  {len(adr)} ADR\n"
         f"{n_fonk} test fonksiyonu ({n_test} durum)\nmutasyon skoru {m_ol}/{m_top}\nçalışan referans uygulama",
         20, RGBColor(0xFF, 0xFF, 0xFF), True, PP_ALIGN.CENTER, YESIL)
    kutu(s, 19.5, 11.6, 13, 5, "⚠ Kâğıt problem tanımı ve hocanın arayüz sözleşmesi elimizde değildi: "
         "kararların hepsi ÖNERİ/AÇIK; arayüz yalnızca adaptör katmanında.", 14, GRI, dolgu=RGBColor(0xFF, 0xF4, 0xD6))

    # 3 paydaş
    s = slayt("Paydaşlar: en kolay unutulanlar",
              "Soğan: işletenler, doğrudan etkilenenler, geniş çevre. Unutulan dört paydaş ve her birinin hangi "
              "kurala dönüştüğü.")
    resim(s, "paydas_sogani.png", 1, 2.9, h=14.8)
    maddeler(s, 19.5, 3.5, 13.5, 13, [
        ("Nakliyeci/şoför → ", "KS-01: kantar p95 < 500 ms"),
        ("Gıda denetimi → ", "aflatoksin şüphesi = RED"),
        ("Mali müşavir / GİB → ", "stopaj, borsa oranları parametre ve AÇIK"),
        ("Kooperatif ortağı → ", "B-31 AÇIK: ortak farklı kurala tabi mi?"),
        ("Çatışma: ", "fiyat yükselince üretici, düşünce alıcı \"sonraki anı\" ister → tarafsız an: brüt tartım"),
    ], 17)

    # 4 belirsizlik
    s = slayt(f"Belirsizlik kaydı: {len(B)} kayıt, 6 türün hepsi",
              "Her kayıtta: cümle, tür, olası yorumlar, LLM'in sessiz varsayımı, senaryolu soru, önerimiz. "
              "Örnek: B-04. Müşteri saati sorularını 3 oturuma böldük.")
    tablo(s, 1.2, 3.3, 14, ["Tür", "Sayı"], [[t, tur[t]] for t in TURLER] + [["ÖNERİ / AÇIK", f"{durum['ÖNERİ']} / {durum['AÇIK']}"]],
          14, [9, 5])
    b4 = next(b for b in B if b["no"] == "B-04")
    kutu(s, 16.5, 3.3, 16.3, 13.8,
         f"B-04  ·  {b4['tur']}\n\n{b4['cumle']}\n\nOlası yorumlar:\n" + "\n".join("  – " + y for y in b4["yorumlar"])
         + f"\n\nLLM'in sessiz varsayımı:\n  {b4['llm'][:150]}…\n\nÖnerimiz: brüt tartım anında geçerli fiyat",
         15, GRI, dolgu=ACIK)

    # 5 kapsam
    s = slayt("Kapsam diyagramı: neyi yapıyoruz, neyle yalnızca konuşuyoruz",
              "Ortada sistem; solda aktörler, sağda kesikli dış sistemler. Banka, GİB, borsa, kantar cihazı ve SMS "
              "sınırın dışında. Her kesikli kutu bir müşteri saati sorusu.")
    resim(s, "kapsam_diyagrami.png", 3.5, 2.8, h=15)

    # 6 kurallar + gherkin
    s = slayt("İş kuralları → kabul kriterleri (Gherkin)",
              "Tek doğruluk kaynağı 05_Is_Kurallari.md. Her KK sınırdaki somut örneklerle yazıldı ve bir teste bağlı.")
    k18 = next(k for k in KK if k["id"] == "KK-18")
    kutu(s, 1.2, 3.2, 17.5, 13.8, f"# {k18['id']} {k18['baslik']}\n\n" + k18["g"], 15, GRI, dolgu=ACIK)
    maddeler(s, 19.5, 3.3, 13.5, 14, [
        ("Sınır: ", "kapalı oran %10,0 → sınıf 1, %10,1 → sınıf 2"),
        ("Sınır: ", "nem %12,0 kabul, %12,1 RED"),
        ("Sınır: ", "00:00:00 İstanbul = ertesi gün (21:00Z)"),
        ("Para: ", "kesintiler ayrı ayrı yuvarlanır; brüt = kesinti + mahsup + ödenecek"),
        ("Avans: ", "FIFO; ödenecek asla negatif değil"),
    ], 16)

    # 7 durum makinesi
    s = slayt("Durum makineleri: tabloda olmayan geçiş = 409",
              "Diyagram koddaki geçiş tablosundan otomatik çiziliyor; belge ile kod ayrışamaz. KK-49/50 geçersiz "
              "geçişleri kara kutudan deniyor.")
    resim(s, "durum_teslimat.png", 1.5, 2.8, h=15)
    s = slayt("Ödeme durum makinesi ve değişmezler",
              "Ödeme yaşam döngüsü ve hazırlayan ≠ onaylayan. Değişmezler özellik tabanlı testlerle rastgele "
              "girdilerle deneniyor.")
    resim(s, "durum_odeme.png", 1, 3.2, w=20)
    kutu(s, 1.2, 12.8, 19.8, 4.3, "Gönderilmiş ödeme iptal edilemez: para bankadadır; sonuç beklenmeden "
         "iptal çift ödemeye yol açar (KURAL-P5). Önce banka sonucu girilir; başarısızsa iptal edilir.", 15, GRI,
         dolgu=ACIK)
    maddeler(s, 22, 3.3, 11, 14, [
        ("Değişmezler", ""),
        "stok ≥ 0",
        "brüt = kesintiler + mahsup + ödenecek",
        "ödenecek ≥ 0",
        "0 ≤ avans kalanı ≤ tutar",
        "teslimat ≤ 1 etkin ödemede",
        "fire + esas = net",
        "denetim izi yalnızca büyür",
    ], 16)

    # 8 ADR
    s = slayt(f"Karar kayıtları: {len(adr)} ADR, reddedilen seçenekleriyle",
              "Naur: teori tamamen yazıya dökülemez; ADR'ler gerekçeli kısmı, testler çalıştırılabilir kısmı saklar.")
    tablo(s, 1.2, 3.2, 31.5, ["No", "Karar", "Durum"], [[a[0], a[1], a[2]] for a in adr], 11, [3, 21.5, 7])

    # 9 doğrulama
    s = slayt("Kara kutu doğrulama paketi ve mutasyon testi",
              "Paket yalnızca HTTP konuşur; FISTIK_URL ile hocanın hatalı sürümüne aynen yönelir. Mutasyon testi: "
              f"{m_top} bilinçli hata, {m_ol}'i yakalanıyor. İlk ölçüm 22/24'tü — iki yeni test yazdık; ikinci turda bir "
              "eşdeğer mutant ayıkladık.")
    maddeler(s, 1.2, 3.3, 15.5, 14, [
        (f"{n_fonk} test fonksiyonu, ", f"{n_test} test durumu"),
        ("Sınır değerleri ", "(eşiğin kendisi, altı, üstü)"),
        ("Özellik tabanlı testler: ", "para korunumu, stok ≥ 0, monotonluk (hypothesis)"),
        ("Kalite senaryoları: ", "performans, kalıcılık, eşzamanlılık otomatik"),
        ("Yetki matrisi: ", "8 işlem × 5 rol"),
    ], 17)
    kutu(s, 17.5, 3.4, 15.3, 4.8, f"Mutasyon skoru\n{m_ol} / {m_top}", 34, RGBColor(0xFF, 0xFF, 0xFF), True,
         PP_ALIGN.CENTER, YESIL)
    kutu(s, 17.5, 8.8, 15.3, 8, "1. ölçüm: 22/24 (%91,7)\n  M07 kantar azami sınırı kaçtı → KK-08b\n"
         "  M22 kantarcının onay yetkisi kaçtı → KK-42b\n2. ölçüm: 24/24 (%100)\n"
         f"Sonraki turlar: +{m_top - 24} mutant → {m_ol}/{m_top}\n  (eşdeğer mutantlar ayıklandı)\n\n"
         "Ders: testlerin geçmesi, hata yakaladıkları anlamına gelmez.\n"
         "Sınır: mutantları da biz yazdık; bu skor bağımsızlık kanıtı değil.", 13, GRI, dolgu=ACIK)

    # 10 izlenebilirlik + değişiklik
    s = slayt("İzlenebilirlik ve değişiklik talebi provası",
              "Zincir otomatik denetleniyor. DT-2'yi gerçekten uyguladık: 2 dosya 3 satır; önce test kırmızı, sonra "
              "tüm paket yeşil. Provada kendi hatamızı da tam paket yakaladı.")
    kutu(s, 1.2, 3.4, 31.5, 1.8, "Belirsizlik (B)  →  İş kuralı (KURAL)  →  Kabul kriteri (KK)  →  Test  →  Modül",
         20, RGBColor(0xFF, 0xFF, 0xFF), True, PP_ALIGN.CENTER, YESIL)
    tablo(s, 1.2, 6.2, 31.5, ["DT-2 \"Avans mahsubu hak edişin en çok %X'i olsun\"", "Sonuç"], [
        ["Değişen üretim kodu", "2 dosya, 3 satır (parametreler.py, alan.py)"],
        ["Değişmeyen", "api.py, servis.py, durum makineleri, arayüz sözleşmesi"],
        ["Yeni test eski sürüme karşı", "3/3 kırmızı"],
        ["Tüm paket yeni sürüme karşı", "135 geçti (132 + 3 yeni), 0 başarısız"],
        ["Hazır etki analizi", "12 olası talep (🟢 parametre … 🔴 yeni ADR)"],
    ], 14, [14, 17.5])

    # 11 ölçütler
    s = slayt("Değerlendirme ölçütlerine göre hazırlık",
              "Notlandırma tablosu Hafta 3 slayt 28'den.")
    tablo(s, 1.2, 3.3, 31.5, ["Ölçüt", "Ağırlık", "Hazırlığımız"], [
        ["Gizli kabul testleri", "%30", "Ayrıntılı kurallar, sınır örnekleri, sözleşme; referans uygulamada paket yeşil"],
        ["Değişiklik talebi", "%15", "10 adımlı süreç, 12 etki analizi, DT-2 provası"],
        ["Hatalı sürümleri yakalama", "%20", f"Dışa yöneltilebilen kara kutu paket, mutasyon {m_ol}/{m_top}"],
        ["Spesifikasyon ve karar kayıtları", "%15", f"{len(kur)} kural, {len(KK)} KK, {len(adr)} ADR, otomatik izlenebilirlik"],
        ["Sözlü savunma", "%20", "Naur'un üç yeteneğine göre hazırlık, kod turu"],
    ], 14, [9, 3, 19.5])

    # 12 demo
    s = slayt("Canlı gösterim ve sorular",
              "Demo: python 05_Uygulama/calistir.py --test, sonra python araclar/ornek_veri_yukle.py. Tarayıcıda "
              "aynı gün iki teslimatın farklı fiyatını, reddedilen teslimatı, ödeme dökümünü göster. Ardından "
              "python -m pytest -q.")
    maddeler(s, 1.2, 3.3, 14, 13, [
        "python 05_Uygulama\\calistir.py --test",
        "python araclar\\ornek_veri_yukle.py",
        "Tarayıcı: http://127.0.0.1:5000",
        "cd 04_Dogrulama_Paketi; python -m pytest -q",
    ], 17)
    s.shapes.add_picture(Y("08_Rapor_ve_Tablolar", "ekran_goruntuleri", "arayuz_kantar.jpg"), Cm(15.8), Cm(3.2),
                         width=Cm(17))

    hedef = Y("09_Sunum", "BMH405_Ara_Teslim_Sunumu.pptx")
    os.makedirs(os.path.dirname(hedef), exist_ok=True)
    prs.save(hedef)
    print("yazıldı:", hedef, len(prs.slides), "slayt")


if __name__ == "__main__":
    main()
