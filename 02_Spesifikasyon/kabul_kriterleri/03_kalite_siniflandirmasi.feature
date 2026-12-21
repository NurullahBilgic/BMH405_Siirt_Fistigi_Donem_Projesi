# language: tr
# Kaynak: araclar/kabul_kriteri_verisi.py · Kurallar: 02_Spesifikasyon/05_Is_Kurallari.md

Özellik: Kalite sınıflandırması
  Siirt Fıstığı Alım ve Üretici Ödeme Sistemi — dışarıdan gözlenebilir davranış (HTTP/JSON arayüzü).

  Geçmiş:
    Diyelim ki parametreler 05_Is_Kurallari.md §1'deki varsayılan değerlerde
    Ve tüm zamanlar Europe/Istanbul (+03:00) saatinde

  # @öneri_eşik: senaryodaki sayı (eşik, oran, sınır) müşteri saatinde henüz teyit edilmedi;
  # değer değişirse yalnızca parametre ve bu senaryonun sayıları güncellenir.

  @KK-12 @Must @KURAL-Q3 @KURAL-Q2 @B-11 @B-12 @öneri_eşik
  Senaryo taslağı: KK-12 Sınıf sınırları (kapalı tane oranı) — Sınıf sınırları
      Diyelim ki net 1 000,0 kg'lık tartılmış bir teslimat var
      Eğer ki kapalı oranı %<kapali> (nem %6, yabancı madde %0) girilirse
      O zaman sınıf "<sinif>" olur
      Örnekler:
        | kapali | sinif |
        | 0      | 1     |
        | 10.0   | 1     |
        | 10.1   | 2     |
        | 25.0   | 2     |
        | 25.1   | 3     |
        | 50.0   | 3     |
        | 50.1   | RED   |

  @KK-13 @Must @KURAL-Q2 @B-10 @öneri_eşik
  Senaryo taslağı: KK-13 Red eşikleri (eşiğin kendisi kabul) — Red eşikleri
      Diyelim ki net 1 000,0 kg'lık tartılmış bir teslimat var
      Eğer ki nem %<nem>, yabancı madde %<ym>, aflatoksin şüphesi <afl> girilirse
      O zaman teslimatın sınıfı <sinif> olur

      Örnekler:
        | nem  | ym   | afl   | sinif           |
        | 12.0 | 0    | hayır | RED değil       |
        | 12.1 | 0    | hayır | RED (REDDEDILDI) |
        | 6    | 10.0 | hayır | RED değil       |
        | 6    | 10.1 | hayır | RED (REDDEDILDI) |
        | 6    | 0    | evet  | RED (REDDEDILDI) |

  @KK-14 @Must @KURAL-Q4 @B-09 @öneri_eşik
  Senaryo: KK-14 Fire kesintisi hesabı — Nem ve yabancı madde kesintisi
      Diyelim ki net 1 000,0 kg
      Eğer ki nem %8,5, yabancı madde %1,5, kapalı %5 girilirse
      O zaman kesinti oranı %3,0 olur
      Ve fire 30,0 kg, ödemeye esas ağırlık 970,0 kg olur
      # kesinti oranı = yabancı madde 1,5 + (nem 8,5 − tolerans 7,0)

  @KK-15 @Must @KURAL-Q4 @B-09 @öneri_eşik
  Senaryo taslağı: KK-15 Nem toleransı sınırı — Nem toleransı (%7,0)
      Diyelim ki net 1 000,0 kg ve yabancı madde %0
      Eğer ki nem %<nem> girilirse
      O zaman ödemeye esas ağırlık <esas> kg olur
      Örnekler:
        | nem | esas   |
        | 6.9 | 1000.0 |
        | 7.0 | 1000.0 |
        | 7.1 | 999.0  |

  @KK-16 @Must @KURAL-Q1 @B-12
  Senaryo taslağı: KK-16 Geçersiz kalite değerleri reddedilir — Aralık dışı ölçüm
      Eğer ki <alan> değeri "<deger>" girilirse
      O zaman yanıt kodu 400 ve hata kodu "GECERSIZ_KALITE" olur
      Ve teslimat "TARTILDI" durumunda kalır
      Örnekler:
        | alan          | deger |
        | nem           | 100.1 |
        | yabanci_madde | -1    |
        | kapali_oran   | abc   |

  @KK-17 @Must @KURAL-Q2 @KURAL-O1 @B-10 @B-14 @öneri_eşik
  Senaryo: KK-17 (1/3) Reddedilen teslimat onaylanamaz, stok/ödeme oluşmaz — Reddedilen teslimat onaylanamaz
      Diyelim ki teslimat aflatoksin şüphesiyle "REDDEDILDI" olmuş
      Eğer ki yönetici teslimatı onaylamak isterse
      O zaman hata kodu "DURUM_GECERSIZ" olur
      Ve depo stoku 0 kalır

  @KK-17 @Must @KURAL-Q2 @KURAL-O1 @B-10 @B-14 @öneri_eşik
  Senaryo: KK-17 (2/3) Reddedilen teslimat onaylanamaz, stok/ödeme oluşmaz — Reddedilen teslimat ödenmez
      Diyelim ki üreticinin tek teslimatı "REDDEDILDI" olmuş
      Eğer ki muhasebe bu üretici için ödeme hazırlamak isterse
      O zaman hata kodu "ODENECEK_TESLIMAT_YOK" olur

  @KK-17 @Must @KURAL-Q2 @KURAL-O1 @B-10 @B-14 @öneri_eşik
  Senaryo: KK-17 (3/3) Reddedilen teslimat onaylanamaz, stok/ödeme oluşmaz — Reddedilen teslimat son durumdur
      Diyelim ki teslimat "REDDEDILDI" olmuş
      Eğer ki kalite uzmanı yeniden kalite girmek isterse
      O zaman hata kodu "DURUM_GECERSIZ" olur
