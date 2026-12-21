# language: tr
# Kaynak: araclar/kabul_kriteri_verisi.py · Kurallar: 02_Spesifikasyon/05_Is_Kurallari.md

Özellik: Avans, kesintiler ve ödeme
  Siirt Fıstığı Alım ve Üretici Ödeme Sistemi — dışarıdan gözlenebilir davranış (HTTP/JSON arayüzü).

  Geçmiş:
    Diyelim ki parametreler 05_Is_Kurallari.md §1'deki varsayılan değerlerde
    Ve tüm zamanlar Europe/Istanbul (+03:00) saatinde

  # @öneri_eşik: senaryodaki sayı (eşik, oran, sınır) müşteri saatinde henüz teyit edilmedi;
  # değer değişirse yalnızca parametre ve bu senaryonun sayıları güncellenir.

  @KK-28 @Must @KURAL-F4 @KURAL-D1 @KURAL-D2 @B-17 @B-18 @B-19 @öneri_eşik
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
  Senaryo: KK-30 (1/3) Ödenecek asla negatif olmaz; kalan avans devreder — Hak edişin tamamı avansa gider
      Diyelim ki KK-29'daki üreticinin açık avansı hak edişinden büyük
      Eğer ki ödeme hazırlanırsa
      O zaman ödenecek tutar 0,00 TL ve yöntem "MAHSUP" olur

  @KK-30 @Must @KURAL-A2 @KURAL-D2 @KURAL-P2 @B-21
  Senaryo: KK-30 (2/3) Ödenecek asla negatif olmaz; kalan avans devreder — Kalan avans borcu ekstrede görünür
      Diyelim ki MAHSUP ödemesi tamamlanmış
      Eğer ki üreticinin ekstresi istenirse
      O zaman kalan avans borcu 1 220,00 TL görünür

  @KK-30 @Must @KURAL-A2 @KURAL-D2 @KURAL-P2 @B-21
  Senaryo: KK-30 (3/3) Ödenecek asla negatif olmaz; kalan avans devreder — Kalan avans sonraki ödemede mahsup edilir
      Diyelim ki üreticinin 1 220,00 TL kalan avans borcu var
      Eğer ki yeni 10 000,00 TL'lik teslimat için ödeme hazırlanırsa
      O zaman 1 220,00 TL mahsup edilir ve ödenecek 8 560,00 TL olur

  @KK-31 @Must @KURAL-P2 @B-22 @öneri_eşik
  Senaryo: KK-31 Havale için IBAN gerekir — IBAN'sız üretici
      Diyelim ki üreticinin IBAN'ı yok ve onaylı teslimatı var
      Eğer ki HAVALE ödemesi hazırlanmak istenirse
      O zaman hata kodu "IBAN_YOK" olur ve teslimat "ONAYLANDI" kalır

  @KK-32 @Should @KURAL-P2 @B-22 @öneri_eşik
  Senaryo taslağı: KK-32 Nakit ödeme üst sınırı — Nakit sınırı (7 000,00 TL; kesinti oranları 0)
      Diyelim ki 8 000,00 TL'lik teslimat ve <avans> TL avans var
      Eğer ki NAKIT ödeme hazırlanırsa
      O zaman yanıt kodu <kod> olur
      Örnekler:
        | avans   | odenecek | kod                        |
        | 1000.00 | 7000.00  | 201                        |
        | 999.99  | 7000.01  | 409 NAKIT_LIMIT_ASILDI     |

  @KK-33 @Must @KURAL-P3 @B-24
  Senaryo: KK-33 (1/2) Ödemeyi hazırlayan onaylayamaz — Ödemede dört göz
      Diyelim ki ödemeyi "ayse" hazırlamış
      Eğer ki "ayse" YONETICI rolüyle onaylamak isterse
      O zaman hata kodu "DORT_GOZ_IHLALI" (403) olur

  @KK-33 @Must @KURAL-P3 @B-24
  Senaryo taslağı: KK-33 (2/2) Ödemeyi hazırlayan onaylayamaz — Onaylanmamış ödemede yapılamayanlar
      Diyelim ki ödeme "HAZIRLANDI" durumunda
      Eğer ki MUHASEBE rolü ödemeyi <işlem> isterse
      O zaman yanıt kodu <kod> olur

      Örnekler:
        | işlem          | kod | neden                     |
        | onaylamak      | 403 | onay yetkisi yöneticinin  |
        | bankaya göndermek | 409 | onaysız ödeme gönderilemez |

  @KK-34 @Must @KURAL-P1 @KURAL-P5 @B-23
  Senaryo: KK-34 (1/3) Mükerrer ödeme yok — Aynı teslimata ikinci ödeme
      Diyelim ki teslimat bir ödemede
      Eğer ki aynı teslimat için ikinci ödeme hazırlanmak istenirse
      O zaman 409 ile reddedilir

  @KK-34 @Must @KURAL-P1 @KURAL-P5 @B-23
  Senaryo: KK-34 (2/3) Mükerrer ödeme yok — Ödenen teslimat yeniden ödenemez
      Diyelim ki teslimatın ödemesi tamamlanmış ve teslimat "ODENDI"
      Eğer ki aynı teslimat için yeniden ödeme hazırlanmak istenirse
      O zaman yanıt kodu 409 ve hata kodu "DURUM_GECERSIZ" olur

  @KK-34 @Must @KURAL-P1 @KURAL-P5 @B-23
  Senaryo: KK-34 (3/3) Mükerrer ödeme yok — Tamamlanan ödeme iptal edilemez
      Diyelim ki ödeme "TAMAMLANDI"
      Eğer ki ödeme iptal edilmek istenirse
      O zaman hata kodu "DURUM_GECERSIZ" olur

  @KK-35 @Must @KURAL-P4 @B-35 @B-21
  Senaryo: KK-35 (1/2) Ödeme iptali teslimatı ve avansı geri bırakır — Hazırlanmış ödemenin iptali
      Diyelim ki 500 TL avans ödemeye ayrılmış
      Eğer ki muhasebe ödemeyi "IBAN yanlış" açıklamasıyla iptal ederse
      O zaman ödeme "IPTAL", teslimat "ONAYLANDI" olur

  @KK-35 @Must @KURAL-P4 @B-35 @B-21
  Senaryo: KK-35 (2/2) Ödeme iptali teslimatı ve avansı geri bırakır — Serbest kalan avans yeniden kullanılır
      Diyelim ki 500 TL avansın ayrıldığı ödeme iptal edilmiş
      Eğer ki muhasebe aynı üretici için yeni ödeme hazırlarsa
      O zaman yeni ödeme aynı avanstan 500,00 TL mahsup eder

  @KK-36 @Should @KURAL-P3 @KURAL-P4 @B-35
  Senaryo: KK-36 (1/2) Başarısız banka gönderimi yeniden denenir — Banka reddi
      Diyelim ki ödeme onaylanıp gönderilmiş
      Eğer ki banka sonucu başarısız dönerse
      O zaman ödeme "BASARISIZ", teslimat "ODEMEDE" kalır

  @KK-36 @Should @KURAL-P3 @KURAL-P4 @B-35
  Senaryo: KK-36 (2/2) Başarısız banka gönderimi yeniden denenir — Yeniden deneme
      Diyelim ki ödeme "BASARISIZ" durumunda ve yeniden gönderilmiş
      Eğer ki banka sonucu başarılı dönerse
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

  @KK-45 @Should @KURAL-P6 @B-17 @öneri_eşik
  Senaryo: KK-45 (1/2) Müstahsil makbuzu yalnızca tamamlanan ödeme için — Tamamlanmamış ödemenin makbuzu
      Diyelim ki ödeme "HAZIRLANDI" durumunda
      Eğer ki makbuz istenirse
      O zaman yanıt kodu 409 olur

  @KK-45 @Should @KURAL-P6 @B-17 @öneri_eşik
  Senaryo: KK-45 (2/2) Müstahsil makbuzu yalnızca tamamlanan ödeme için — Tamamlanan ödemenin makbuzu
      Diyelim ki ödeme "TAMAMLANDI" durumunda
      Eğer ki makbuz istenirse
      O zaman makbuzda üreticinin TCKN'si, teslimatın fiş numarası ve ödenen tutar bulunur
