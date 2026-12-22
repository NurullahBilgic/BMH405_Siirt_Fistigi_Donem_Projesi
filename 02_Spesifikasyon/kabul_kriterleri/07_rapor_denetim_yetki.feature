# language: tr
# Kaynak: araclar/kabul_kriteri_verisi.py · Kurallar: 02_Spesifikasyon/05_Is_Kurallari.md

Özellik: Raporlama, denetim izi, yetki ve parametreler
  Siirt Fıstığı Alım ve Üretici Ödeme Sistemi — dışarıdan gözlenebilir davranış (HTTP/JSON arayüzü).

  Geçmiş:
    Diyelim ki parametreler 05_Is_Kurallari.md §1'deki varsayılan değerlerde
    Ve tüm zamanlar Europe/Istanbul (+03:00) saatinde

  # @öneri_eşik: senaryodaki sayı (eşik, oran, sınır) müşteri saatinde henüz teyit edilmedi;
  # değer değişirse yalnızca parametre ve bu senaryonun sayıları güncellenir.

  @KK-42 @Must @KURAL-G5 @B-24
  Senaryo taslağı: KK-42 Kimliksiz istek 401, yetkisiz rol 403 ve veri değişmez — Kimlik ve yetki
      Diyelim ki sistemde hiç fiyat ve üretici yok
      Eğer ki <kimlik> ile <işlem> isteği gönderilirse
      O zaman yanıt kodu <kod> ve hata kodu <hata> olur
      Ve <liste> listesi boş kalır

      Örnekler:
        | kimlik                 | işlem           | kod | hata       | liste   |
        | kimlik başlığı olmadan | üretici kaydı   | 401 | KIMLIK_YOK | üretici |
        | KALITE rolü            | fiyat girme     | 403 | YETKISIZ   | fiyat   |
        | DEPO rolü              | üretici kaydı   | 403 | YETKISIZ   | üretici |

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
      # 8 işlem × 5 rol = 40 durum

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

  @KK-47 @Should @KURAL-D1 @KURAL-G5 @B-17 @B-34 @öneri_eşik
  Senaryo taslağı: KK-47 (1/2) Parametre değişikliği ve yetkisi — Parametre değiştirme reddedilir
      Eğer ki <rol> rolü <değişiklik> isterse
      O zaman yanıt kodu <kod> olur ve parametreler değişmez

      Örnekler:
        | rol      | değişiklik                               | kod |
        | MUHASEBE | stopaj oranını %4 yapmak                 | 403 |
        | YONETICI | bilinmeyen bir parametreyi değiştirmek   | 400 |
        | YONETICI | sınıf eşiklerinin sırasını bozmak        | 400 |

  @KK-47 @Should @KURAL-D1 @KURAL-G5 @B-17 @B-34 @öneri_eşik
  Senaryo: KK-47 (2/2) Parametre değişikliği ve yetkisi — Stopaj oranı değişir
      Diyelim ki YONETICI stopaj oranını %4 yapmış
      Eğer ki brüt 10 000,00 TL'lik yeni bir ödeme hazırlanırsa
      O zaman stopaj 400,00 TL olur

  @KK-48 @Must @KURAL-K3 @KURAL-Q4 @KURAL-F2 @KURAL-D1 @KURAL-A2 @KURAL-P6 @KURAL-S3 @B-02 @B-04 @B-07 @B-09 @B-21 @öneri_eşik
  Senaryo: KK-48 (1/4) Uçtan uca hasat günü — Fatma Yıldız'ın teslimatı sınıflandırılır
      Diyelim ki sınıf 1 fiyatı 07:00'den itibaren 450,00 TL
      Ve 100 çuvallık araç 08:10'da brüt 14 250 kg, 08:40'ta dara 9 100 kg tartılmış (net 5 100,0 kg)
      Eğer ki kalite nem %7,4, yabancı madde %0,8, kapalı %8 girilirse
      O zaman sınıf 1, fire 61,2 kg, ödemeye esas 5 038,8 kg, tutar 2 267 460,00 TL olur

  @KK-48 @Must @KURAL-K3 @KURAL-Q4 @KURAL-F2 @KURAL-D1 @KURAL-A2 @KURAL-P6 @KURAL-S3 @B-02 @B-04 @B-07 @B-09 @B-21 @öneri_eşik
  Senaryo: KK-48 (2/4) Uçtan uca hasat günü — Fatma Yıldız'ın ödemesi hazırlanır
      Diyelim ki Fatma Yıldız'a 50 000 TL avans verilmiş ve 2 267 460,00 TL'lik teslimatı onaylanmış
      Eğer ki ödeme hazırlanırsa
      O zaman stopaj 45 349,20, borsa 4 534,92, avans mahsubu 50 000,00, ödenecek 2 167 575,88 TL olur

  @KK-48 @Must @KURAL-K3 @KURAL-Q4 @KURAL-F2 @KURAL-D1 @KURAL-A2 @KURAL-P6 @KURAL-S3 @B-02 @B-04 @B-07 @B-09 @B-21 @öneri_eşik
  Senaryo: KK-48 (3/4) Uçtan uca hasat günü — Makbuz alınır
      Diyelim ki Fatma Yıldız'ın ödemesi tamamlanmış
      Eğer ki makbuz istenirse
      O zaman yanıt kodu 200 olur

  @KK-48 @Must @KURAL-K3 @KURAL-Q4 @KURAL-F2 @KURAL-D1 @KURAL-A2 @KURAL-P6 @KURAL-S3 @B-02 @B-04 @B-07 @B-09 @B-21 @öneri_eşik
  Senaryo: KK-48 (4/4) Uçtan uca hasat günü — Hasat günü kapanır
      Diyelim ki sınıf 1 stoku 5 038,8 kg
      Eğer ki depo sorumlusu 5 000 kg sevk çıkışı yaparsa
      O zaman sınıf 1 stoku 38,8 kg kalır

  @KK-53 @Must @KURAL-G5
  Senaryo taslağı: KK-53 Eksik alanlı istek 400 döner, sistem çökmez — Eksik alan
      Eğer ki "<yol>" isteği "<eksik>" alanı olmadan gönderilirse
      O zaman yanıt kodu 400 olur
      Ve ardından "GET /saglik" isteği 200 döner
      Örnekler:
        | yol         | eksik      |
        | /ureticiler | ad, soyad  |
        | /fiyatlar   | fiyat      |
        | /teslimatlar| uretici_id |
        | /avanslar   | tutar      |
        | /stok/cikis | kg         |

  @KK-58 @Should @KURAL-R4 @B-29
  Senaryo taslağı: KK-58 (1/2) Teslimat sorgusu üretici, durum ve güne göre süzülür — Süzgeçler birlikte uygulanır
      Diyelim ki A üreticisinin 15 Eylül'de 1 onaylı ve 1 reddedilmiş, 16 Eylül'de 1 onaylı teslimatı var
      Ve B üreticisinin 15 Eylül'de 1 onaylı ve tartılmamış 1 açık teslimatı var
      Eğer ki teslimatlar <süzgeç> ile sorgulanırsa
      O zaman <sonuç> döner

      Örnekler:
        | süzgeç                                   | sonuç                                          |
        | uretici_id=A&durum=ONAYLANDI&tarih=15.09 | yalnızca A'nın 15 Eylül'deki onaylı teslimatı  |
        | tarih=15.09                              | 3 tartılmış teslimat (açık teslimat dahil değil) |
        | durum=REDDEDILDI                         | yalnızca reddedilen teslimat                   |
        | uretici_id=B&tarih=16.09                 | boş liste                                      |

  @KK-58 @Should @KURAL-R4 @B-29
  Senaryo: KK-58 (2/2) Teslimat sorgusu üretici, durum ve güne göre süzülür — Sayı olmayan kayıt numarası
      Eğer ki "/teslimatlar/abc" istenirse
      O zaman yanıt 404 ve hata kodu "BULUNAMADI" olur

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
  Senaryo taslağı: KK-60 Bilinmeyen yol, yanlış yöntem ve bozuk gövde JSON hata döner — Arayüz düzeyindeki hatalar
      Eğer ki <istek> gönderilirse
      O zaman yanıt kodu <kod> ve hata kodu <hata> olur
      Ve yanıt gövdesinde "hata_kodu" ve "mesaj" alanları vardır

      Örnekler:
        | istek                                       | kod | hata           |
        | var olmayan bir adres                       | 404 | BULUNAMADI     |
        | DELETE /teslimatlar (desteklenmeyen yöntem) | 405 | GECERSIZ_ISTEK |
        | gövdesi JSON dizi olan POST /ureticiler     | 400 | GECERSIZ_ISTEK |
        | tarih verilmeyen günlük rapor               | 400 | GECERSIZ_ISTEK |

  @KK-61 @Should @KURAL-R2 @KURAL-A2 @KURAL-P4 @B-21 @B-29
  Senaryo: KK-61 (1/2) Ekstrede avans bakiyeleri ödeme yaşam döngüsüyle tutarlı — Ödeme hazırlanınca avans ayrılır
      Diyelim ki üreticiye 1 000 TL avans verilmiş ve onaylı bir teslimatı var
      Eğer ki ödeme hazırlanırsa
      O zaman kalan avans borcu "1000.00", açık avans bakiyesi "0.00", ayrılmış mahsup "1000.00" olur

  @KK-61 @Should @KURAL-R2 @KURAL-A2 @KURAL-P4 @B-21 @B-29
  Senaryo: KK-61 (2/2) Ekstrede avans bakiyeleri ödeme yaşam döngüsüyle tutarlı — Ödeme tamamlanınca mahsup kesinleşir
      Diyelim ki 1 000 TL avansın tamamı hazırlanan ödemeye ayrılmış
      Eğer ki ödeme tamamlanırsa
      O zaman kalan avans borcu, açık avans bakiyesi ve ayrılmış mahsup "0.00" olur

  @KK-62 @Must @KURAL-G7 @KURAL-G5 @B-24
  Senaryo: KK-62 (1/8) Kullanıcı adı ve şifreyle giriş; rol hesaptan gelir — Doğru şifreyle giriş
      Diyelim ki "kantar.ali" hesabı KANTAR rolüyle tanımlı
      Eğer ki doğru kullanıcı adı ve şifreyle giriş yapılırsa
      O zaman yanıt kodu 201 olur ve oturumun rolü "KANTAR" olur
      Ve yanıtta şifre yer almaz

  @KK-62 @Must @KURAL-G7 @KURAL-G5 @B-24
  Senaryo: KK-62 (2/8) Kullanıcı adı ve şifreyle giriş; rol hesaptan gelir — Rol başlığı oturumdaki rolü değiştiremez
      Diyelim ki "kantar.ali" giriş yapmış
      Eğer ki bu oturumla "X-Rol: YONETICI" başlığı eklenerek parametre güncellenirse
      O zaman yanıt kodu 403 ve hata kodu YETKISIZ olur
      Ve parametreler değişmez

  @KK-62 @Must @KURAL-G7 @KURAL-G5 @B-24
  Senaryo taslağı: KK-62 (3/8) Kullanıcı adı ve şifreyle giriş; rol hesaptan gelir — Hatalı giriş
      Eğer ki <kim> ile giriş yapılırsa
      O zaman yanıt kodu 401 ve hata kodu GIRIS_HATALI olur ve oturum anahtarı verilmez

      Örnekler:
        | kim                         |
        | doğru kullanıcı, yanlış şifre |
        | olmayan bir kullanıcı adı   |

  @KK-62 @Must @KURAL-G7 @KURAL-G5 @B-24
  Senaryo: KK-62 (4/8) Kullanıcı adı ve şifreyle giriş; rol hesaptan gelir — Art arda hatalı denemeden sonra kilit
      Diyelim ki bir hesaba art arda 5 kez yanlış şifre girilmiş
      Eğer ki 5 dakika dolmadan doğru şifreyle giriş yapılırsa
      O zaman yanıt kodu 429 ve hata kodu GIRIS_KILITLI olur

  @KK-62 @Must @KURAL-G7 @KURAL-G5 @B-24
  Senaryo: KK-62 (5/8) Kullanıcı adı ve şifreyle giriş; rol hesaptan gelir — Aynı anda gönderilen denemeler de sınıra sayılır
      Diyelim ki bir hesap için hiç hatalı deneme yok
      Eğer ki aynı anda 20 yanlış şifreli giriş gönderilirse
      O zaman en çok 5 tanesi GIRIS_HATALI, geri kalanı GIRIS_KILITLI alır

  @KK-62 @Must @KURAL-G7 @KURAL-G5 @B-24
  Senaryo: KK-62 (6/8) Kullanıcı adı ve şifreyle giriş; rol hesaptan gelir — Çıkıştan sonra anahtar geçersizdir
      Diyelim ki kullanıcı giriş yapıp çıkış yapmış
      Eğer ki eski anahtarla üretici listesi istenirse
      O zaman yanıt kodu 401 ve hata kodu KIMLIK_YOK olur

  @KK-62 @Must @KURAL-G7 @KURAL-G5 @B-24
  Senaryo: KK-62 (7/8) Kullanıcı adı ve şifreyle giriş; rol hesaptan gelir — Uydurma anahtar reddedilir
      Eğer ki sistemin vermediği bir anahtarla istek yapılırsa
      O zaman yanıt kodu 401 ve hata kodu KIMLIK_YOK olur

  @KK-62 @Must @KURAL-G7 @KURAL-G5 @B-24
  Senaryo: KK-62 (8/8) Kullanıcı adı ve şifreyle giriş; rol hesaptan gelir — Normal çalıştırmada şifresiz başlık kabul edilmez
      Diyelim ki sistem test modu kapalı çalışıyor
      Eğer ki "X-Kullanici" ve "X-Rol: YONETICI" başlıklarıyla üretici kaydedilmek istenirse
      O zaman yanıt kodu 401 ve hata kodu KIMLIK_YOK olur
      Ve hiçbir kayıt oluşmaz

  @KK-63 @Should @KURAL-R2
  Senaryo: KK-63 (1/2) Ödemeler listelenir ve üreticiye ya da duruma göre süzülür — Ödeme listesi yeniden eskiye sıralanır
      Diyelim ki iki üreticiye birer ödeme hazırlanmış ve ilki tamamlanmış
      Eğer ki ödemeler listelenirse
      O zaman iki ödeme de listede olur ve en yeni ödeme ilk sırada olur

  @KK-63 @Should @KURAL-R2
  Senaryo taslağı: KK-63 (2/2) Ödemeler listelenir ve üreticiye ya da duruma göre süzülür — Süzgeçli liste
      Diyelim ki iki üreticiye birer ödeme hazırlanmış ve ilki tamamlanmış
      Eğer ki ödemeler <suzgec> ile listelenirse
      O zaman listede yalnızca <beklenen> olur

      Örnekler:
        | suzgec                    | beklenen               |
        | ilk üreticinin numarası   | ilk üreticinin ödemesi |
        | durum TAMAMLANDI          | ilk üreticinin ödemesi |
        | durum HAZIRLANDI          | ikinci üreticinin ödemesi |
