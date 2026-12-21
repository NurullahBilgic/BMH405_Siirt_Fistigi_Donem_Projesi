# language: tr
# Kaynak: araclar/kabul_kriteri_verisi.py · Kurallar: 02_Spesifikasyon/05_Is_Kurallari.md

Özellik: Onay, depo stoku ve iptal
  Siirt Fıstığı Alım ve Üretici Ödeme Sistemi — dışarıdan gözlenebilir davranış (HTTP/JSON arayüzü).

  Geçmiş:
    Diyelim ki parametreler 05_Is_Kurallari.md §1'deki varsayılan değerlerde
    Ve tüm zamanlar Europe/Istanbul (+03:00) saatinde

  @KK-23 @Must @KURAL-O1 @KURAL-S1 @B-26 @B-33
  Senaryo: KK-23 Onay, ödemeye esas ağırlığı sınıf stokuna ekler — Stok girişi
      Diyelim ki sınıf 1 (fire sonrası 970,0 kg) ve sınıf 2 (1 000,0 kg) iki teslimat fiyatlanmış
      Eğer ki yönetici ikisini de onaylarsa
      O zaman sınıf 1 stoku 970,0 kg, sınıf 2 stoku 1 000,0 kg, toplam 1 970,0 kg olur

  @KK-24 @Must @KURAL-O1 @KURAL-F3 @B-05
  Senaryo: KK-24 FIYAT_BEKLIYOR teslimat onaylanamaz — Fiyatsız onay
      Diyelim ki teslimat "FIYAT_BEKLIYOR" durumunda
      Eğer ki yönetici onaylamak isterse
      O zaman hata kodu "DURUM_GECERSIZ" olur

  @KK-25 @Must @KURAL-O1 @B-24 @B-33
  Senaryo: KK-25 Dört göz: kaliteyi giren onaylayamaz — Aynı kişi
      Diyelim ki kalite sonucunu "hasan" kullanıcısı girmiş
      Eğer ki "hasan" YONETICI rolüyle teslimatı onaylamak isterse
      O zaman yanıt kodu 403 ve hata kodu "DORT_GOZ_IHLALI" olur
      Ve başka bir yönetici onaylayabilir (200)

  @KK-26 @Should @KURAL-S2 @KURAL-R3 @B-27
  Senaryo: KK-26 Depo kapasitesi sınırı — Kapasite tam dolar, sonra aşılır
      Diyelim ki depo kapasitesi 1 001 kg ve stokta 1 000,0 kg var
      Eğer ki 1,0 kg'lık teslimat onaylanırsa
      O zaman onay başarılı olur (toplam tam 1 001,0 kg)
      Eğer ki bir 1,0 kg'lık teslimat daha onaylanmak istenirse
      O zaman hata kodu "DEPO_KAPASITESI_ASILDI" olur, teslimat "FIYATLANDI" kalır, stok 1 001,0 kg kalır
      Ve stok raporunda kapasite 1 001 kg ve doluluk %100,00 görünür

  @KK-27 @Must @KURAL-S3 @B-28
  Senaryo: KK-27 Stok çıkışı negatife düşemez — Stok çıkışı
      Diyelim ki sınıf 1 stoku 1 000,0 kg
      Eğer ki depo sorumlusu 1 000,1 kg SATIS çıkışı yapmak isterse
      O zaman hata kodu "YETERSIZ_STOK" olur
      Eğer ki 1 000,0 kg SEVK çıkışı yaparsa
      O zaman sınıf 1 stoku 0 olur
      Ve muhasebe stok çıkışı yapamaz (403); "HEDIYE" gerekçesi reddedilir (400)

  @KK-39 @Must @KURAL-I1 @B-08 @B-32
  Senaryo: KK-39 İptal gerekçesi zorunlu — Gerekçesiz iptal
      Diyelim ki "TARTILDI" bir teslimat var
      Eğer ki gerekçe boş ya da yalnızca boşluk gönderilirse
      O zaman hata kodu "GEREKCE_ZORUNLU" olur
      Eğer ki gerekçe "Yanlış üretici seçildi" ile iptal edilirse
      O zaman teslimat "IPTAL" olur ve ikinci iptal 409 ile reddedilir

  @KK-40 @Should @KURAL-I2 @B-32
  Senaryo: KK-40 Onaylı teslimatı yalnızca yönetici iptal eder, stok düşer — Onay sonrası iptal
      Diyelim ki 1 000,0 kg'lık teslimat onaylanmış
      Eğer ki kantar görevlisi iptal etmek isterse
      O zaman yanıt kodu 403 olur
      Eğer ki yönetici "Kantar arızası" gerekçesiyle iptal ederse
      O zaman teslimat "IPTAL" olur ve toplam stok 0 olur

  @KK-40b @Should @KURAL-I2 @KURAL-S3 @B-32
  Senaryo: KK-40b Stok çıkmışsa onaylı iptal reddedilir — Satılmış ürünün iptali
      Diyelim ki 1 000,0 kg'lık onaylı teslimatın 500 kg'ı satılmış
      Eğer ki yönetici teslimatı iptal etmek isterse
      O zaman hata kodu "YETERSIZ_STOK" olur ve teslimat "ONAYLANDI" kalır

  @KK-41 @Must @KURAL-I2 @KURAL-P5 @B-32
  Senaryo: KK-41 Ödemedeki teslimat iptal edilemez — Ödemeye bağlı teslimat
      Diyelim ki teslimat hazırlanmış bir ödemede ("ODEMEDE")
      Eğer ki yönetici iptal etmek isterse
      O zaman hata kodu "DURUM_GECERSIZ" olur
