"""09_Sunum/BMH405_Ara_Teslim_Sunumu.pptx üretir (16:9, konuşmacı notlu).
Sayılar rapor_uret.py'deki okuyuculardan gelir. Çalıştırma: python araclar/sunum_uret.py"""

import os
import sys

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Cm, Pt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from belirsizlik_verisi import B  # noqa: E402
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


def akis(s, y, adimlar, boy=17):
    """Soldan sağa kutular ve oklar."""
    n = len(adimlar)
    w = (31.0 - (n - 1) * 1.0) / n
    for i, a in enumerate(adimlar):
        x = 1.4 + i * (w + 1.0)
        kutu(s, x, y, w, 2.6, a, boy, RGBColor(0xFF, 0xFF, 0xFF), True, PP_ALIGN.CENTER, YESIL)
        if i < n - 1:
            kutu(s, x + w, y + 0.6, 1.0, 1.4, "→", 24, YESIL, True, PP_ALIGN.CENTER)


def main():
    n_test, n_fonk = test_sayisi()
    m_top, m_ol, _ = mutasyon()
    adr = adrler()

    # 1 kapak
    s = prs.slides.add_slide(BOS)
    bg = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid()
    bg.fill.fore_color.rgb = YESIL
    bg.line.fill.background()
    kutu(s, 2, 4.0, 30, 1.2, "BMH-405 Yazılım Mühendisliği · Dönem Projesi", 20, RGBColor(0xDD, 0xEE, 0xDD))
    kutu(s, 2, 5.6, 30, 4.5, "Siirt Fıstığı Alım ve\nÜretici Ödeme Sistemi", 48, RGBColor(0xFF, 0xFF, 0xFF), True)
    kutu(s, 2, 13.0, 30, 1.5, "Nurullah Bilgiç · 230304033", 22, RGBColor(0xDD, 0xEE, 0xDD))
    s.notes_slide.notes_text_frame.text = "Kendimi tanıtıyorum. Projem: Siirt fıstığı alım ve üretici ödeme sistemi."

    # 2 proje ne
    s = slayt("Proje ne?",
              "Bir fıstık alım yeri düşünün. Köylü fıstığını getiriyor; tartılıyor, kalitesine bakılıyor, "
              "fiyatlanıyor ve parası ödeniyor. Bu işin kurallarını açık ve net yazmak benim işim.")
    kutu(s, 1.4, 3.6, 31, 1.5, "Bir fıstık alım yerinde her gün şu olur:", 24, GRI, True)
    akis(s, 6.0, ["Üretici\nfıstığını getirir", "Kantarda\ntartılır", "Kalitesine\nbakılır",
                  "Günün fiyatıyla\nfiyatlanır", "Parası\nödenir"])
    kutu(s, 1.4, 10.5, 31, 4, "Amacım: Bu işin kurallarını açık ve net yazmak,\n"
         "sonra bu kuralların doğru çalıştığını testlerle göstermek.", 24, YESIL, True, PP_ALIGN.CENTER, ACIK)

    # 3 belirsizlikler
    s = slayt("1. Net olmayan noktaları buldum",
              "Müşteri bir şey anlatırken bazı noktalar iki türlü anlaşılabilir. Bunları tek tek listeledim "
              "ve her birine bir cevap önerdim. İki örnek ekranda.")
    kutu(s, 1.4, 3.4, 31, 1.4, "Müşterinin anlattıklarında iki türlü anlaşılabilecek yerler var. Örnek:", 22, GRI)
    kutu(s, 1.4, 5.3, 15, 2.2, "Aynı köylü aynı gün\niki kez gelirse?", 22, RGBColor(0xFF, 0xFF, 0xFF), True,
         PP_ALIGN.CENTER, YESIL)
    kutu(s, 17.4, 5.3, 15, 2.2, "Her geliş ayrı fiş olur.", 22, YESIL, True, PP_ALIGN.CENTER, ACIK)
    kutu(s, 1.4, 8.2, 15, 2.2, "Tartımdan sonra\nfiyat değişirse?", 22, RGBColor(0xFF, 0xFF, 0xFF), True,
         PP_ALIGN.CENTER, YESIL)
    kutu(s, 17.4, 8.2, 15, 2.2, "Tartıldığı andaki fiyat geçerli olur.", 22, YESIL, True, PP_ALIGN.CENTER, ACIK)
    kutu(s, 1.4, 11.8, 31, 2.5, f"Toplam {len(B)} soru listeledim ve her birine bir cevap önerdim.\n"
         "Bu listeye belirsizlik kaydı denir.", 22, GRI, hiza=PP_ALIGN.CENTER)

    # 4 kapsam
    s = slayt("2. Sistemin sınırı (kapsam diyagramı)",
              "Ortadaki kutu benim sistemim. Etrafındakiler sistemle konuşan kişiler ve dış sistemler. "
              "Örneğin banka sistemin dışında: biz sadece ödeme talimatı veririz.")
    resim(s, "kapsam_diyagrami.png", 1.2, 3.2, h=14.2)
    maddeler(s, 20.5, 3.6, 12.3, 13, [
        ("İçeride: ", "kayıt, tartım, kalite, fiyat, ödeme, depo, rapor"),
        ("Kullananlar: ", "kantar görevlisi, kalite uzmanı, muhasebe, depo sorumlusu, yönetici"),
        ("Dışarıda: ", "banka, kantar cihazı, e-Müstahsil, ticaret borsası"),
    ], 20)

    # 5 kabul kriterleri
    s = slayt("3. Kabul kriterleri: “şu olursa, sistem şunu yapar”",
              "Her kural için sistemin ne yapacağını cümleyle yazdım. Diyelim ki / Eğer ki / O zaman kalıbını "
              "kullandım. Ekrandaki örnek: tartımda dolu araç 60 ton, boş araç 20 ton ise fıstık 40 tondur.")
    kutu(s, 1.4, 3.4, 31, 1.4, "Her kuralı şu kalıpla yazdım:", 22, GRI)
    kutu(s, 3, 5.2, 28, 6.0,
         "Diyelim ki   aracın dolu tartımı 60 000 kg\n"
         "Eğer ki        boş araç 20 000 kg tartılırsa\n"
         "O zaman      fıstığın net ağırlığı 40 000 kg olur", 26, YESIL, True, dolgu=ACIK)
    kutu(s, 1.4, 12.3, 31, 2.5, f"Toplam {len(KK)} kabul kriteri yazdım.\n"
         "Teslim alırken sistemin neye göre doğru sayılacağı baştan belli.", 22, GRI, hiza=PP_ALIGN.CENTER)

    # 6 durum makinesi
    s = slayt("4. Bir teslimatın yolculuğu (durum makinesi)",
              "Bir teslimat sırayla şu aşamalardan geçer. Sıra atlanamaz: tartılmadan kalite girilemez, "
              "onaylanmadan ödeme yapılamaz.")
    akis(s, 3.8, ["Fiş açıldı", "Tartıldı", "Kalitesi\nölçüldü", "Fiyatlandı", "Onaylandı", "Ödendi"], 16)
    resim(s, "durum_teslimat.png", 5, 7.2, h=10.3)

    # 7 ödeme
    s = slayt("5. Üreticinin parası nasıl hesaplanır?",
              "Fıstığın tutarı ağırlık çarpı günün fiyatı. Bundan yasal kesintiler ve daha önce verilen avans "
              "düşülür. Kalan tutar üreticiye ödenir. Ödenecek tutar hiçbir zaman eksiye düşmez.")
    kutu(s, 2, 4.0, 30, 2.4, "Fıstık tutarı  =  ağırlık  ×  günün fiyatı", 30, YESIL, True, PP_ALIGN.CENTER, ACIK)
    kutu(s, 2, 7.4, 30, 2.4, "Ödenecek  =  fıstık tutarı  −  kesintiler  −  avans", 30, YESIL, True,
         PP_ALIGN.CENTER, ACIK)
    maddeler(s, 2, 11.0, 30, 6, [
        "Avans tutardan büyükse ödenecek 0 TL olur, kalan borç sonraki ödemeye kalır.",
        "Kuruş kaybolmaz: kesintiler + avans + ödenecek = fıstık tutarı.",
    ], 20)

    # 8 kararlar
    s = slayt("6. Neden böyle yaptım? (karar kayıtları)",
              "Her önemli kararı nedeniyle birlikte yazdım. Biri bana neden böyle yaptın diye sorarsa cevabı yazılı.")
    tablo(s, 1.4, 3.6, 31, ["Karar", "Neden"], [
        ["Tartıldığı andaki fiyat geçerli", "Köylü hangi fiyatla sattığını o an bilsin"],
        ["Her geliş ayrı fiş", "Her araç ayrı tartılır, karışıklık olmaz"],
        ["Fişi giren kişi onaylayamaz", "Hata ve suistimal olmasın (dört göz)"],
        ["Kayıt silinmez, iptal edilir", "Geriye dönük her şey izlenebilsin"],
        ["Oranlar ayar olarak tutulur", "Kanun değişince kod değişmesin"],
    ], 18, [15.5, 15.5])
    kutu(s, 1.4, 14.2, 31, 1.5, f"Toplam {len(adr)} karar kaydı yazdım.", 20, GRI, hiza=PP_ALIGN.CENTER)

    # 9 testler
    s = slayt("7. Testler: sistem doğru çalışıyor mu?",
              "Sistemi dışarıdan, bir kullanıcı gibi deneyen testler yazdım. Testlerin gerçekten hata yakaladığını "
              f"görmek için programa bilerek {m_top} hata koydum; testler {m_ol} tanesini yakaladı.")
    kutu(s, 2, 4.0, 14, 5, f"{n_fonk}\ntest yazdım", 34, RGBColor(0xFF, 0xFF, 0xFF), True, PP_ALIGN.CENTER, YESIL)
    kutu(s, 18, 4.0, 14, 5, f"{m_ol} / {m_top}\nbilerek konan hata yakalandı", 30, RGBColor(0xFF, 0xFF, 0xFF), True,
         PP_ALIGN.CENTER, YESIL)
    maddeler(s, 2, 10.6, 30, 6, [
        "Testler sistemi bir kullanıcı gibi dışarıdan dener; içine bakmaz.",
        "Bana hatalı bir sürüm verilirse aynı testlerle hatayı bulabilirim.",
    ], 20)

    # 10 site
    s = slayt("8. Çalışan site",
              "Kurallar kâğıtta kalmasın diye çalışan bir site de yaptım. Köylüyü kaydedip fıstığı tartıp "
              "kalitesini girip parasını hesaplayabiliyorum.")
    s.shapes.add_picture(Y("08_Rapor_ve_Tablolar", "ekran_goruntuleri", "arayuz_kantar.jpg"), Cm(1.4), Cm(3.2),
                         height=Cm(14.3))
    maddeler(s, 22.5, 3.6, 10.3, 13, [
        "Üretici kaydı",
        "Kantar tartımı",
        "Kalite ölçümü",
        "Onay",
        "Avans ve ödeme",
        "Depo ve günlük rapor",
    ], 20)

    # 11 özet
    s = slayt("Özet",
              "Kısaca: net olmayan yerleri buldum, kuralları yazdım, kararlarımı gerekçelendirdim, testlerle "
              "doğruladım. Teşekkür ederim, sorularınızı alabilirim.")
    maddeler(s, 2, 3.8, 30, 12, [
        f"Net olmayan {len(B)} noktayı listeledim.",
        "Sistemin sınırını çizdim.",
        f"{len(KK)} kabul kriteri yazdım.",
        "Teslimatın ve ödemenin aşamalarını çizdim.",
        f"{len(adr)} kararı nedeniyle yazdım.",
        f"{n_fonk} test yazdım, bilerek konan {m_top} hatanın {m_ol}'ini yakaladı.",
    ], 24)
    kutu(s, 2, 15.2, 30, 1.6, "Teşekkürler", 28, YESIL, True, PP_ALIGN.CENTER)

    hedef = Y("09_Sunum", "BMH405_Ara_Teslim_Sunumu.pptx")
    os.makedirs(os.path.dirname(hedef), exist_ok=True)
    prs.save(hedef)
    print("yazıldı:", hedef, len(prs.slides), "slayt")


if __name__ == "__main__":
    main()
