# language: tr
# Kaynak: araclar/kabul_kriteri_verisi.py · Kurallar: 02_Spesifikasyon/05_Is_Kurallari.md

Özellik: Durum makineleri, değişmezler ve kalite senaryosu
  Siirt Fıstığı Alım ve Üretici Ödeme Sistemi — dışarıdan gözlenebilir davranış (HTTP/JSON arayüzü).

  Geçmiş:
    Diyelim ki parametreler 05_Is_Kurallari.md §1'deki varsayılan değerlerde
    Ve tüm zamanlar Europe/Istanbul (+03:00) saatinde

  # @öneri_eşik: senaryodaki sayı (eşik, oran, sınır) müşteri saatinde henüz teyit edilmedi;
  # değer değişirse yalnızca parametre ve bu senaryonun sayıları güncellenir.

  @KK-49 @Must @KURAL-K5 @KURAL-Q5 @KURAL-I1 @B-08 @B-13
  Senaryo taslağı: KK-49 Teslimat durum makinesinde geçersiz geçişler — Geçersiz geçiş (09_Durum_Makineleri.md)
      Diyelim ki teslimat "<durum>" durumunda
      Eğer ki "<olay>" olayı gönderilirse
      O zaman hata kodu "DURUM_GECERSIZ" olur
      Örnekler:
        | durum         | olay              |
        | ACIK          | dara_tartim       |
        | ACIK          | kalite            |
        | ACIK          | onay              |
        | BRUT_TARTILDI | brut_tartim       |
        | ONAYLANDI     | kalite            |
        | ONAYLANDI     | onay              |
        | REDDEDILDI    | onay              |
        | IPTAL         | iptal             |
        | IPTAL         | brut_tartim       |

  @KK-50 @Must @KURAL-P3 @KURAL-P4 @B-35
  Senaryo taslağı: KK-50 Ödeme durum makinesinde geçersiz geçişler — Ödeme geçersiz geçiş
      Diyelim ki ödeme "<durum>" durumunda
      Eğer ki "<olay>" yapılırsa
      O zaman <sonuc> döner
      Örnekler:
        | durum      | olay   | sonuc                 |
        | HAZIRLANDI | gonder | DURUM_GECERSIZ        |
        | HAZIRLANDI | sonuc  | DURUM_GECERSIZ        |
        | HAZIRLANDI | makbuz | 409                   |
        | GONDERILDI | iptal  | DURUM_GECERSIZ        |
        | TAMAMLANDI | onay   | DURUM_GECERSIZ        |

  @KK-51 @Must @KURAL-K3 @KURAL-Q4 @KURAL-F4 @KURAL-D2 @KURAL-A2 @KURAL-S3 @B-16 @B-21 @B-26
  Senaryo taslağı: KK-51 Değişmezler her rastgele girdide korunur (özellik tabanlı; alt durumlar KK-51a–d) — Değişmezler (her biri en az 40 rastgele örnek)
      Diyelim ki <girdi> rastgele üretilmiş
      Eğer ki bu girdilerle akış çalıştırılırsa
      O zaman <değişmez> her örnekte sağlanır

      Örnekler:
        | girdi                                          | değişmez                                                        |
        | brüt, dara, çuval, nem, yabancı madde, kapalı  | net = brüt − dara − çuval × 0,5; fire ≥ 0; fire + esas = net    |
        | teslimat tutarları ve avanslar                 | brüt = kesintiler + mahsup + ödenecek; ödenecek ≥ 0              |
        | stok giriş ve çıkış dizisi                     | stok hiçbir an negatif olmaz                                     |
        | aynı teslimatın iki yabancı madde değeri       | yabancı madde artınca ödemeye esas ağırlık artmaz (monotonluk)   |

  @KK-52 @Should @KS-01 @B-30
  Senaryo: KK-52 KS-01 Kantar yanıt süresi — Hasat yoğunluğu (kalite senaryosu KS-01)
      Diyelim ki hasat döneminde art arda 100 araç tartılıyor
      Eğer ki her biri için brüt tartım gönderilirse
      O zaman isteklerin %95'i 500 ms'den kısa sürede yanıtlanır

  @KK-54 @Must @KS-05 @KURAL-G4 @KURAL-G3 @B-25
  Senaryo: KK-54 (1/2) KS-05 Yeniden başlatınca veri korunur — Sunucu kapanıp açılır (kalite senaryosu KS-05)
      Diyelim ki bir üretici, 1 000 TL avans, 450,00 TL fiyat ve onaylı bir teslimat kaydedilmiş
      Eğer ki sunucu kapatılıp yeniden başlatılırsa
      O zaman teslimat "ONAYLANDI" ve tutarı "436500.00" olarak görünür
      Ve stok ve teslimat geçmişi kapanıştan önceki ile aynıdır

  @KK-54 @Must @KS-05 @KURAL-G4 @KURAL-G3 @B-25
  Senaryo: KK-54 (2/2) KS-05 Yeniden başlatınca veri korunur — Yeniden başlatmadan sonra yeni kayıtlar
      Diyelim ki sunucu, onaylı bir teslimat ve 1 000 TL açık avansla yeniden başlatılmış
      Eğer ki aynı üreticinin yeni bir teslimatı onaylanıp ödeme hazırlanırsa
      O zaman yeni fiş numarası eskisiyle çakışmaz ve ödemede 1 000,00 TL avans mahsup edilir

  @KK-55 @Should @KS-10 @KURAL-S3 @B-26
  Senaryo: KK-55 KS-10 Eşzamanlı stok çıkışı tutarlı kalır — Aynı anda 20 çıkış isteği (kalite senaryosu KS-10)
      Diyelim ki sınıf 1 stoku 1 000,0 kg
      Eğer ki 20 istek aynı anda 100'er kg çıkış yapmaya çalışırsa
      O zaman tam 10 istek 200, 10 istek 409 "YETERSIZ_STOK" alır
      Ve sınıf 1 stoku 0,0 kg olur
