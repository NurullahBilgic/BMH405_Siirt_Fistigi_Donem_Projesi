# language: tr
# Kaynak: araclar/kabul_kriteri_verisi.py · Kurallar: 02_Spesifikasyon/05_Is_Kurallari.md

Özellik: Günlük fiyat
  Siirt Fıstığı Alım ve Üretici Ödeme Sistemi — dışarıdan gözlenebilir davranış (HTTP/JSON arayüzü).

  Geçmiş:
    Diyelim ki parametreler 05_Is_Kurallari.md §1'deki varsayılan değerlerde
    Ve tüm zamanlar Europe/Istanbul (+03:00) saatinde

  @KK-18 @Must @KURAL-F2 @B-04
  Senaryo: KK-18 Tartımdan sonraki fiyat değişikliği etkilemez — Tartımdan sonra fiyat artar (slayt 24 örneği)
      Diyelim ki sınıf 1 fiyatı 08:00'den itibaren 450,00 TL
      Ve teslimatın brüt tartımı 09:00'da yapılmış
      Ve 10:00'dan itibaren geçerli 500,00 TL'lik yeni fiyat girilmiş
      Eğer ki kalite sonucu 11:00'de sınıf 1 olarak girilirse
      O zaman teslimatın birim fiyatı 450,00 TL olur
      Ve 10:30'da tartılan yeni teslimatın birim fiyatı 500,00 TL olur

  @KK-19 @Must @KURAL-F2 @B-04
  Senaryo: KK-19 Geçerlilik anı tartım anına eşitse yeni fiyat — Sınırda fiyat
      Diyelim ki fiyat 08:00'den itibaren 450,00 TL, 09:00:00'dan itibaren 455,00 TL
      Eğer ki brüt tartım tam 09:00:00'da yapılırsa
      O zaman birim fiyat 455,00 TL olur

  @KK-20 @Must @KURAL-F3 @B-05
  Senaryo: KK-20 Fiyat yoksa bekler, gelince günün ilk fiyatıyla fiyatlanır — Fiyat girilmeden yapılan tartım
      Diyelim ki 15.09.2026 için hiç fiyat yok
      Ve teslimat 07:00'de tartılıp sınıf 1 olarak sınıflandırılmış
      O zaman teslimat "FIYAT_BEKLIYOR" olur ve tutarı boştur
      Eğer ki yönetici 08:00'den geçerli 440,00 TL fiyat girerse
      O zaman teslimat kendiliğinden "FIYATLANDI" olur ve birim fiyatı 440,00 TL olur
      Ve 12:00'den geçerli 460,00 TL girilse de birim fiyat 440,00 TL kalır
      Ve sınıf 2'ye ait bekleyen teslimat sınıf 1 fiyatıyla fiyatlanmaz

  @KK-21 @Must @KURAL-G1 @KURAL-F2 @B-03
  Senaryo: KK-21 Gece yarısı ve saat dilimi sınırı — Gün sınırı
      Diyelim ki yalnızca 16.09.2026 için 500,00 TL fiyat var
      Eğer ki teslimat 15.09.2026 23:59:59'da tartılırsa
      O zaman teslimat "FIYAT_BEKLIYOR" olur (16'sının fiyatını almaz)
      Ve 15.09 fiyatı 450,00 TL girilince 450,00 TL ile fiyatlanır
      Ve 16.09.2026 00:00:00'da tartılan teslimat 500,00 TL alır
      Ve "2026-09-15T21:00:00Z" (UTC) zamanında tartılan teslimat 16.09 sayılır ve 500,00 TL alır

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
  Senaryo: KK-22b Geriye dönük fiyat sürümü girilemez — Geçmişe fiyat yazmak
      Diyelim ki 15.09 için 10:00'dan geçerli fiyat var
      Eğer ki 09:00'dan geçerli yeni fiyat girilmek istenirse
      O zaman yanıt kodu 409 ve hata kodu "FIYAT_SIRASI_GECERSIZ" olur
      Ve geçerlilik başlangıcı başka güne düşen fiyat 400 ile reddedilir
      Ve son sürümle aynı başlangıç zamanını taşıyan fiyat da "FIYAT_SIRASI_GECERSIZ" ile reddedilir

  @KK-22c @Must @KURAL-F1 @KURAL-F2 @KURAL-Q5 @B-04 @B-15
  Senaryo: KK-22c Tartımdan sonra girilen güncelleme o teslimatı etkilemez — Başlangıç zamanı verilmeden gün içinde fiyat güncellemesi
      Diyelim ki 15.09 07:00'de 1. sınıf için 450,00 TL girilmiş (günün ilk fiyatı, 00:00'dan geçerli)
      Ve teslimat 09:00'da brüt tartılmış
      Eğer ki yönetici 15:00'te başlangıç vermeden 500,00 TL girerse
      O zaman yeni fiyat 15:00'ten geçerli olur ve 16:00'da girilen kaliteyle teslimat 450,00 TL ile fiyatlanır
      Ve 15:30'da "00:00'dan geçerli" ya da "10:00'dan geçerli" diye girilen fiyat "FIYAT_SIRASI_GECERSIZ" ile reddedilir
      Ve 17:00'de "16:00'dan geçerli" diye girilen fiyat da (son sürümden sonra olsa bile giriş anından önce) reddedilir
      Ve kalite yeniden girilse bile teslimatın fiyatı 450,00 TL kalır
