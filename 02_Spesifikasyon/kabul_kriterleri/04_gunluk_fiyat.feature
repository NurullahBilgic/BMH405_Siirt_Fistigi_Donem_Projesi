# language: tr
# Kaynak: araclar/kabul_kriteri_verisi.py · Kurallar: 02_Spesifikasyon/05_Is_Kurallari.md

Özellik: Günlük fiyat
  Siirt Fıstığı Alım ve Üretici Ödeme Sistemi — dışarıdan gözlenebilir davranış (HTTP/JSON arayüzü).

  Geçmiş:
    Diyelim ki parametreler 05_Is_Kurallari.md §1'deki varsayılan değerlerde
    Ve tüm zamanlar Europe/Istanbul (+03:00) saatinde

  # @öneri_eşik: senaryodaki sayı (eşik, oran, sınır) müşteri saatinde henüz teyit edilmedi;
  # değer değişirse yalnızca parametre ve bu senaryonun sayıları güncellenir.

  @KK-18 @Must @KURAL-F2 @B-04
  Senaryo: KK-18 (1/2) Tartımdan sonraki fiyat değişikliği etkilemez — Tartımdan sonra fiyat artar (slayt 24 örneği)
      Diyelim ki sınıf 1 fiyatı 08:00'den itibaren 450,00 TL
      Ve teslimatın brüt tartımı 09:00'da yapılmış
      Ve 10:00'dan itibaren geçerli 500,00 TL'lik yeni fiyat girilmiş
      Eğer ki kalite sonucu 11:00'de sınıf 1 olarak girilirse
      O zaman teslimatın birim fiyatı 450,00 TL olur

  @KK-18 @Must @KURAL-F2 @B-04
  Senaryo: KK-18 (2/2) Tartımdan sonraki fiyat değişikliği etkilemez — Yeni fiyattan sonra tartılan teslimat
      Diyelim ki sınıf 1 fiyatı 08:00'den 450,00 TL, 10:00'dan 500,00 TL
      Ve teslimatın brüt tartımı 10:30'da yapılmış
      Eğer ki kalite sonucu sınıf 1 olarak girilirse
      O zaman teslimatın birim fiyatı 500,00 TL olur

  @KK-19 @Must @KURAL-F2 @B-04
  Senaryo: KK-19 Geçerlilik anı tartım anına eşitse yeni fiyat — Sınırda fiyat
      Diyelim ki fiyat 08:00'den itibaren 450,00 TL, 09:00:00'dan itibaren 455,00 TL
      Eğer ki brüt tartım tam 09:00:00'da yapılırsa
      O zaman birim fiyat 455,00 TL olur

  @KK-20 @Must @KURAL-F3 @B-05
  Senaryo: KK-20 (1/4) Fiyat yoksa bekler, gelince günün ilk fiyatıyla fiyatlanır — Fiyat girilmeden yapılan tartım
      Diyelim ki 15.09.2026 için hiç fiyat yok
      Ve teslimat 07:00'de tartılmış
      Eğer ki kalite sonucu sınıf 1 olarak girilirse
      O zaman teslimat "FIYAT_BEKLIYOR" olur ve tutarı boştur

  @KK-20 @Must @KURAL-F3 @B-05
  Senaryo: KK-20 (2/4) Fiyat yoksa bekler, gelince günün ilk fiyatıyla fiyatlanır — Günün ilk fiyatı gelir
      Diyelim ki 07:00'de tartılan sınıf 1 teslimat "FIYAT_BEKLIYOR"
      Eğer ki yönetici 08:00'den geçerli 440,00 TL fiyat girerse
      O zaman teslimat kendiliğinden "FIYATLANDI" olur ve birim fiyatı 440,00 TL olur

  @KK-20 @Must @KURAL-F3 @B-05
  Senaryo: KK-20 (3/4) Fiyat yoksa bekler, gelince günün ilk fiyatıyla fiyatlanır — Sonraki fiyat sürümü fiyatlanmış teslimatı etkilemez
      Diyelim ki teslimat günün ilk fiyatıyla 440,00 TL'den fiyatlanmış
      Eğer ki yönetici 12:00'den geçerli 460,00 TL girerse
      O zaman teslimatın birim fiyatı 440,00 TL kalır

  @KK-20 @Must @KURAL-F3 @B-05
  Senaryo: KK-20 (4/4) Fiyat yoksa bekler, gelince günün ilk fiyatıyla fiyatlanır — Başka sınıfın fiyatı bekleyeni fiyatlamaz
      Diyelim ki 15.09 için yalnızca sınıf 1 fiyatları var
      Ve bir teslimat 07:30'da tartılmış
      Eğer ki kalitesi sınıf 2 olarak (kapalı %20) girilirse
      O zaman teslimat "FIYAT_BEKLIYOR" kalır

  @KK-21 @Must @KURAL-G1 @KURAL-F2 @B-03
  Senaryo: KK-21 (1/3) Gece yarısı ve saat dilimi sınırı — Gece yarısından önceki tartım ertesi günün fiyatını almaz
      Diyelim ki yalnızca 16.09.2026 için 500,00 TL fiyat var
      Ve teslimat 15.09.2026 23:59:59'da tartılmış
      Eğer ki kalite sonucu sınıf 1 olarak girilirse
      O zaman teslimat "FIYAT_BEKLIYOR" olur (16'sının fiyatını almaz)

  @KK-21 @Must @KURAL-G1 @KURAL-F2 @B-03
  Senaryo: KK-21 (2/3) Gece yarısı ve saat dilimi sınırı — Günün fiyatı sonradan gelir
      Diyelim ki 15.09.2026 23:59:59'da tartılan teslimat "FIYAT_BEKLIYOR"
      Eğer ki 15.09 için 450,00 TL fiyat girilirse
      O zaman teslimat 450,00 TL ile fiyatlanır

  @KK-21 @Must @KURAL-G1 @KURAL-F2 @B-03
  Senaryo taslağı: KK-21 (3/3) Gece yarısı ve saat dilimi sınırı — Tartım anının hangi güne düştüğü
      Diyelim ki 15.09 için 450,00 TL, 16.09 için 500,00 TL fiyat var
      Ve teslimat <zaman> zamanında tartılmış
      Eğer ki kalite sonucu sınıf 1 olarak girilirse
      O zaman birim fiyat <fiyat> TL olur

      Örnekler:
        | zaman                                    | fiyat  |
        | 2026-09-16T00:00:00+03:00                | 500,00 |
        | 2026-09-15T21:00:00Z (UTC = 16.09 00:00) | 500,00 |
        | 2026-09-15T23:30:00 (saat dilimi yok)    | 450,00 |

  @KK-22 @Must @KURAL-F1 @B-15
  Senaryo taslağı: KK-22 Fiyat girişi doğrulaması — Fiyat doğrulama
      Eğer ki yönetici sınıf "<sinif>" için "<fiyat>" fiyat girerse
      O zaman yanıt kodu <kod> olur
      Örnekler:
        | fiyat | sinif | kod |
        | 0     | 1     | 400 |
        | -1    | 1     | 400 |
        | 450   | 4     | 400 |
        | x     | 1     | 400 |
        | 0.01  | 3     | 201 |

  @KK-22b @Should @KURAL-F1 @B-15 @B-04
  Senaryo taslağı: KK-22b Geriye dönük fiyat sürümü girilemez — Sırası bozuk fiyat sürümü
      Diyelim ki 15.09 için 10:00'dan geçerli fiyat var
      Eğer ki geçerlilik başlangıcı <başlangıç> olan yeni fiyat girilmek istenirse
      O zaman yanıt kodu <kod> ve hata kodu <hata> olur

      Örnekler:
        | başlangıç                        | kod | hata                  |
        | 15.09 09:00 (son sürümden önce)  | 409 | FIYAT_SIRASI_GECERSIZ |
        | 15.09 10:00 (son sürümle aynı)   | 409 | FIYAT_SIRASI_GECERSIZ |
        | 16.09 09:00 (başka gün)          | 400 | GECERSIZ_FIYAT        |

  @KK-22c @Must @KURAL-F1 @KURAL-F2 @KURAL-Q5 @B-04 @B-15
  Senaryo: KK-22c (1/3) Tartımdan sonra girilen güncelleme o teslimatı etkilemez — Başlangıç zamanı verilmeden gün içinde fiyat güncellemesi
      Diyelim ki 15.09 07:00'de 1. sınıf için 450,00 TL girilmiş (günün ilk fiyatı, 00:00'dan geçerli)
      Ve teslimat 09:00'da brüt tartılmış
      Ve yönetici 15:00'te başlangıç vermeden 500,00 TL girmiş (15:00'ten geçerli)
      Eğer ki kalite 16:00'da girilirse
      O zaman teslimat 450,00 TL ile fiyatlanır

  @KK-22c @Must @KURAL-F1 @KURAL-F2 @KURAL-Q5 @B-04 @B-15
  Senaryo taslağı: KK-22c (2/3) Tartımdan sonra girilen güncelleme o teslimatı etkilemez — Geriye dönük fiyat sürümü
      Diyelim ki 15.09'un son fiyat sürümü 15:00'ten geçerli
      Eğer ki <giriş> anında <başlangıç>'dan geçerli yeni fiyat girilmek istenirse
      O zaman hata kodu "FIYAT_SIRASI_GECERSIZ" olur

      Örnekler:
        | giriş | başlangıç | neden                                         |
        | 15:30 | 00:00     | son sürümden önce                             |
        | 15:30 | 10:00     | son sürümden önce                             |
        | 17:00 | 16:00     | son sürümden sonra ama giriş anından önce     |

  @KK-22c @Must @KURAL-F1 @KURAL-F2 @KURAL-Q5 @B-04 @B-15
  Senaryo: KK-22c (3/3) Tartımdan sonra girilen güncelleme o teslimatı etkilemez — Kalitenin yeniden girilmesi fiyatı değiştirmez
      Diyelim ki teslimat 450,00 TL ile fiyatlanmış ve günün son fiyatı 500,00 TL (15:00'ten)
      Eğer ki kalite 17:00'de yeniden girilirse
      O zaman teslimatın fiyatı 450,00 TL kalır
