# language: tr
# Kaynak: araclar/kabul_kriteri_verisi.py · Kurallar: 02_Spesifikasyon/05_Is_Kurallari.md

Özellik: Avans, kesintiler ve ödeme
  Siirt Fıstığı Alım ve Üretici Ödeme Sistemi — dışarıdan gözlenebilir davranış (HTTP/JSON arayüzü).

  Geçmiş:
    Diyelim ki parametreler 05_Is_Kurallari.md §1'deki varsayılan değerlerde
    Ve tüm zamanlar Europe/Istanbul (+03:00) saatinde

  @KK-28 @Must @KURAL-F4 @KURAL-D1 @KURAL-D2 @B-17 @B-18 @B-19
  Senaryo: KK-28 Ödeme hesabı ve para korunumu — Avanssız ödeme
      Diyelim ki üreticinin 970,0 kg sınıf 1 (450,00 TL) onaylı teslimatı var
      Eğer ki muhasebe HAVALE ödemesi hazırlarsa
      O zaman brüt tutar 436 500,00 TL olur
      Ve stopaj 8 730,00 TL (%2), borsa tescil 873,00 TL (%0,2) olur
      Ve net hak ediş ve ödenecek tutar 426 897,00 TL olur
      Ve kesintiler + avans mahsubu + ödenecek = brüt tutar (kuruşu kuruşuna)

  @KK-28b @Must @KURAL-G2 @KURAL-G3 @B-16
  Senaryo: KK-28b Kuruş yuvarlama (yarım yukarı, kalem bazında) — Küsuratlı tutar
      Diyelim ki 1,7 kg × 10,33 TL = 17,561 TL'lik teslimat var
      Eğer ki ödeme hazırlanırsa
      O zaman brüt 17,56 TL, stopaj 0,35 TL (0,3512), borsa 0,04 TL (0,03512), ödenecek 17,17 TL olur
      Ve tüm tutarlar tam iki ondalıklı metin olarak döner (kayan nokta hatası yok)

  @KK-29 @Must @KURAL-A1 @KURAL-A2 @B-20 @B-21
  Senaryo: KK-29 Avanslar en eskiden başlanarak (FIFO) mahsup edilir — İki avans, yetersiz hak ediş
      Diyelim ki üreticiye 01.03'te 1 000 TL, 01.05'te 10 000 TL avans verilmiş
      Ve 10 000,00 TL brüt (net hak ediş 9 780,00 TL) onaylı teslimatı var
      Eğer ki ödeme hazırlanırsa
      O zaman 1. avanstan 1 000,00 TL, 2. avanstan 8 780,00 TL mahsup edilir

  @KK-30 @Must @KURAL-A2 @KURAL-D2 @KURAL-P2 @B-21
  Senaryo: KK-30 Ödenecek asla negatif olmaz; kalan avans devreder — Devreden avans borcu (KK-29'un devamı)
      O zaman ödenecek tutar 0,00 TL ve yöntem "MAHSUP" olur
      Ve ödeme tamamlanınca ekstrede kalan avans borcu 1 220,00 TL görünür
      Eğer ki yeni 10 000,00 TL'lik teslimat için ödeme hazırlanırsa
      O zaman 1 220,00 TL mahsup edilir ve ödenecek 8 560,00 TL olur

  @KK-31 @Must @KURAL-P2 @B-22
  Senaryo: KK-31 Havale için IBAN gerekir — IBAN'sız üretici
      Diyelim ki üreticinin IBAN'ı yok ve onaylı teslimatı var
      Eğer ki HAVALE ödemesi hazırlanmak istenirse
      O zaman hata kodu "IBAN_YOK" olur ve teslimat "ONAYLANDI" kalır

  @KK-32 @Should @KURAL-P2 @B-22
  Senaryo taslağı: KK-32 Nakit ödeme üst sınırı — Nakit sınırı (7 000,00 TL; kesinti oranları 0)
      Diyelim ki 8 000,00 TL'lik teslimat ve <avans> TL avans var
      Eğer ki NAKIT ödeme hazırlanırsa
      O zaman yanıt kodu <kod> olur
      Örnekler:
        | avans   | odenecek | kod                        |
        | 1000.00 | 7000.00  | 201                        |
        | 999.99  | 7000.01  | 409 NAKIT_LIMIT_ASILDI     |

  @KK-33 @Must @KURAL-P3 @B-24
  Senaryo: KK-33 Ödemeyi hazırlayan onaylayamaz — Ödemede dört göz
      Diyelim ki ödemeyi "ayse" hazırlamış
      Eğer ki "ayse" YONETICI rolüyle onaylamak isterse
      O zaman hata kodu "DORT_GOZ_IHLALI" (403) olur
      Ve MUHASEBE rolü onaylayamaz (403); onaysız ödeme gönderilemez (409)

  @KK-34 @Must @KURAL-P1 @KURAL-P5 @B-23
  Senaryo: KK-34 Mükerrer ödeme yok — Aynı teslimata ikinci ödeme
      Diyelim ki teslimat bir ödemede
      Eğer ki aynı teslimat için ikinci ödeme hazırlanmak istenirse
      O zaman 409 ile reddedilir
      Ve ödeme tamamlanınca teslimat "ODENDI" olur, yeniden ödenemez, tamamlanan ödeme iptal edilemez

  @KK-35 @Must @KURAL-P4 @B-35 @B-21
  Senaryo: KK-35 Ödeme iptali teslimatı ve avansı geri bırakır — Hazırlanmış ödemenin iptali
      Diyelim ki 500 TL avans ödemeye ayrılmış
      Eğer ki muhasebe ödemeyi "IBAN yanlış" açıklamasıyla iptal ederse
      O zaman ödeme "IPTAL", teslimat "ONAYLANDI" olur
      Ve yeni ödeme aynı 500,00 TL avansı yeniden mahsup eder

  @KK-36 @Should @KURAL-P3 @KURAL-P4 @B-35
  Senaryo: KK-36 Başarısız banka gönderimi yeniden denenir — Banka reddi
      Diyelim ki ödeme onaylanıp gönderilmiş
      Eğer ki banka sonucu başarısız dönerse
      O zaman ödeme "BASARISIZ", teslimat "ODEMEDE" kalır
      Eğer ki yeniden gönderilip başarılı dönerse
      O zaman ödeme "TAMAMLANDI", teslimat "ODENDI" olur

  @KK-37 @Must @KURAL-P1 @B-23
  Senaryo: KK-37 Ödenecek teslimat yoksa ödeme hazırlanamaz — Boş ödeme
      Diyelim ki üreticinin onaylı teslimatı yok
      Eğer ki ödeme hazırlanmak istenirse
      O zaman hata kodu "ODENECEK_TESLIMAT_YOK" olur

  @KK-38 @Must @KURAL-P1 @B-23
  Senaryo: KK-38 Başka üreticinin teslimatı ödenemez — Yanlış sahiplik
      Diyelim ki teslimat 2 numaralı üreticiye ait
      Eğer ki 1 numaralı üretici için bu teslimatla ödeme hazırlanmak istenirse
      O zaman hata kodu "TESLIMAT_BASKA_URETICININ" olur

  @KK-45 @Should @KURAL-P6 @B-17
  Senaryo: KK-45 Müstahsil makbuzu yalnızca tamamlanan ödeme için — Makbuz
      Diyelim ki ödeme "HAZIRLANDI" durumunda
      Eğer ki makbuz istenirse
      O zaman 409 döner
      Eğer ki ödeme tamamlandıktan sonra makbuz istenirse
      O zaman makbuzda üreticinin TCKN'si, teslimatın fiş numarası ve ödenen tutar bulunur
