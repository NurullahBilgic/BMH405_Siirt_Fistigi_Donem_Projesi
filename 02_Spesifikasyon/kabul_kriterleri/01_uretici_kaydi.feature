# language: tr
# Kaynak: araclar/kabul_kriteri_verisi.py · Kurallar: 02_Spesifikasyon/05_Is_Kurallari.md

Özellik: Üretici kaydı
  Siirt Fıstığı Alım ve Üretici Ödeme Sistemi — dışarıdan gözlenebilir davranış (HTTP/JSON arayüzü).

  Geçmiş:
    Diyelim ki parametreler 05_Is_Kurallari.md §1'deki varsayılan değerlerde
    Ve tüm zamanlar Europe/Istanbul (+03:00) saatinde

  # @öneri_eşik: senaryodaki sayı (eşik, oran, sınır) müşteri saatinde henüz teyit edilmedi;
  # değer değişirse yalnızca parametre ve bu senaryonun sayıları güncellenir.

  @KK-01 @Must @KURAL-U1 @KURAL-U2 @B-01 @B-31
  Senaryo: KK-01 Geçerli TCKN ile üretici kaydı — Geçerli TCKN ile kayıt
      Diyelim ki "10000000146" TCKN'li kayıtlı bir üretici yok
      Eğer ki kantar görevlisi TCKN "10000000146", ad "Ali", soyad "Demir" ile üretici kaydederse
      O zaman yanıt kodu 201 olur
      Ve üreticinin durumu "AKTIF" olur
      Ve üretici sorgulandığında TCKN "10000000146" görünür

  @KK-02 @Must @KURAL-U2 @B-01
  Senaryo taslağı: KK-02 Geçersiz TCKN reddedilir — Geçersiz TCKN
      Eğer ki kantar görevlisi TCKN "<tckn>" ile üretici kaydetmek isterse
      O zaman yanıt kodu 400 ve hata kodu "<hata>" olur
      Ve üretici listesi boş kalır

      Örnekler:
        | tckn        | hata           | neden                                  |
        | 10000000147 | GECERSIZ_TCKN  | 11. hane sağlaması bozuk               |
        | 01234567890 | GECERSIZ_TCKN  | ilk hane 0                             |
        | 1234567890  | GECERSIZ_TCKN  | 10 hane                                |
        | 1234567890a | GECERSIZ_TCKN  | rakam olmayan karakter                 |
        |             | GECERSIZ_ISTEK | boş: zorunlu alan eksik (KURAL-G6)     |

  @KK-03 @Must @KURAL-U3 @B-01
  Senaryo: KK-03 Aynı TCKN ile ikinci kayıt yapılamaz — Mükerrer üretici
      Diyelim ki "10000000146" TCKN'li üretici kayıtlı
      Eğer ki muhasebe aynı TCKN ile farklı ad-soyadla kayıt yapmak isterse
      O zaman yanıt kodu 409 ve hata kodu "MUKERRER_URETICI" olur
      Ve kayıtlı üretici sayısı 1 kalır

  @KK-04 @Must @KURAL-U4 @B-22 @öneri_eşik
  Senaryo taslağı: KK-04 IBAN doğrulaması (TR, 26 karakter, mod-97) — IBAN doğrulaması
      Eğer ki üretici IBAN "<iban>" ile kaydedilirse
      O zaman yanıt kodu <kod> olur
      Örnekler:
        | iban                       | kod | açıklama                  |
        | (mod-97 sağlaması doğru)   | 201 | geçerli TR IBAN           |
        | (son hanesi değiştirilmiş) | 400 | GECERSIZ_IBAN             |
        | DE89370400440532013000     | 400 | yabancı IBAN              |
        | TR12                       | 400 | eksik uzunluk             |

  @KK-04b @Must @KURAL-U4 @KURAL-U5 @KURAL-G5 @B-01
  Senaryo: KK-04b (1/2) Geçersiz güncelleme hiçbir alanı değiştirmez (atomiklik) — Geçerli durum ile geçersiz IBAN aynı istekte
      Diyelim ki AKTIF bir üretici var
      Eğer ki yönetici aynı istekte durumu "PASIF", IBAN'ı "TR00" yapmaya çalışırsa
      O zaman istek "GECERSIZ_IBAN" ile reddedilir
      Ve üretici hâlâ "AKTIF" ve IBAN'ı değişmemiştir

  @KK-04b @Must @KURAL-U4 @KURAL-U5 @KURAL-G5 @B-01
  Senaryo: KK-04b (2/2) Geçersiz güncelleme hiçbir alanı değiştirmez (atomiklik) — Reddedilen güncellemeden sonra teslimat
      Diyelim ki üreticiyi "PASIF" yapmaya çalışan güncelleme "GECERSIZ_IBAN" ile reddedilmiş
      Eğer ki kantar görevlisi bu üretici için teslimat açarsa
      O zaman yanıt kodu 201 olur

  @KK-05 @Should @KURAL-U5 @B-01
  Senaryo: KK-05 (1/2) PASİF üretici için teslimat açılamaz — Pasif üretici
      Diyelim ki üretici yönetici tarafından "PASIF" yapılmış
      Eğer ki kantar görevlisi bu üretici için teslimat açmak isterse
      O zaman yanıt kodu 409 ve hata kodu "URETICI_PASIF" olur

  @KK-05 @Should @KURAL-U5 @B-01
  Senaryo: KK-05 (2/2) PASİF üretici için teslimat açılamaz — Yeniden aktif edilen üretici
      Diyelim ki "PASIF" yapılmış üretici yeniden "AKTIF" yapılmış
      Eğer ki kantar görevlisi bu üretici için teslimat açarsa
      O zaman teslimat "ACIK" durumunda oluşur

  @KK-57 @Should @KURAL-U4 @KURAL-G4 @B-25
  Senaryo: KK-57 (1/4) Geçerli IBAN güncellemesi kaydedilir ve izi tutulur — Üreticinin IBAN'ı değişir
      Diyelim ki IBAN'ı kayıtlı AKTIF bir üretici var
      Eğer ki yönetici IBAN'ı boşluklu ve küçük harfli yazılmış geçerli yeni bir IBAN ile günceller
      O zaman üretici kaydında yeni IBAN boşluksuz ve büyük harfle görünür

  @KK-57 @Should @KURAL-U4 @KURAL-G4 @B-25
  Senaryo: KK-57 (2/4) Geçerli IBAN güncellemesi kaydedilir ve izi tutulur — Ödeme yeni IBAN'a hazırlanır
      Diyelim ki üreticinin IBAN'ı güncellenmiş
      Eğer ki muhasebe havale ödemesi hazırlarsa
      O zaman ödemenin IBAN'ı yeni IBAN olur

  @KK-57 @Should @KURAL-U4 @KURAL-G4 @B-25
  Senaryo: KK-57 (3/4) Geçerli IBAN güncellemesi kaydedilir ve izi tutulur — Diğer alanların değişikliği izlenir
      Diyelim ki IBAN'ı daha önce güncellenmiş AKTIF bir üretici var
      Eğer ki yönetici kooperatif ortaklığını true ve telefonu değiştirirse
      O zaman yeni değerler kayıtta görünür
      Ve üreticinin denetim izinde "iban", "kooperatif_ortagi" ve "telefon" olayları kullanıcı ve rolle yer alır

  @KK-57 @Should @KURAL-U4 @KURAL-G4 @B-25
  Senaryo: KK-57 (4/4) Geçerli IBAN güncellemesi kaydedilir ve izi tutulur — IBAN silinir
      Diyelim ki üreticinin IBAN'ı null yapılmış
      Eğer ki muhasebe havale ödemesi hazırlamak isterse
      O zaman hata kodu "IBAN_YOK" olur
