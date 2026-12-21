# language: tr
# Kaynak: araclar/kabul_kriteri_verisi.py · Kurallar: 02_Spesifikasyon/05_Is_Kurallari.md

Özellik: Kantar tartımı
  Siirt Fıstığı Alım ve Üretici Ödeme Sistemi — dışarıdan gözlenebilir davranış (HTTP/JSON arayüzü).

  Geçmiş:
    Diyelim ki parametreler 05_Is_Kurallari.md §1'deki varsayılan değerlerde
    Ve tüm zamanlar Europe/Istanbul (+03:00) saatinde

  # @öneri_eşik: senaryodaki sayı (eşik, oran, sınır) müşteri saatinde henüz teyit edilmedi;
  # değer değişirse yalnızca parametre ve bu senaryonun sayıları güncellenir.

  @KK-06 @Must @KURAL-K3 @B-07 @öneri_eşik
  Senaryo: KK-06 Net ağırlık çuval darası düşülerek hesaplanır — Çuvallı teslimat
      Diyelim ki brüt tartım 12 500 kg
      Eğer ki dara 8 000 kg ve çuval adedi 60 olarak girilirse
      O zaman net ağırlık 4 470,0 kg olur        # 12 500 − 8 000 − 60 × 0,5
      Ve teslimat durumu "TARTILDI" olur

  @KK-07 @Must @KURAL-K2 @KURAL-K3 @B-06 @öneri_eşik
  Senaryo taslağı: KK-07 Tartım sınır değerleri — Dara tartımı sınırları (brüt 10 000 kg)
      Diyelim ki teslimatın brüt tartımı 10 000 kg
      Eğer ki dara <dara> kg ve çuval adedi <cuval> girilirse
      O zaman yanıt kodu <kod> olur ve teslimat <durum> durumunda olur

      Örnekler:
        | dara   | cuval | kod | durum         | açıklama                  |
        | 9999   | 0     | 200 | TARTILDI      | net 1,0 kg = asgari       |
        | 9999.1 | 0     | 400 | BRUT_TARTILDI | net 0,9 kg                |
        | 10000  | 0     | 400 | BRUT_TARTILDI | dara = brüt               |
        | 10001  | 0     | 400 | BRUT_TARTILDI | dara > brüt               |
        | 0      | 0     | 400 | BRUT_TARTILDI | dara 0                    |
        | 9000   | 2000  | 400 | BRUT_TARTILDI | çuval darası neti eksiltir|
        | 9000   | -1    | 400 | BRUT_TARTILDI | negatif çuval             |
      # 400 satırlarında hata kodu: GECERSIZ_TARTIM

  @KK-08 @Must @KURAL-K2 @B-06 @öneri_eşik
  Senaryo taslağı: KK-08 Kantar kapasitesi (brüt) — Brüt tartım sınırı
      Eğer ki brüt <brut> kg girilirse
      O zaman yanıt kodu <kod> olur
      Örnekler:
        | brut    | kod |
        | 60000   | 200 |
        | 60000.1 | 400 |
        | 0       | 400 |
        | -5      | 400 |

  @KK-08b @Must @KURAL-K2 @B-06 @öneri_eşik
  Senaryo: KK-08b Tam kapasitedeki tartımın neti hesaplanır — Azami brütle dara tartımı
      Diyelim ki brüt tartım 60 000 kg
      Eğer ki dara 20 000 kg girilirse
      O zaman teslimat "TARTILDI" olur ve net 40 000,0 kg olur

  @KK-09 @Must @KURAL-K1 @KURAL-F2 @B-02 @B-04
  Senaryo: KK-09 (1/2) Aynı gün iki teslimat: ayrı fiş, ayrı fiyat — Aynı gün ikinci teslimat ayrı fiş alır (slayt 24 örneği)
      Diyelim ki üreticinin 15.09.2026 09:00'da tartılmış bir teslimatı var
      Eğer ki aynı üretici 14:00'te ikinci teslimatı tartıya getirirse
      O zaman ikinci teslimatın fiş numarası birincininkinden farklıdır

  @KK-09 @Must @KURAL-K1 @KURAL-F2 @B-02 @B-04
  Senaryo taslağı: KK-09 (2/2) Aynı gün iki teslimat: ayrı fiş, ayrı fiyat — Her teslimat kendi tartım anının fiyatını alır
      Diyelim ki 15.09.2026 için sınıf 1 fiyatı 08:00'den itibaren 450,00 TL, 13:00'ten itibaren 470,00 TL
      Ve üretici 09:00'da ve 14:00'te net 1 000,0 kg'lık iki teslimat yapmış
      Eğer ki <tartım> tartılan teslimata sınıf 1 kalite sonucu girilirse
      O zaman birim fiyat <fiyat> TL, tutar <tutar> TL olur

      Örnekler:
        | tartım | fiyat  | tutar       |
        | 09:00  | 450,00 | 450 000,00  |
        | 14:00  | 470,00 | 470 000,00  |

  @KK-10 @Should @KURAL-K4 @B-03
  Senaryo: KK-10 Dara zamanı brüt zamanından önce olamaz — Saat geri gitmiş dara
      Diyelim ki brüt tartım 09:00:00'da yapılmış
      Eğer ki dara tartımı 08:59:59 zamanıyla gönderilirse
      O zaman yanıt kodu 400 ve hata kodu "GECERSIZ_TARTIM" olur

  @KK-11 @Must @KURAL-K2 @KURAL-K5 @B-08
  Senaryo: KK-11 (1/2) Tartım sırası ve tek seferlik brüt — Brütten önce dara
      Diyelim ki açık bir teslimat var
      Eğer ki brütten önce dara tartımı gönderilirse
      O zaman hata kodu "DURUM_GECERSIZ" (409) olur

  @KK-11 @Must @KURAL-K2 @KURAL-K5 @B-08
  Senaryo: KK-11 (2/2) Tartım sırası ve tek seferlik brüt — Brüt ikinci kez gönderilir
      Diyelim ki teslimatın brüt tartımı 5 000 kg olarak girilmiş
      Eğer ki brüt 6 000 kg olarak yeniden gönderilirse
      O zaman hata kodu "DURUM_GECERSIZ" olur
      Ve brüt 5 000 kg kalır
