"""Diyagramları çizer (Graphviz kurulamadığı için matplotlib ile).

    python araclar/diyagram_ciz.py

Çıktılar 02_Spesifikasyon/diyagramlar/ altına PNG + SVG olarak yazılır:
  kapsam_diyagrami      — Hafta 5: ortada tek kutu, dış varlıklar, etiketli oklar (DeMarco)
  paydas_sogani         — Hafta 4: katmanlı paydaş gösterimi (Alexander)
  durum_teslimat        — Hafta 6: teslimat durum makinesi (geçişler KODDAKİ tablodan okunur)
  durum_odeme           — Hafta 6: ödeme durum makinesi (geçişler KODDAKİ tablodan okunur)
  mimari_katmanlar      — ADR-002: katmanlı mimari
Durum makinesi diyagramları 05_Uygulama/fistik/durumlar.py içindeki geçiş tablolarından üretildiği için
diyagram ile kod birbirinden ayrışamaz; tabloda olmayan bir ok çizilmez, çizilen her ok tabloda vardır.
"""
from __future__ import annotations

import math
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Ellipse, FancyArrowPatch, FancyBboxPatch  # noqa: E402

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, "05_Uygulama"))
from fistik.durumlar import ODEME_GECISLERI, TESLIMAT_GECISLERI, TESLIMAT_HEDEF  # noqa: E402

CIKTI = os.path.join(KOK, "02_Spesifikasyon", "diyagramlar")
os.makedirs(CIKTI, exist_ok=True)
plt.rcParams["font.family"] = "Segoe UI"
YESIL, KOYU, GRI, KIRMIZI, SARI = "#4a6b2a", "#2f3b22", "#6b7280", "#a33", "#b7791f"


def kaydet(fig, ad):
    for uz in ("png", "svg"):
        fig.savefig(os.path.join(CIKTI, f"{ad}.{uz}"), dpi=170 if uz == "png" else None, bbox_inches="tight",
                    facecolor="white")
    plt.close(fig)
    print("yazıldı:", ad)


def kutu(ax, x, y, w, h, metin, renk="#ffffff", kenar=KOYU, kalin=1.4, boyut=10, cizgi="-", yuvarlak=0.08, agirlik="normal"):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle=f"round,pad=0.02,rounding_size={yuvarlak}",
                                fc=renk, ec=kenar, lw=kalin, ls=cizgi, zorder=3))
    ax.text(x, y, metin, ha="center", va="center", fontsize=boyut, zorder=4, weight=agirlik, wrap=True)


def kenar_noktasi(cx, cy, hw, hh, dx, dy):
    """(cx,cy) merkezli, yarı genişlik hw, yarı yükseklik hh dikdörtgenin (dx,dy) yönündeki kenar noktası."""
    t = min(hw / abs(dx) if dx else math.inf, hh / abs(dy) if dy else math.inf)
    return cx + dx * t, cy + dy * t


# --------------------------------------------------------------------------- kapsam diyagramı
def kapsam():
    fig, ax = plt.subplots(figsize=(20, 15))
    ax.set_xlim(-12.6, 12.6)
    ax.set_ylim(-9.4, 9.0)
    ax.axis("off")
    SX, SY = 2.3, 5.0  # merkez kutunun yarı genişliği / yarı yüksekliği
    kutu(ax, 0, 0, 2 * SX, 2 * SY,
         "SİİRT FISTIĞI\nALIM VE\nÜRETİCİ ÖDEME\nSİSTEMİ\n\n(inşa ettiğimiz\ntek şey)", renk="#e9f0df", kenar=YESIL,
         kalin=3, boyut=15, agirlik="bold")
    EW, EH = 1.45, 0.5
    RENK_G, RENK_C = YESIL, "#1f4e79"

    def okla(s, t, renk, kesik):
        ax.add_patch(FancyArrowPatch(s, t, arrowstyle="-|>", mutation_scale=17, lw=1.7, color=GRI if kesik else renk,
                                     ls="--" if kesik else "-", zorder=2))

    def yazi(x, y, metin, renk, kesik, ha="center", va="center"):
        ax.text(x, y, metin, fontsize=9.6, ha=ha, va=va, color=GRI if kesik else renk, zorder=5)

    # yan sütunlar: (ad, y, sisteme giren, sistemden çıkan, kesikli)
    sol = [("Kantar görevlisi", 3.9, "plaka, brüt / dara kg, çuval adedi,\niptal gerekçesi", "fiş no, net kg, durum", False),
           ("Kalite uzmanı", 1.3, "nem, yabancı madde, kapalı oran,\naflatoksin şüphesi", "sınıf, fire kg, ödemeye esas kg", False),
           ("Yönetici", -1.3, "günlük sınıf fiyatları, onaylar,\nparametreler, onay sonrası iptal", "günlük alım raporu, onay bekleyenler", False),
           ("Muhasebe", -3.9, "avans, ödeme talimatı,\nbanka sonucu", "ödeme dökümü, kesintiler, ekstre", False)]
    sag = [("Kantar cihazı", 4.2, "ağırlık okuması (gelecek sürüm)", None, True),
           ("SMS servisi", 2.1, None, "teslimat / ödeme bildirimi (Could)", True),
           ("Banka", 0.0, None, "havale talimatı dökümü (IBAN, tutar);\nsonucu muhasebe girer", True),
           ("GİB e-Müstahsil", -2.1, None, "müstahsil makbuzu verisi (döküm)", True),
           ("Ticaret borsası", -4.2, "referans fiyat (bilgi)", "tescil dökümü (kg, tutar)", True)]
    for taraf, liste, ex in (("sol", sol, -9.6), ("sag", sag, 9.6)):
        for ad, y, giren, cikan, kesik in liste:
            kutu(ax, ex, y, 2 * EW, 2 * EH, ad, renk="#f7f7f7" if kesik else "#ffffff", cizgi="--" if kesik else "-",
                 kenar=GRI if kesik else KOYU, boyut=12, agirlik="bold")
            ic = -SX - 0.08 if taraf == "sol" else SX + 0.08
            dis = ex + EW + 0.08 if taraf == "sol" else ex - EW - 0.08
            orta = (ic + dis) / 2
            if giren:
                yy = y + 0.2 if cikan else y
                okla((dis, yy), (ic, yy), RENK_G, kesik)
                yazi(orta, yy + 0.12, giren, RENK_G, kesik, va="bottom")
            if cikan:
                yy = y - 0.2 if giren else y
                okla((ic, yy), (dis, yy), RENK_C, kesik)
                yazi(orta, yy - 0.12, cikan, RENK_C, kesik, va="top")
    # üst ve alt
    for ad, ey, giren, cikan in (("Üretici", 7.4, "TCKN, ad-soyad, IBAN\n(kantar görevlisi aracılığıyla)",
                                  "tartım fişi, kalite sonucu,\nmüstahsil makbuzu, ekstre"),
                                 ("Depo sorumlusu", -7.4, "stok çıkışı\n(satış / sevk / fire)",
                                  "sınıf bazında stok,\ndoluluk oranı")):
        kutu(ax, 0, ey, 2 * EW + 0.6, 2 * EH, ad, boyut=12, agirlik="bold")
        isaret = 1 if ey > 0 else -1
        dis = ey - isaret * (EH + 0.08)
        ic = isaret * (SY + 0.08)
        dolayli = ad == "Üretici"     # üreticinin bilgisi kantar görevlisi aracılığıyla girer
        okla((-0.35, dis), (-0.35, ic), RENK_G, dolayli)
        yazi(-0.55, (dis + ic) / 2, giren, RENK_G, dolayli, ha="right")
        okla((0.35, ic), (0.35, dis), RENK_C, False)
        yazi(0.55, (dis + ic) / 2, cikan, RENK_C, False, ha="left")
    ax.text(-12.4, -9.2,
            "Okuma: ortadaki kutu sistemdir; çevresindeki TÜM kutular sınırın dışındaki dış varlıklardır. Yeşil ok = sisteme giren, "
            "mavi ok = sistemden çıkan bilgi. Düz ok = bu sürümde doğrudan akış; kesikli ok = dolaylı (başka bir aktör aracılığıyla),\n"
            "yalnızca döküm ya da gelecek sürüm. Kesikli kutu = bu sürümde sistemin bağlantı kurmadığı dış sistem. "
            "Kantar cihazı yazılımı, banka API'si, GİB e-Müstahsil ve borsa sistemleri İNŞA EDİLMEZ; sistem onlarla yalnızca konuşur "
            "(Hafta 5, slayt 7). Banka sonucu, muhasebenin girdiği \"banka sonucu\" akışıdır.",
            fontsize=10, va="bottom", color="#333")
    ax.set_title("Kapsam Diyagramı (Context Diagram) — Siirt Fıstığı Alım ve Üretici Ödeme Sistemi", fontsize=17,
                 weight="bold", pad=10)
    kaydet(fig, "kapsam_diyagrami")


# --------------------------------------------------------------------------- paydaş soğanı
def sogan():
    fig, ax = plt.subplots(figsize=(14, 10.5))
    ax.set_xlim(-7.2, 7.2)
    ax.set_ylim(-5.4, 5.6)
    ax.axis("off")
    katmanlar = [
        (13.8, 10.2, "#f2f5ee", "Geniş çevre"),
        (10.0, 7.4, "#e3ebd8", "Doğrudan etkilenenler"),
        (6.4, 4.7, "#cddcb8", "İşletenler"),
        (3.0, 2.1, "#9fbe7a", "Sistem"),
    ]
    for w, h, renk, ad in katmanlar:
        ax.add_patch(Ellipse((0, 0), w, h, fc=renk, ec=KOYU, lw=1.2))
    ax.text(0, 0.15, "Fıstık alım ve\nödeme sistemi", ha="center", va="center", fontsize=12, weight="bold")
    ax.text(0, -0.65, "(yazılım + kantar fişi + makbuz)", ha="center", fontsize=8.5)
    ax.text(0, 2.05, "İŞLETENLER", ha="center", fontsize=10, weight="bold", color=KOYU)
    for x, y, t in [(-2.55, 0.9, "Kantar görevlisi"), (2.55, 0.9, "Kalite uzmanı"), (-2.6, -0.85, "Muhasebe"),
                    (2.6, -0.85, "Depo sorumlusu"), (0, -1.75, "Yönetici (fiyat, onay)")]:
        ax.text(x, y, t, ha="center", fontsize=10)
    ax.text(0, 3.4, "DOĞRUDAN ETKİLENENLER", ha="center", fontsize=10, weight="bold", color=KOYU)
    for x, y, t in [(-3.9, 2.0, "Üreticiler\n(çiftçi, bahçe sahibi)"), (3.9, 2.0, "Kooperatif ortakları"),
                    (-4.3, 0.0, "Kooperatif / firma\nyönetimi"), (4.3, 0.0, "Nakliyeci / şoför\n(kuyrukta bekler)"),
                    (-3.6, -2.3, "Avans alan üretici\n(borç bakiyesi)"), (3.6, -2.3, "Bilgi işlem\n(kurulum, yedek)"),
                    (0, -3.15, "Mali müşavir (makbuz, beyan)")]:
        ax.text(x, y, t, ha="center", va="center", fontsize=9.5)
    ax.text(0, 4.75, "GENİŞ ÇEVRE", ha="center", fontsize=10, weight="bold", color=KOYU)
    for x, y, t in [(-5.4, 3.0, "Gelir İdaresi (GİB)\ne-Müstahsil, stopaj"), (5.4, 3.0, "Siirt Ticaret Borsası\n(tescil, fiyat)"),
                    (-6.15, 0.2, "Bankalar"), (6.15, 0.2, "SGK / Bağ-Kur"),
                    (-5.3, -2.9, "Tarım ve Orman\nMüd. (ÇKS, destek)"), (5.3, -2.9, "Gıda denetimi\n(aflatoksin)"),
                    (0, -4.55, "Alıcılar / ihracatçılar · Rakip alıcılar · Yerel ekonomi")]:
        ax.text(x, y, t, ha="center", va="center", fontsize=9.2)
    ax.set_title("Paydaş Soğanı — Siirt Fıstığı Alım ve Üretici Ödeme Sistemi", fontsize=15, weight="bold")
    ax.text(-7.1, -5.35, "Hafta 4 sorusu: En kolay unutulan paydaş? → Nakliyeci/şoför (kuyruk süresi = KS-01) ve "
                         "aflatoksin denetimi (red kuralı). İkisi de canlıya geçince, en pahalı zamanda fark edilir.",
            fontsize=9, color="#333")
    kaydet(fig, "paydas_sogani")


# --------------------------------------------------------------------------- durum makineleri
def ok(ax, a, b, etiket, poz, rad=0.0, renk=KOYU, ls="-", etiket_ofs=(0, 0), boyut=8.8):
    (x1, y1), (x2, y2) = poz[a], poz[b]
    hw, hh = 1.0, 0.32
    dx, dy = x2 - x1, y2 - y1
    n = math.hypot(dx, dy)
    s = kenar_noktasi(x1, y1, hw, hh, dx / n, dy / n)
    t = kenar_noktasi(x2, y2, hw, hh, -dx / n, -dy / n)
    ax.add_patch(FancyArrowPatch(s, t, connectionstyle=f"arc3,rad={rad}", arrowstyle="-|>", mutation_scale=15,
                                 lw=1.4, color=renk, ls=ls, zorder=2))
    mx, my = (s[0] + t[0]) / 2, (s[1] + t[1]) / 2
    # yayın tepe noktası
    mx += -rad * (t[1] - s[1]) / 2 + etiket_ofs[0]
    my += rad * (t[0] - s[0]) / 2 + etiket_ofs[1]
    ax.text(mx, my, etiket, fontsize=boyut, ha="center", va="center", color=renk, zorder=5,
            bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.95))


def durum_kutulari(ax, poz, son, baslangic):
    for d, (x, y) in poz.items():
        renk = "#f3d3d3" if d in ("REDDEDILDI", "IPTAL", "BASARISIZ") else ("#d9ecd0" if d in son else "#ffffff")
        kutu(ax, x, y, 2.0, 0.64, d, renk=renk, kalin=2.6 if d in son else 1.4, boyut=10, agirlik="bold")
    x, y = poz[baslangic]
    ax.plot([x - 1.6], [y], "o", color="black", ms=11, zorder=5)
    ax.add_patch(FancyArrowPatch((x - 1.5, y), (x - 1.02, y), arrowstyle="-|>", mutation_scale=14, color="black"))


ETIKET_T = {
    ("brut_tartim", "BRUT_TARTILDI"): "brüt tartım [0 < kg ≤ 60 000]\n/ KANTAR",
    ("dara_tartim", "TARTILDI"): "dara tartım [0 < dara < brüt,\nnet ≥ 1 kg, zaman ≥ brüt] / KANTAR",
    ("kalite", "REDDEDILDI"): "kalite [nem>12 veya ym>10 veya\nkapalı>50 veya aflatoksin]",
    ("kalite", "FIYAT_BEKLIYOR"): "kalite [kabul ve\no gün sınıf fiyatı yok]",
    ("kalite", "FIYATLANDI"): "kalite [kabul ve fiyat var]\n/ tutar hesaplanır",
    ("fiyat_geldi", "FIYATLANDI"): "fiyat girildi\n(o gün, o sınıf)",
    ("onay", "ONAYLANDI"): "onay [kaliteyi giren ≠ onaylayan ve\nkapasite yeterli] / stok += esas kg",
    ("odemeye_al", "ODEMEDE"): "ödeme hazırlandı\n/ MUHASEBE",
    ("odeme_iptal", "ONAYLANDI"): "ödeme iptal\n/ avans geri bırakılır",
    ("odeme_tamam", "ODENDI"): "ödeme TAMAMLANDI\n/ mahsup kesinleşir",
}


def durum_teslimat():
    fig, ax = plt.subplots(figsize=(22, 12))
    ax.set_xlim(-2.6, 21.0)
    ax.set_ylim(-5.4, 5.0)
    ax.axis("off")
    poz = {"ACIK": (0, 3.2), "BRUT_TARTILDI": (5.4, 3.2), "TARTILDI": (10.8, 3.2), "REDDEDILDI": (18.2, 3.2),
           "FIYAT_BEKLIYOR": (10.8, 0.2), "FIYATLANDI": (16.0, 0.2), "ONAYLANDI": (16.0, -3.0), "ODEMEDE": (10.8, -3.0),
           "ODENDI": (5.4, -3.0), "IPTAL": (1.0, -0.6)}
    durum_kutulari(ax, poz, {"REDDEDILDI", "ODENDI", "IPTAL"}, "ACIK")
    cizilen = set()
    egri = {("kalite", "TARTILDI", "FIYATLANDI"): -0.12, ("kalite", "FIYATLANDI", "REDDEDILDI"): 0.0,
            ("odeme_iptal", "ODEMEDE", "ONAYLANDI"): 0.45, ("odemeye_al", "ONAYLANDI", "ODEMEDE"): 0.0}
    for olay, kaynaklar in TESLIMAT_GECISLERI.items():
        if olay == "iptal":
            continue
        for k in sorted(kaynaklar):
            for h in sorted(TESLIMAT_HEDEF[olay]):
                if k == h:
                    continue
                anahtar = (olay, k, h)
                # kalite yeniden girişleri (FIYAT_BEKLIYOR/FIYATLANDI kaynaklı) ayrıca not olarak gösterilir
                if olay == "kalite" and k != "TARTILDI":
                    continue
                etiket = ETIKET_T.get((olay, h), olay)
                ofs = (0, 0)
                if anahtar == ("kalite", "TARTILDI", "FIYATLANDI"):
                    ofs = (0.9, 0.35)
                if anahtar == ("kalite", "TARTILDI", "FIYAT_BEKLIYOR"):
                    ofs = (-1.2, 0)
                if anahtar == ("odeme_iptal", "ODEMEDE", "ONAYLANDI"):
                    ofs = (0, -1.35)
                if anahtar == ("odemeye_al", "ONAYLANDI", "ODEMEDE"):
                    ofs = (0, 0.55)
                if anahtar == ("fiyat_geldi", "FIYAT_BEKLIYOR", "FIYATLANDI"):
                    ofs = (0, 0.5)
                ok(ax, k, h, etiket, poz, rad=egri.get(anahtar, 0.0), etiket_ofs=ofs)
                cizilen.add(anahtar)
    for k in sorted(TESLIMAT_GECISLERI["iptal"]):
        ok(ax, k, "IPTAL", "", poz, rad={"FIYATLANDI": 0.12, "ONAYLANDI": -0.08}.get(k, 0.0), renk=KIRMIZI, ls="--")
    ax.text(-2.4, -1.75, "iptal [gerekçe zorunlu]\n• onay öncesi: KANTAR/YONETICI\n• ONAYLANDI: yalnızca YONETICI,\n"
                         "  stok yetmeli → stok ters kayıt", fontsize=9, color=KIRMIZI, va="top")
    ax.text(16.6, 1.8, "kalite yeniden girilebilir\n(FIYAT_BEKLIYOR / FIYATLANDI →\nREDDEDILDI / FIYAT_BEKLIYOR /\n"
                       "FIYATLANDI; son giriş geçerli)", fontsize=8.6, color=SARI, ha="left", va="center")
    ax.text(-2.4, -4.6, "Kalın kenarlı kutu = son durum (REDDEDILDI, ODENDI, IPTAL). Tabloda olmayan her olay "
                        "→ 409 DURUM_GECERSIZ (KK-49). Diyagram 05_Uygulama/fistik/durumlar.py tablosundan "
                        "otomatik çizilmiştir.", fontsize=9, color="#333")
    ax.set_title("Teslimat Durum Makinesi", fontsize=16, weight="bold")
    kaydet(fig, "durum_teslimat")
    return cizilen


def durum_odeme():
    fig, ax = plt.subplots(figsize=(18, 8))
    ax.set_xlim(-2.6, 17.4)
    ax.set_ylim(-3.6, 3.4)
    ax.axis("off")
    poz = {"HAZIRLANDI": (0, 1.6), "ONAYLANDI": (5.0, 1.6), "GONDERILDI": (10.0, 1.6), "TAMAMLANDI": (15.0, 1.6),
           "BASARISIZ": (10.0, -1.6), "IPTAL": (2.5, -1.6)}
    durum_kutulari(ax, poz, {"TAMAMLANDI", "IPTAL"}, "HAZIRLANDI")
    et = {"onay": "onay [hazırlayan ≠ onaylayan]\n/ YONETICI", "gonder": "gönder / MUHASEBE",
          "basarili": "sonuç: başarılı\n/ teslimatlar ODENDI", "basarisiz": "sonuç: başarısız",
          "iptal": "iptal / avans ve\nteslimatlar geri bırakılır"}
    for olay, (kaynaklar, hedef) in ODEME_GECISLERI.items():
        for k in sorted(kaynaklar):
            rad = 0.0
            ofs = (0, 0)
            if olay == "gonder" and k == "BASARISIZ":
                rad, ofs = 0.35, (1.75, 0)
            if olay == "basarisiz":
                rad, ofs = 0.35, (-1.75, 0)
            ok(ax, k, hedef, et[olay] if not (olay == "iptal" and k != "HAZIRLANDI") else "iptal",
               poz, rad=rad, renk=KIRMIZI if olay == "iptal" else KOYU, ls="--" if olay == "iptal" else "-",
               etiket_ofs=ofs)
    ax.text(-2.4, -3.3, "GONDERILDI ve TAMAMLANDI durumunda iptal yoktur (bankadaki para geri çağrılamaz) → 409 (KK-50). "
                        "Diyagram fistik/durumlar.py tablosundan çizilmiştir.", fontsize=9, color="#333")
    ax.set_title("Ödeme Durum Makinesi", fontsize=16, weight="bold")
    kaydet(fig, "durum_odeme")


def mimari():
    fig, ax = plt.subplots(figsize=(13, 8))
    ax.set_xlim(0, 13)
    ax.set_ylim(0, 8.4)
    ax.axis("off")
    katman = [
        (7.2, "Sunum / Arayüz katmanı — api.py (Flask, HTTP/JSON) · web/index.html",
         "Yalnızca çeviri: istek → komut, sonuç → JSON. İş kuralı YOK. Hocanın arayüz sözleşmesi\n"
         "farklı çıkarsa yalnızca bu katman değişir (adaptör)."),
        (5.2, "Uygulama servisi — servis.py (Sistem)",
         "Yetki (rol tablosu), dört göz, durum geçişleri, kilit (eşzamanlılık), denetim izi, kalıcılık çağrısı."),
        (3.2, "Alan (domain) — alan.py · durumlar.py · dogrulama.py · parametreler.py",
         "Saf fonksiyonlar: net ağırlık, sınıflandırma, fiyat seçimi, kesintiler, FIFO mahsup.\n"
         "Yan etkisiz, HTTP ve dosyadan bağımsız; ön/son koşullar ve değişmezler burada."),
        (1.2, "Kalıcılık — JSON dosyası (atomik yazma) → ileride SQLite (ADR-005)",
         "Decimal ve zaman nesneleri kayıpsız kodlanır (\\$d / \\$t işaretleriyle)."),
    ]
    for y, b, a in katman:
        kutu(ax, 6.5, y, 12.2, 1.55, "", renk="#f3f6ee")
        ax.text(0.6, y + 0.38, b, fontsize=12, weight="bold", va="center")
        ax.text(0.6, y - 0.32, a, fontsize=9.6, va="center")
    for y in (6.42, 4.42, 2.42):
        ax.add_patch(FancyArrowPatch((6.5, y), (6.5, y - 0.45), arrowstyle="-|>", mutation_scale=18, color=YESIL, lw=2))
    ax.text(12.5, 0.1, "Bağımlılık yönü yalnızca aşağıya doğrudur.", fontsize=9, ha="right", color="#333")
    ax.set_title("Katmanlı Mimari (ADR-002)", fontsize=15, weight="bold")
    kaydet(fig, "mimari_katmanlar")


if __name__ == "__main__":
    kapsam()
    sogan()
    durum_teslimat()
    durum_odeme()
    mimari()
