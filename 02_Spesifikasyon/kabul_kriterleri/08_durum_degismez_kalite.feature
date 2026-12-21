# language: tr
# Kaynak: araclar/kabul_kriteri_verisi.py · Kurallar: 02_Spesifikasyon/05_Is_Kurallari.md

Özellik: Durum makineleri, değişmezler ve kalite senaryosu
  Siirt Fıstığı Alım ve Üretici Ödeme Sistemi — dışarıdan gözlenebilir davranış (HTTP/JSON arayüzü).

  Geçmiş:
    Diyelim ki parametreler 05_Is_Kurallari.md §1'deki varsayılan değerlerde
    Ve tüm zamanlar Europe/Istanbul (+03:00) saatinde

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
  Senaryo: KK-51 Değişmezler her rastgele girdide korunur (özellik tabanlı; alt durumlar KK-51a–d) — Özellikler (hypothesis; her biri 40 rastgele örnek)
      O zaman her tartımda net = brüt − dara − çuval × 0,5 (0,1 kg'a yuvarlı)
      Ve kabul edilen her teslimatta fire ≥ 0 ve fire + ödemeye esas = net ve tutar = esas × fiyat
      Ve her ödemede brüt = kesintiler + mahsup + ödenecek, ödenecek ≥ 0, mahsup ≤ toplam avans
      Ve hiçbir giriş/çıkış dizisinde stok negatif olmaz
      Ve yabancı madde artarsa ödemeye esas ağırlık artmaz (monotonluk)

  @KK-52 @Should @KS-01 @B-30
  Senaryo: KK-52 KS-01 Kantar yanıt süresi — Hasat yoğunluğu (kalite senaryosu KS-01)
      Diyelim ki hasat döneminde art arda 100 araç tartılıyor
      Eğer ki her biri için brüt tartım gönderilirse
      O zaman isteklerin %95'i 500 ms'den kısa sürede yanıtlanır

  @KK-54 @Must @KS-05 @KURAL-G4 @KURAL-G3 @B-25
  Senaryo: KK-54 KS-05 Yeniden başlatınca veri korunur — Sunucu kapanıp açılır (kalite senaryosu KS-05)
      Diyelim ki sistem test modu kapalı ve bir veri dosyasıyla çalışıyor
      Ve bir üretici, 1 000 TL avans, 450,00 TL fiyat ve onaylı bir teslimat kaydedilmiş
      Eğer ki sistem kapatılıp aynı veri dosyasıyla yeniden başlatılırsa
      O zaman teslimat "ONAYLANDI" ve tutarı "436500.00" olarak görünür
      Ve stok ve denetim izi kapanıştan önceki ile aynıdır
      Ve yeni fiş numarası eskisiyle çakışmaz ve avans yeni ödemede mahsup edilir
      Ve diskte yarım kalmış geçici dosya bulunmaz

  @KK-55 @Should @KS-10 @KURAL-S3 @B-26
  Senaryo: KK-55 KS-10 Eşzamanlı stok çıkışı tutarlı kalır — Aynı anda 20 çıkış isteği (kalite senaryosu KS-10)
      Diyelim ki sınıf 1 stoku 1 000,0 kg
      Eğer ki 20 istek aynı anda 100'er kg çıkış yapmaya çalışırsa
      O zaman tam 10 istek 200, 10 istek 409 "YETERSIZ_STOK" alır
      Ve sınıf 1 stoku 0 olur, hiçbir an negatif olmaz
