"""Mutasyon testi (Hafta 11): doğrulama paketinin "hatalı sürümleri yakalama" gücünü ölçer.

Notlandırmanın %20'si hocanın hazırladığı hatalı sürümleri yakalamaya dayanır. Bu betik aynı
şeyi kendi kendimize yapar: referans uygulamanın kopyasına bilinçli tek bir hata (mutant)
ekler, kara kutu paketini o kopyaya karşı çalıştırır ve paketin hatayı yakalayıp
yakalamadığını (öldürülen / hayatta kalan) raporlar.

Kullanım (04_Dogrulama_Paketi klasöründen):
    python mutasyon/mutasyon_testi.py            # tüm mutantlar, 4 paralel iş
    python mutasyon/mutasyon_testi.py M03 M10    # yalnızca seçilenler
Çıktı: mutasyon/MUTASYON_RAPORU.md
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor

BURASI = os.path.dirname(os.path.abspath(__file__))
PAKET = os.path.dirname(BURASI)
UYGULAMA = os.path.join(PAKET, "..", "05_Uygulama")

# (kimlik, açıklama, ilgili kural, dosya, eski metin, yeni metin)
MUTANTLAR = [
    ("M01", "Nem red eşiğinde > yerine >= (sınır değer hatası)", "KURAL-Q2 / B-10", "alan.py",
     'if nem > p["NEM_RED_ESIGI"]:', 'if nem >= p["NEM_RED_ESIGI"]:'),
    ("M02", "Sınıf 1 üst sınırında <= yerine <", "KURAL-Q3 / B-11", "alan.py",
     'if kapali <= p["SINIF1_KAPALI_UST"]:', 'if kapali < p["SINIF1_KAPALI_UST"]:'),
    ("M03", "Nem toleransı hiç uygulanmıyor", "KURAL-Q4 / B-09", "alan.py",
     'max(Decimal(0), nem - p["NEM_TOLERANS"])', 'max(Decimal(0), nem)'),
    ("M04", "Para yuvarlama yarım-yukarı yerine aşağı", "KURAL-G2 / B-16", "alan.py",
     'return x.quantize(KURUS, rounding=ROUND_HALF_UP)', 'return x.quantize(KURUS, rounding="ROUND_DOWN")'),
    ("M05", "Tartım anındaki değil günün en son fiyatı uygulanıyor", "KURAL-F2 / B-04", "alan.py",
     'return oncekiler[-1] if oncekiler else adaylar[0]', 'return adaylar[-1]'),
    ("M06", "Çuval darası düşülmüyor", "KURAL-K3 / B-07", "alan.py",
     ' - Decimal(cuval_adedi) * p["CUVAL_DARA_KG"]', ''),
    ("M07", "Kantar azami kapasitesinde <= yerine <", "KURAL-K2 / B-06", "alan.py",
     'dara < brut <= p["KANTAR_AZAMI_KG"]', 'dara < brut < p["KANTAR_AZAMI_KG"]'),
    ("M08", "Avans mahsubu FIFO yerine LIFO", "KURAL-A2 / B-21", "servis.py",
     'key=lambda a: (a["zaman"], a["id"]))', 'key=lambda a: (a["zaman"], a["id"]), reverse=True)'),
    ("M09", "Stopaj yerine borsa oranı kullanılıyor", "KURAL-D1 / B-17", "alan.py",
     'brut * p["STOPAJ_ORANI"] / YUZ', 'brut * p["BORSA_TESCIL_ORANI"] / YUZ'),
    ("M10", "Teslimat onayında dört göz kontrolü yok", "KURAL-O1 / B-24", "servis.py",
     'if t["kalite_giren"] == kul:', 'if False:'),
    ("M11", "Depo kapasitesi kontrolü yok", "KURAL-S2 / B-27", "servis.py",
     'if toplam > self.p["DEPO_KAPASITE_KG"]:', 'if False:'),
    ("M12", "Stok negatife düşebiliyor", "KURAL-S3 / B-28", "servis.py",
     'if yeni < 0:', 'if False:'),
    ("M13", "Nakit üst sınırında > yerine >=", "KURAL-P2 / B-22", "servis.py",
     'h["odenecek_tutar"] > self.p["NAKIT_ODEME_UST_LIMIT"]', 'h["odenecek_tutar"] >= self.p["NAKIT_ODEME_UST_LIMIT"]'),
    ("M14", "Mükerrer üretici kontrolü yok", "KURAL-U3 / B-01", "servis.py",
     'if any(u["tckn"] == tckn for u in self.ureticiler.values()):', 'if False:'),
    ("M15", "TCKN 11. hane kontrolü yok", "KURAL-U2", "dogrulama.py",
     'return sum(d[:10]) % 10 == d[10]', 'return True'),
    ("M16", "Ödeme onayında dört göz kontrolü yok", "KURAL-P3 / B-24", "servis.py",
     'if olay == "onay" and o["hazirlayan"] == kul:', 'if False:'),
    ("M17", "Aflatoksin şüphesi reddettirmiyor", "KURAL-Q2", "alan.py",
     'if aflatoksin:', 'if False:'),
    ("M18", "Yabancı madde red eşiğinde > yerine >=", "KURAL-Q2 / B-10", "alan.py",
     'if yabanci > p["YABANCI_MADDE_RED_ESIGI"]:', 'if yabanci >= p["YABANCI_MADDE_RED_ESIGI"]:'),
    ("M19", "Fire binde olarak hesaplanıyor", "KURAL-Q4", "alan.py",
     'fire = kg_yuvarla(net * oran / YUZ)', 'fire = kg_yuvarla(net * oran / 1000)'),
    ("M20", "Ödenecek 0 iken yöntem MAHSUP olmuyor", "KURAL-P2 / B-21", "servis.py",
     'if h["odenecek_tutar"] == 0:', 'if False:'),
    ("M21", "IBAN sağlama (mod-97) kontrolü yok", "KURAL-U4", "dogrulama.py",
     'return int(sayisal) % 97 == 1', 'return True'),
    ("M22", "Kantar görevlisi teslimat onaylayabiliyor (yetki)", "KURAL-G5 / §10 / B-24", "servis.py",
     '_yetki(rol, {"YONETICI"})\n        with self._kilit:\n            t = self._bul(self.teslimatlar, tid, "Teslimat")\n            teslimat_gecis_kontrol("onay"',
     '_yetki(rol, {"YONETICI", "KANTAR"})\n        with self._kilit:\n            t = self._bul(self.teslimatlar, tid, "Teslimat")\n            teslimat_gecis_kontrol("onay"'),
    ("M23", "Sınıf 2 üst sınırında <= yerine <", "KURAL-Q3 / B-11", "alan.py",
     'elif kapali <= p["SINIF2_KAPALI_UST"]:', 'elif kapali < p["SINIF2_KAPALI_UST"]:'),
    ("M24", "Asgari net ağırlık kontrolü yok", "KURAL-K3 / B-06", "alan.py",
     'if net < p["ASGARI_NET_KG"]:', 'if False:'),
    # ---- ikinci tur (iyileştirme turu): şimdiye kadar hedeflenmemiş kurallar
    ("M25", "Fiyat girilince bekleyen teslimatlar fiyatlanmıyor", "KURAL-F3 / B-05", "servis.py",
     'if t["durum"] == "FIYAT_BEKLIYOR" and t["sinif"] == sinif', 'if False and t["sinif"] == sinif'),
    # Not: ilk denemedeki M26 ("bekleyen teslimatı gün filtresi olmadan fiyatla") EŞDEĞER mutant çıktı:
    # alan.uygulanacak_fiyat günü zaten filtrelediği için davranış değişmiyordu. Yerine gerçek bir hata kondu.
    ("M26", "Negatif çuval adedi kabul ediliyor (net şişer)", "KURAL-K3 / B-07", "alan.py",
     'if cuval_adedi < 0:', 'if False:'),
    ("M27", "Gün içinde giriş anından önce başlayan (geriye dönük) fiyat sürümü engellenmiyor", "KURAL-F1 / B-15", "servis.py",
     'if ayni and giris.date() == gun and gecerlilik < giris:', 'if False:'),
    ("M28", "Sıfır fiyat kabul ediliyor", "KURAL-F1", "servis.py",
     'if fiyat <= 0:', 'if fiyat < 0:'),
    ("M29", "Dara zamanı brüt zamanından önce olabiliyor", "KURAL-K4 / B-03", "servis.py",
     'if z < t["brut_zamani"]:', 'if False:'),
    ("M30", "PASİF üretici için teslimat açılabiliyor", "KURAL-U5", "servis.py",
     'if u["durum"] != "AKTIF":', 'if False:'),
    ("M31", "İptal gerekçesi zorunlu değil", "KURAL-I1 / B-32", "servis.py",
     'if not gerekce:', 'if False:'),
    ("M32", "Onaylı teslimat iptalinde stok ters kaydı yapılmıyor", "KURAL-I2 / B-32", "servis.py",
     '-t["odemeye_esas_kg"], "IPTAL_TERS_KAYIT"', 'Decimal("0"), "IPTAL_TERS_KAYIT"'),
    ("M33", "Kantar görevlisi onaylı teslimatı iptal edebiliyor", "KURAL-I2 / §10", "servis.py",
     '_yetki(rol, {"YONETICI"})\n                if self.stok', '_yetki(rol, {"YONETICI", "KANTAR"})\n                if self.stok'),
    ("M34", "Ödeme iptalinde ayrılan avans geri bırakılmıyor", "KURAL-P4 / B-21", "servis.py",
     'self.avanslar[m["avans_id"]]["kalan"] += m["tutar"]', 'pass'),
    ("M35", "Ödeme tamamlanınca teslimatlar ODENDI olmuyor", "KURAL-P4 / B-35", "servis.py",
     't["durum"] = "ODENDI"', 'pass'),
    ("M36", "Başka üreticinin teslimatı ödemeye alınabiliyor", "KURAL-P1 / B-23", "servis.py",
     'if t["uretici_id"] != u["id"]:', 'if False:'),
    ("M37", "IBAN'sız üreticiye havale hazırlanabiliyor", "KURAL-P2 / B-22", "servis.py",
     'elif yontem == "HAVALE" and not u["iban"]:', 'elif False:'),
    ("M38", "Tamamlanmamış ödeme için makbuz üretilebiliyor", "KURAL-P6", "servis.py",
     'if o["durum"] != "TAMAMLANDI":', 'if False:'),
    ("M39", "Günlük rapor ödenmiş teslimatları saymıyor", "KURAL-R1 / B-29", "servis.py",
     'onayli = {"ONAYLANDI", "ODEMEDE", "ODENDI"}', 'onayli = {"ONAYLANDI", "ODEMEDE"}'),
    ("M40", "Ekstrede kalan avans borcundan mahsup düşülmüyor", "KURAL-R2 / B-29", "servis.py",
     '- mahsup_kesin,', ','),
    ("M41", "Borsa tescil ücreti hesaplanmıyor", "KURAL-D1 / B-18", "alan.py",
     'brut * p["BORSA_TESCIL_ORANI"] / YUZ', 'brut * 0 / YUZ'),
    ("M42", "Geçerlilik anı = tartım anı iken eski fiyat uygulanıyor", "KURAL-F2 / B-04", "alan.py",
     'if f["gecerlilik"] <= tartim_zamani]', 'if f["gecerlilik"] < tartim_zamani]'),
    ("M43", "O gün fiyat yoksa önceki günün fiyatı kullanılıyor", "KURAL-F3 / B-05", "alan.py",
     'f["tarih"] == gun and f["sinif"] == sinif', 'f["tarih"] <= gun and f["sinif"] == sinif'),
    ("M44", "Muhasebe parametre değiştirebiliyor", "KURAL-G5 / §10", "servis.py",
     '_yetki(rol, {"YONETICI"})\n        with self._kilit:\n            yeni = dict(self.p)',
     '_yetki(rol, {"YONETICI", "MUHASEBE"})\n        with self._kilit:\n            yeni = dict(self.p)'),
    ("M45", "Teslimat onayı denetim izine yazılmıyor", "KURAL-G4 / B-25", "servis.py",
     'self._iz(kul, rol, "teslimat", t["id"], "onay", "FIYATLANDI", "ONAYLANDI", z)', 'pass'),
    ("M46", "Kalite oranında 100 üstü kabul ediliyor", "KURAL-Q1 / B-12", "alan.py",
     'if x < 0 or x > YUZ:', 'if x < 0:'),
    ("M47", "Gönderilmiş ödeme iptal edilebiliyor", "KURAL-P3 / B-35", "durumlar.py",
     '"iptal":   ({"HAZIRLANDI", "ONAYLANDI", "BASARISIZ"}, "IPTAL"),',
     '"iptal":   ({"HAZIRLANDI", "ONAYLANDI", "BASARISIZ", "GONDERILDI"}, "IPTAL"),'),
    ("M48", "Onaylanmış teslimatın kalitesi yeniden girilebiliyor", "KURAL-Q5 / B-33", "servis.py",
     'if t["durum"] not in {"TARTILDI", "FIYAT_BEKLIYOR", "FIYATLANDI"}:',
     'if t["durum"] not in {"TARTILDI", "FIYAT_BEKLIYOR", "FIYATLANDI", "ONAYLANDI"}:'),
    ("M49", "Saat dilimi UTC alınıyor (gün sınırı kayar)", "KURAL-G1 / B-03", "alan.py",
     'ISTANBUL = timezone(timedelta(hours=3), name="Europe/Istanbul")',
     'ISTANBUL = timezone(timedelta(hours=0), name="Europe/Istanbul")'),
    ("M50", "Avans mahsubu net hak ediş yerine brüt tutar üzerinden", "KURAL-A2 / B-21", "alan.py",
     'mahsuplar = avans_mahsubu(net_hak, acik_avanslar)', 'mahsuplar = avans_mahsubu(brut, acik_avanslar)'),
    # ---- üçüncü tur: kod kapsamı ölçümünün gösterdiği boşluklar (KK-57…60 ile kapatıldı)
    ("M51", "IBAN güncellemesi kayda yazılmıyor", "KURAL-U4", "servis.py",
     'u["iban"] = iban', 'pass'),
    ("M52", "Teslimat sorgusunda durum süzgeci yok sayılıyor", "KURAL-R4", "servis.py",
     'if durum and t["durum"] != durum:', 'if False:'),
    ("M53", "TCKN 10. hane sağlaması yapılmıyor", "KURAL-U2", "dogrulama.py",
     'if (tek * 7 - cift) % 10 != d[9]:', 'if False:'),
    # ---- dördüncü tur: ikinci bağımsız incelemenin bulduğu açıklar (düzeltildi, mutantla korunuyor)
    ("M54", "Aynı başlangıçlı fiyat sürümü kabul ediliyor (tartılmış teslimatın fiyatı değişir)", "KURAL-F2 / B-04",
     "servis.py", 'if ayni and gecerlilik <= max(', 'if ayni and gecerlilik < max('),
    ("M55", "Aflatoksin alanı gönderilmezse 'şüphe yok' sayılıyor", "KURAL-Q1 / B-12", "servis.py",
     '_gerekli(v, "nem", "yabanci_madde", "kapali_oran", "aflatoksin_supheli")\n'
     '        with self._kilit:\n            t = self._bul(self.teslimatlar, tid, "Teslimat")\n'
     '            if t["durum"] not in {"TARTILDI", "FIYAT_BEKLIYOR", "FIYATLANDI"}:',
     '_gerekli(v, "nem", "yabanci_madde", "kapali_oran")\n'
     '        v = {"aflatoksin_supheli": False, **v}\n'
     '        with self._kilit:\n            t = self._bul(self.teslimatlar, tid, "Teslimat")\n'
     '            if t["durum"] not in {"TARTILDI", "FIYAT_BEKLIYOR", "FIYATLANDI"}:'),
    ("M56", "Brüt ağırlık yuvarlanmadan denetleniyor (0,04 kg → 0,0 kg kabul)", "KURAL-K2 / B-06", "servis.py",
     'kg = kg_yuvarla(ondalik(v["kg"], "kg", "GECERSIZ_TARTIM"))', 'kg = ondalik(v["kg"], "kg", "GECERSIZ_TARTIM")'),
    ("M57", "Sonraki fiyat sürümü varsayılan olarak gece yarısından başlıyor", "KURAL-F1 / B-15", "servis.py",
     '            else:\n                gecerlilik = giris', '            else:\n                gecerlilik = datetime(gun.year, gun.month, gun.day, tzinfo=ISTANBUL)'),
]


def mutant_calistir(m):
    kimlik, aciklama, kural, dosya, eski, yeni = m
    gecici = tempfile.mkdtemp(prefix=f"fistik_{kimlik}_")
    hedef = os.path.join(gecici, "uygulama")
    shutil.copytree(UYGULAMA, hedef, ignore=shutil.ignore_patterns("__pycache__", "veri*.json"))
    yol = os.path.join(hedef, "fistik", dosya)
    with open(yol, encoding="utf-8") as f:
        kaynak = f.read()
    if kaynak.count(eski) != 1:
        shutil.rmtree(gecici, ignore_errors=True)
        return kimlik, aciklama, kural, "UYGULANAMADI", f"eski metin {kaynak.count(eski)} kez bulundu", 0.0
    with open(yol, "w", encoding="utf-8") as f:
        f.write(kaynak.replace(eski, yeni))
    ortam = dict(os.environ, FISTIK_UYGULAMA=hedef, PYTHONDONTWRITEBYTECODE="1")
    bas = time.time()
    r = subprocess.run([sys.executable, "-m", "pytest", "-x", "-q", "-m", "not performans", "-p", "no:cacheprovider",
                        "--tb=line"], cwd=PAKET, env=ortam, capture_output=True, text=True, encoding="utf-8",
                       errors="replace")
    sure = time.time() - bas
    shutil.rmtree(gecici, ignore_errors=True)
    if r.returncode == 0:
        return kimlik, aciklama, kural, "HAYATTA KALDI", "", sure
    yakalayan = ""
    for satir in r.stdout.splitlines():
        if satir.startswith("FAILED") or satir.startswith("ERROR"):
            yakalayan = satir.split(" - ")[0].replace("FAILED ", "").replace("ERROR ", "")
            break
    return kimlik, aciklama, kural, "ÖLDÜRÜLDÜ", yakalayan, sure


def main():
    secilen = set(sys.argv[1:])
    liste = [m for m in MUTANTLAR if not secilen or m[0] in secilen]
    with ThreadPoolExecutor(max_workers=4) as hav:
        sonuclar = list(hav.map(mutant_calistir, liste))
    olu = sum(1 for s in sonuclar if s[3] == "ÖLDÜRÜLDÜ")
    gecerli = sum(1 for s in sonuclar if s[3] != "UYGULANAMADI")
    skor = 100 * olu / gecerli if gecerli else 0
    satirlar = ["# Mutasyon Testi Raporu", "",
                f"Tarih: {time.strftime('%Y-%m-%d %H:%M')}  ",
                f"Mutant sayısı: {gecerli} · Öldürülen: {olu} · **Mutasyon skoru: %{skor:.1f}**", "",
                "Her mutant referans uygulamada tek bir bilinçli hatadır (hocanın 'hatalı sürümleri' gibi). "
                "Kara kutu paketi hatayı en az bir testin başarısız olmasıyla yakalarsa mutant 'öldürülmüş' sayılır.",
                "", "| No | Bilinçli hata | Kural / belirsizlik | Sonuç | Yakalayan ilk test | Süre (sn) |",
                "|---|---|---|---|---|---|"]
    for k, a, ku, s, y, sure in sonuclar:
        satirlar.append(f"| {k} | {a} | {ku} | {s} | `{y}` | {sure:.0f} |" if y else
                        f"| {k} | {a} | {ku} | {s} | — | {sure:.0f} |")
    satirlar += ["", "## Geçmiş: paket nasıl güçlendi?", "",
                 "| Ölçüm | Skor | Hayatta kalan | Yapılan |", "|---|---|---|---|",
                 "| 1 | 22/24 (%91,7) | M07 kantar azamisi sınırı, M22 kantar görevlisinin onay yetkisi | "
                 "Azami brütün kendisi (60 000 kg) yalnızca reddedilmeme açısından sınanıyordu, net hesabı "
                 "doğrulanmıyordu → **KK-08b**; yetki testi 8 işlemden yalnızca bazılarını deniyordu → "
                 "**KK-42b** (8 işlem × 5 rol tam matris) |",
                 "| 2 | 24/24 (%100) | — | — |",
                 "| 3 | 26 yeni mutant (M25–M50) eklendi: 25/26 | M26 (ilk hâli) | İnceleme: **eşdeğer mutant** — "
                 "değişen satırın etkisi alan katmanındaki aynı filtreyle siliniyordu; hiçbir test yakalayamaz, "
                 "çünkü davranış değişmemişti. Gerçek bir hatayla (negatif çuval adedi) değiştirildi |",
                 "| 4 | 50/50 (%100) | — | — |",
                 "| 5 | +3 mutant (M51–M53) kod kapsamı boşluklarından | — | Kapsam ölçümü (`KAPSAM_RAPORU.md`) "
                 "IBAN güncellemesi, sorgu süzgeci ve TCKN 10. hanesinin hiç denenmediğini gösterdi → KK-57…60 "
                 "yazıldı; bu mutantlar o testlerden önce hayatta kalırdı |",
                 "| 6 | +4 mutant (M54–M57) ikinci bağımsız incelemeden | — | İnceleme, tartımdan sonra girilen "
                 "fiyatın teslimatı etkileyebildiğini (KURAL-F2 ihlali), aflatoksin alanının sessizce 'yok' "
                 "sayıldığını ve ağırlıkların yuvarlanmadan denetlendiğini buldu → kod düzeltildi, KK-22c ve "
                 "KK-59 satırları eklendi. Bu turda da iki gözlem: M55'in ilk hâli **eşdeğer** çıktı (alan iki yerde "
                 "denetleniyordu), M54 ve M27 ise başka bir kontrolün gölgesinde kalıyordu → testlere yalnızca o "
                 "kontrolün yakalayabileceği durumlar eklendi |", "",
                 "Ders: testlerin hepsinin geçmesi, hata yakalayacakları anlamına gelmez (Hafta 11). "
                 "Hocanın gizli testlerinin 1/3'ü Hafta 13'te açılınca, onların yakaladığı hata türleri yeni mutant "
                 "olarak buraya eklenecek."]
    satirlar += ["", "Yeniden üretmek için: `python mutasyon/mutasyon_testi.py` (04_Dogrulama_Paketi klasöründen)."]
    with open(os.path.join(BURASI, "MUTASYON_RAPORU.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(satirlar) + "\n")
    print("\n".join(satirlar))
    return 0 if olu == gecerli else 1


if __name__ == "__main__":
    sys.exit(main())
