# language: tr
# Kaynak: araclar/kabul_kriteri_verisi.py · Kurallar: 02_Spesifikasyon/05_Is_Kurallari.md

Özellik: Raporlama, denetim izi, yetki ve parametreler
  Siirt Fıstığı Alım ve Üretici Ödeme Sistemi — dışarıdan gözlenebilir davranış (HTTP/JSON arayüzü).

  Geçmiş:
    Diyelim ki parametreler 05_Is_Kurallari.md §1'deki varsayılan değerlerde
    Ve tüm zamanlar Europe/Istanbul (+03:00) saatinde

  @KK-42 @Must @KURAL-G5 @B-24
  Senaryo: KK-42 Kimliksiz istek 401, yetkisiz rol 403 ve veri değişmez — Kimlik ve yetki
      Eğer ki kimlik başlıkları olmadan üretici kaydı gönderilirse
      O zaman yanıt kodu 401 ve hata kodu "KIMLIK_YOK" olur
      Eğer ki KALITE rolü fiyat girmek isterse
      O zaman 403 "YETKISIZ" döner ve fiyat listesi boş kalır
      Eğer ki DEPO rolü üretici kaydetmek isterse
      O zaman 403 döner ve üretici listesi boş kalır

  @KK-42b @Must @KURAL-G5 @B-24
  Senaryo taslağı: KK-42b Yetki matrisi: her korumalı işlem × her rol — Yetki matrisi (05_Is_Kurallari.md §10)
      Eğer ki <rol> rolü "<islem>" işlemini denerse
      O zaman yetkiliyse 200/201, değilse 403 "YETKISIZ" döner
      Örnekler:
        | islem              | yetkili  |
        | teslimat_onay      | YONETICI |
        | fiyat_gir          | YONETICI |
        | parametre_degistir | YONETICI |
        | avans_ver          | MUHASEBE |
        | odeme_hazirla      | MUHASEBE |
        | stok_cikis         | DEPO     |
        | kalite_gir         | KALITE   |
        | brut_tartim        | KANTAR   |
      # 8 işlem × 5 rol = 40 durum. Mutasyon testi (M22) sonrası eklendi.

  @KK-43 @Should @KURAL-R1 @B-29 @B-14
  Senaryo: KK-43 Günlük alım raporu — 15.09.2026 raporu
      Diyelim ki 15.09'da 1 000,0 kg sınıf 1 (100 TL) ve 1 000,0 kg sınıf 2 (80 TL) onaylı teslimat var
      Ve 1 reddedilen, 1 iptal edilen, 1 onay bekleyen teslimat ve 16.09'da 1 onaylı teslimat var
      Eğer ki 15.09 raporu alınırsa
      O zaman onaylı teslimat sayısı 2, toplam net 2 000,0 kg, brüt tutar 180 000,00 TL olur
      Ve sınıf 1 brüt tutarı 100 000,00 TL, sınıf 2 ödemeye esas 1 000,0 kg olur
      Ve reddedilen 1, iptal 1 olur

  @KK-44 @Should @KURAL-R2 @B-29
  Senaryo: KK-44 Üretici ekstresi — Ekstre
      Diyelim ki üreticiye 2 000 TL avans verilmiş ve 10 000,00 TL'lik teslimatının ödemesi tamamlanmış
      Eğer ki ekstre alınırsa
      O zaman toplam hak ediş 10 000,00, toplam avans 2 000,00, kalan avans borcu 0 olur
      Ve toplam ödenen 7 780,00 TL olur; 1 teslimat ve 1 ödeme listelenir

  @KK-46 @Must @KURAL-G4 @B-25
  Senaryo: KK-46 Denetim izi — Teslimat geçmişi
      Diyelim ki bir teslimat açılmış, tartılmış, sınıflandırılmış, fiyatlanmış ve onaylanmış
      Eğer ki teslimat geçmişi istenirse
      O zaman "ac, brut_tartim, dara_tartim, kalite, fiyat, onay" olaylarının hepsi bulunur
      Ve onay olayında kullanıcı "mudur.hasan" ve önceki durum "FIYATLANDI" yazar

  @KK-47 @Should @KURAL-D1 @KURAL-G5 @B-17 @B-34
  Senaryo: KK-47 Parametre değişikliği ve yetkisi — Stopaj oranı değişir
      Eğer ki MUHASEBE stopaj oranını değiştirmek isterse 403 döner
      Ve bilinmeyen parametre ya da sınıf eşiklerinin sırasını bozan değer 400 ile reddedilir
      Eğer ki YONETICI stopaj oranını %4 yaparsa
      O zaman 10 000,00 TL'lik yeni ödemenin stopajı 400,00 TL olur

  @KK-48 @Must @KURAL-K3 @KURAL-Q4 @KURAL-F2 @KURAL-D1 @KURAL-A2 @KURAL-P6 @KURAL-S3 @B-02 @B-04 @B-07 @B-09 @B-21
  Senaryo: KK-48 Uçtan uca hasat günü — Fatma Yıldız'ın teslimatı
      Diyelim ki Fatma Yıldız'a 50 000 TL avans verilmiş, sınıf 1 fiyatı 07:00'den itibaren 450,00 TL
      Ve 100 çuvallık araç 08:10'da brüt 14 250 kg, 08:40'ta dara 9 100 kg tartılmış (net 5 100,0 kg)
      Eğer ki kalite nem %7,4, yabancı madde %0,8, kapalı %8 girilirse
      O zaman sınıf 1, fire 61,2 kg, ödemeye esas 5 038,8 kg, tutar 2 267 460,00 TL olur
      Eğer ki onaylanıp ödeme hazırlanırsa
      O zaman stopaj 45 349,20, borsa 4 534,92, avans mahsubu 50 000,00, ödenecek 2 167 575,88 TL olur
      Ve ödeme tamamlanınca makbuz alınır; 5 000 kg sevk sonrası sınıf 1 stoku 38,8 kg kalır

  @KK-53 @Must @KURAL-G5
  Senaryo taslağı: KK-53 Eksik alanlı istek 400 döner, sistem çökmez — Eksik alan
      Eğer ki "<yol>" isteği "<eksik>" alanı olmadan gönderilirse
      O zaman yanıt kodu 400 olur ve sistem çalışmaya devam eder
      Örnekler:
        | yol         | eksik      |
        | /ureticiler | ad, soyad  |
        | /fiyatlar   | fiyat      |
        | /teslimatlar| uretici_id |
        | /avanslar   | tutar      |
        | /stok/cikis | kg         |

  @KK-58 @Should @KURAL-R4 @B-29
  Senaryo: KK-58 Teslimat sorgusu üretici, durum ve güne göre süzülür — Süzgeçlerin birlikte uygulanması
      Diyelim ki A üreticisinin 15 Eylül'de 1 onaylı ve 1 reddedilmiş, 16 Eylül'de 1 onaylı teslimatı var
      Ve B üreticisinin 15 Eylül'de 1 onaylı ve tartılmamış 1 açık teslimatı var
      Eğer ki "uretici_id=A&durum=ONAYLANDI&tarih=2026-09-15" ile sorgulanırsa
      O zaman yalnızca A'nın 15 Eylül'deki onaylı teslimatı döner
      Ve "tarih=2026-09-15" sorgusu açık (tartılmamış) teslimatı içermez
      Ve sayı olmayan bir teslimat numarası 404 "BULUNAMADI" döner

  @KK-59 @Must @KURAL-G6 @KURAL-U1 @KURAL-U2 @KURAL-K2 @KURAL-Q1 @KURAL-A1 @KURAL-S3 @KURAL-P1 @B-12
  Senaryo taslağı: KK-59 Hatalı girdi doğru hata koduyla reddedilir ve hiçbir şey değişmez — Alan bazında geçersiz değerler
      Diyelim ki sistem çalışıyor ve geçerli bir üretici ile tartılmış bir teslimat var
      Eğer ki <işlem> isteği <geçersiz değer> ile gönderilirse
      O zaman yanıt kodu <http> ve hata kodu <hata_kodu> olur
      Ve stok, üretici ve teslimat kayıtları istekten önceki ile aynıdır
  
      Örnekler:
        | işlem              | geçersiz değer                | http | hata_kodu          |
        | üretici kaydı      | TCKN'nin 10. hanesi yanlış    | 400  | GECERSIZ_TCKN      |
        | dara tartımı       | cuval_adedi "iki"             | 400  | GECERSIZ_TARTIM    |
        | kalite             | aflatoksin_supheli "evet"     | 400  | GECERSIZ_KALITE    |
        | avans              | tutar 0                       | 400  | GECERSIZ_TUTAR     |
        | stok çıkışı        | sınıf 4                       | 400  | GECERSIZ_ISTEK     |
        | ödeme hazırlama    | yöntem "CEK"                  | 400  | GECERSIZ_ISTEK     |
        | parametre          | kesinti oranları toplamı 110  | 400  | GECERSIZ_PARAMETRE |
        | brüt tartımı       | kg 0,04 (yuvarlanınca 0,0)    | 400  | GECERSIZ_TARTIM    |
        | dara tartımı       | cuval_adedi 1,5               | 400  | GECERSIZ_TARTIM    |
        | kalite             | aflatoksin alanı hiç yok      | 400  | GECERSIZ_ISTEK     |
        | üretici kaydı      | kooperatif_ortagi "false"     | 400  | GECERSIZ_ISTEK     |
        | brüt tartımı       | kg "NaN"                      | 400  | GECERSIZ_TARTIM    |
        | brüt tartımı       | zaman "dün"                   | 400  | GECERSIZ_ISTEK     |

  @KK-60 @Should @KURAL-G6
  Senaryo: KK-60 Bilinmeyen yol, yanlış yöntem ve bozuk gövde JSON hata döner — Arayüz düzeyindeki hatalar
      Eğer ki var olmayan bir adres istenirse
      O zaman yanıt 404 ve hata kodu "BULUNAMADI" olur
      Ve "DELETE /teslimatlar" isteği 405 ve "GECERSIZ_ISTEK" döner
      Ve gövdesi JSON dizi olan "POST /ureticiler" isteği 400 "GECERSIZ_ISTEK" döner
      Ve "tarih" verilmeyen günlük rapor isteği 400 "GECERSIZ_ISTEK" döner
      Ve her hata yanıtının gövdesinde "hata_kodu" ve "mesaj" alanları vardır

  @KK-61 @Should @KURAL-R2 @KURAL-A2 @KURAL-P4 @B-21 @B-29
  Senaryo: KK-61 Ekstrede avans bakiyeleri ödeme yaşam döngüsüyle tutarlı — Avans borcu, ayrılan ve açık bakiye
      Diyelim ki üreticiye 1 000 TL avans verilmiş ve onaylı bir teslimatı var
      Eğer ki ödeme hazırlanırsa
      O zaman kalan avans borcu "1000.00", açık avans bakiyesi "0.00", ayrılmış mahsup "1000.00" olur
      Ve ödeme tamamlanınca üçü de "0.00" olur
