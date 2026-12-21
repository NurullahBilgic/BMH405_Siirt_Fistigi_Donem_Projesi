# language: tr
# Kaynak: araclar/kabul_kriteri_verisi.py · Kurallar: 02_Spesifikasyon/05_Is_Kurallari.md

Özellik: Kalite sınıflandırması
  Siirt Fıstığı Alım ve Üretici Ödeme Sistemi — dışarıdan gözlenebilir davranış (HTTP/JSON arayüzü).

  Geçmiş:
    Diyelim ki parametreler 05_Is_Kurallari.md §1'deki varsayılan değerlerde
    Ve tüm zamanlar Europe/Istanbul (+03:00) saatinde

  @KK-12 @Must @KURAL-Q3 @KURAL-Q2 @B-11 @B-12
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

  @KK-13 @Must @KURAL-Q2 @B-10
  Senaryo taslağı: KK-13 Red eşikleri (eşiğin kendisi kabul) — Red eşikleri
      Eğer ki nem %<nem>, yabancı madde %<ym>, aflatoksin şüphesi <afl> girilirse
      O zaman teslimat <sonuc> olur
      Örnekler:
        | nem  | ym   | afl   | sonuc       |
        | 12.0 | 0    | hayır | kabul       |
        | 12.1 | 0    | hayır | REDDEDILDI  |
        | 6    | 10.0 | hayır | kabul       |
        | 6    | 10.1 | hayır | REDDEDILDI  |
        | 6    | 0    | evet  | REDDEDILDI  |

  @KK-14 @Must @KURAL-Q4 @B-09
  Senaryo: KK-14 Fire kesintisi hesabı — Nem ve yabancı madde kesintisi
      Diyelim ki net 1 000,0 kg
      Eğer ki nem %8,5, yabancı madde %1,5, kapalı %5 girilirse
      O zaman kesinti oranı %3,0 olur          # 1,5 + (8,5 − 7,0)
      Ve fire 30,0 kg, ödemeye esas ağırlık 970,0 kg olur

  @KK-15 @Must @KURAL-Q4 @B-09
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

  @KK-17 @Must @KURAL-Q2 @KURAL-O1 @B-10 @B-14
  Senaryo: KK-17 Reddedilen teslimat onaylanamaz, stok/ödeme oluşmaz — Aflatoksin şüphesi
      Diyelim ki teslimat aflatoksin şüphesiyle "REDDEDILDI" olmuş
      Eğer ki yönetici teslimatı onaylamak isterse
      O zaman hata kodu "DURUM_GECERSIZ" olur
      Ve depo stoku 0 kalır
      Ve bu üretici için ödeme hazırlanmak istenirse hata kodu "ODENECEK_TESLIMAT_YOK" olur
      Ve teslimata yeniden kalite girilemez
