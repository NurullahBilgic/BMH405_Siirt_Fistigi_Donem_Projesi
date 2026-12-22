# Kabul Kriterleri

> Hafta 5: *"Kabul kriterleri, teslim alırken neye bakacağınızı baştan yazmaktır."* Her kriter dışarıdan gözlenebilir, tek bir olayı sınar, somut değerler ve sınır değerleri içerir (Given-When-Then = Diyelim ki / Eğer ki / O zaman). Gherkin dosyaları: `kabul_kriterleri/*.feature`. Her kriterin kara kutu testi `04_Dogrulama_Paketi` içindedir; eşleme bu belgenin son sütunundadır ve `araclar/belge_uret.py` tarafından otomatik denetlenir.

Toplam **69** kriter · Must: 50 · Should: 19 · Could: 0 · Bu kriterleri sınayan test fonksiyonu: 77 (parametrelerle birlikte 175 test durumu). KK-56 numarası değişiklik talebi provası (DT-2) için ayrılmıştır; prova ana dalda değil `06_Degisiklik_Talebi_Hazirligi/DT-2_prova.diff` içindedir.

**⚑ = `@öneri_eşik`** (17 kriter): senaryodaki sayı (eşik, oran, sınır) grubun önerisidir, müşteri saatinde henüz teyit edilmedi (Hafta 4: *sayıyı mühendis uyduramaz*). Davranış (ör. "eşiğin kendisi kabul") kriterin özüdür; sayı değişirse yalnızca parametre ve senaryodaki değer güncellenir. Her senaryo tek bir olayı sınar; bir kriterin birden çok senaryosu olabilir ve `belge_uret.py` bunu denetler.

| KK | Başlık | MoSCoW | İş kuralları | Belirsizlik | Kara kutu testi |
|---|---|---|---|---|---|
| **KK-01** | Geçerli TCKN ile üretici kaydı | Must | KURAL-U1, KURAL-U2 | B-01, B-31 | `test_01_uretici_ve_yetki.py::test_KK01_gecerli_tckn_ile_kayit` |
| **KK-02** | Geçersiz TCKN reddedilir | Must | KURAL-U2 | B-01 | `test_01_uretici_ve_yetki.py::test_KK02_gecersiz_tckn_reddedilir` |
| **KK-03** | Aynı TCKN ile ikinci kayıt yapılamaz | Must | KURAL-U3 | B-01 | `test_01_uretici_ve_yetki.py::test_KK03_mukerrer_tckn` |
| **KK-04** | IBAN doğrulaması (TR, 26 karakter, mod-97) ⚑ | Must | KURAL-U4 | B-22 | `test_01_uretici_ve_yetki.py::test_KK04_iban_dogrulamasi` |
| **KK-04b** | Geçersiz güncelleme hiçbir alanı değiştirmez (atomiklik) | Must | KURAL-U4, KURAL-U5, KURAL-G5 | B-01 | `test_01_uretici_ve_yetki.py::test_KK04b_gecersiz_guncelleme_hicbir_alani_degistirmez` |
| **KK-05** | PASİF üretici için teslimat açılamaz | Should | KURAL-U5 | B-01 | `test_01_uretici_ve_yetki.py::test_KK05_pasif_uretici_teslimat_acamaz` |
| **KK-06** | Net ağırlık çuval darası düşülerek hesaplanır ⚑ | Must | KURAL-K3 | B-07 | `test_02_kantar_ve_kalite.py::test_KK06_net_agirlik_cuval_darasi_dahil` |
| **KK-07** | Tartım sınır değerleri ⚑ | Must | KURAL-K2, KURAL-K3 | B-06 | `test_02_kantar_ve_kalite.py::test_KK07_tartim_sinirlari` |
| **KK-08** | Kantar kapasitesi (brüt) ⚑ | Must | KURAL-K2 | B-06 | `test_02_kantar_ve_kalite.py::test_KK08_kantar_kapasitesi` |
| **KK-08b** | Tam kapasitedeki tartımın neti hesaplanır ⚑ | Must | KURAL-K2 | B-06 | `test_02_kantar_ve_kalite.py::test_KK08b_azami_brut_ile_net_hesaplanir` |
| **KK-09** | Aynı gün iki teslimat: ayrı fiş, ayrı fiyat | Must | KURAL-K1, KURAL-F2 | B-02, B-04 | `test_02_kantar_ve_kalite.py::test_KK09_ayni_gun_iki_teslimat_ayri_fis_ayri_fiyat` |
| **KK-10** | Dara zamanı brüt zamanından önce olamaz | Should | KURAL-K4 | B-03 | `test_02_kantar_ve_kalite.py::test_KK10_dara_bruttan_once_olamaz` |
| **KK-11** | Tartım sırası ve tek seferlik brüt | Must | KURAL-K2, KURAL-K5 | B-08 | `test_02_kantar_ve_kalite.py::test_KK11_ikinci_brut_tartim_ve_sirasiz_islem` |
| **KK-12** | Sınıf sınırları (kapalı tane oranı) ⚑ | Must | KURAL-Q3, KURAL-Q2 | B-11, B-12 | `test_02_kantar_ve_kalite.py::test_KK12_sinif_sinirlari` |
| **KK-13** | Red eşikleri (eşiğin kendisi kabul) ⚑ | Must | KURAL-Q2 | B-10 | `test_02_kantar_ve_kalite.py::test_KK13_red_esikleri` |
| **KK-14** | Fire kesintisi hesabı ⚑ | Must | KURAL-Q4 | B-09 | `test_02_kantar_ve_kalite.py::test_KK14_fire_kesintisi` |
| **KK-15** | Nem toleransı sınırı ⚑ | Must | KURAL-Q4 | B-09 | `test_02_kantar_ve_kalite.py::test_KK15_nem_toleransi_siniri` |
| **KK-16** | Geçersiz kalite değerleri reddedilir | Must | KURAL-Q1 | B-12 | `test_02_kantar_ve_kalite.py::test_KK16_gecersiz_kalite_degerleri` |
| **KK-17** | Reddedilen teslimat onaylanamaz, stok/ödeme oluşmaz ⚑ | Must | KURAL-Q2, KURAL-O1 | B-10, B-14 | `test_02_kantar_ve_kalite.py::test_KK17_reddedilen_teslimat_onaylanamaz_stok_degismez` |
| **KK-18** | Tartımdan sonraki fiyat değişikliği etkilemez | Must | KURAL-F2 | B-04 | `test_03_fiyat_onay_stok.py::test_KK18_tartimdan_sonraki_fiyat_degisikligi_etkilemez` |
| **KK-19** | Geçerlilik anı tartım anına eşitse yeni fiyat | Must | KURAL-F2 | B-04 | `test_03_fiyat_onay_stok.py::test_KK19_gecerlilik_ani_tartim_anina_esitse_yeni_fiyat` |
| **KK-20** | Fiyat yoksa bekler, gelince günün ilk fiyatıyla fiyatlanır | Must | KURAL-F3 | B-05 | `test_03_fiyat_onay_stok.py::test_KK20_KK24_fiyat_yoksa_bekler_gelince_fiyatlanir` |
| **KK-21** | Gece yarısı ve saat dilimi sınırı | Must | KURAL-G1, KURAL-F2 | B-03 | `test_03_fiyat_onay_stok.py::test_KK21_gece_yarisi_siniri` |
| **KK-22** | Fiyat girişi doğrulaması | Must | KURAL-F1 | B-15 | `test_03_fiyat_onay_stok.py::test_KK22_fiyat_dogrulama` |
| **KK-22b** | Geriye dönük fiyat sürümü girilemez | Should | KURAL-F1 | B-15, B-04 | `test_03_fiyat_onay_stok.py::test_KK22b_geriye_donuk_fiyat_surumu_reddedilir` |
| **KK-22c** | Tartımdan sonra girilen güncelleme o teslimatı etkilemez | Must | KURAL-F1, KURAL-F2, KURAL-Q5 | B-04, B-15 | `test_03_fiyat_onay_stok.py::test_KK22c_tartimdan_sonra_girilen_guncelleme_teslimati_etkilemez` |
| **KK-23** | Onay, ödemeye esas ağırlığı sınıf stokuna ekler | Must | KURAL-O1, KURAL-S1 | B-26, B-33 | `test_03_fiyat_onay_stok.py::test_KK23_onay_stoka_odemeye_esas_agirligi_ekler` |
| **KK-24** | FIYAT_BEKLIYOR teslimat onaylanamaz | Must | KURAL-O1, KURAL-F3 | B-05 | `test_03_fiyat_onay_stok.py::test_KK20_KK24_fiyat_yoksa_bekler_gelince_fiyatlanir` |
| **KK-25** | Dört göz: kaliteyi giren onaylayamaz | Must | KURAL-O1 | B-24, B-33 | `test_03_fiyat_onay_stok.py::test_KK25_dort_goz_kaliteyi_giren_onaylayamaz` |
| **KK-26** | Depo kapasitesi sınırı ⚑ | Should | KURAL-S2, KURAL-R3 | B-27 | `test_03_fiyat_onay_stok.py::test_KK26_depo_kapasitesi_siniri` |
| **KK-27** | Stok çıkışı negatife düşemez | Must | KURAL-S3 | B-28 | `test_03_fiyat_onay_stok.py::test_KK27_stok_cikisi_negatife_dusemez` |
| **KK-28** | Ödeme hesabı ve para korunumu ⚑ | Must | KURAL-F4, KURAL-D1, KURAL-D2 | B-17, B-18, B-19 | `test_04_avans_odeme.py::test_KK28_odeme_hesabi_ve_para_korunumu` |
| **KK-28b** | Kuruş yuvarlama (yarım yukarı, kalem bazında) | Must | KURAL-G2, KURAL-G3 | B-16 | `test_04_avans_odeme.py::test_KK28b_kurus_yuvarlama` |
| **KK-29** | Avanslar en eskiden başlanarak (FIFO) mahsup edilir | Must | KURAL-A1, KURAL-A2 | B-20, B-21 | `test_04_avans_odeme.py::test_KK29_KK30_avans_fifo_mahsup_ve_devir` |
| **KK-30** | Ödenecek asla negatif olmaz; kalan avans devreder | Must | KURAL-A2, KURAL-D2, KURAL-P2 | B-21 | `test_04_avans_odeme.py::test_KK29_KK30_avans_fifo_mahsup_ve_devir` |
| **KK-31** | Havale için IBAN gerekir ⚑ | Must | KURAL-P2 | B-22 | `test_04_avans_odeme.py::test_KK31_havale_icin_iban_gerekir` |
| **KK-32** | Nakit ödeme üst sınırı ⚑ | Should | KURAL-P2 | B-22 | `test_04_avans_odeme.py::test_KK32_nakit_odeme_ust_siniri` |
| **KK-33** | Ödemeyi hazırlayan onaylayamaz | Must | KURAL-P3 | B-24 | `test_04_avans_odeme.py::test_KK33_hazirlayan_onaylayamaz` |
| **KK-34** | Mükerrer ödeme yok | Must | KURAL-P1, KURAL-P5 | B-23 | `test_04_avans_odeme.py::test_KK34_tamamlanan_teslimat_tekrar_odenemez` |
| **KK-35** | Ödeme iptali teslimatı ve avansı geri bırakır | Must | KURAL-P4 | B-35, B-21 | `test_04_avans_odeme.py::test_KK35_odeme_iptali_teslimat_ve_avansi_geri_birakir` |
| **KK-36** | Başarısız banka gönderimi yeniden denenir | Should | KURAL-P3, KURAL-P4 | B-35 | `test_04_avans_odeme.py::test_KK36_basarisiz_gonderim_yeniden_denenir` |
| **KK-37** | Ödenecek teslimat yoksa ödeme hazırlanamaz | Must | KURAL-P1 | B-23 | `test_04_avans_odeme.py::test_KK37_KK38_odenecek_teslimat_ve_sahiplik` |
| **KK-38** | Başka üreticinin teslimatı ödenemez | Must | KURAL-P1 | B-23 | `test_04_avans_odeme.py::test_KK37_KK38_odenecek_teslimat_ve_sahiplik` |
| **KK-39** | İptal gerekçesi zorunlu | Must | KURAL-I1 | B-08, B-32 | `test_03_fiyat_onay_stok.py::test_KK39_iptal_gerekcesi_zorunlu` |
| **KK-40** | Onaylı teslimatı yalnızca yönetici iptal eder, stok düşer | Should | KURAL-I2 | B-32 | `test_03_fiyat_onay_stok.py::test_KK40_onayli_teslimat_iptali_stoktan_duser` |
| **KK-40b** | Stok çıkmışsa onaylı iptal reddedilir | Should | KURAL-I2, KURAL-S3 | B-32 | `test_03_fiyat_onay_stok.py::test_KK40b_stok_cikmissa_onayli_iptal_reddedilir` |
| **KK-41** | Ödemedeki teslimat iptal edilemez | Must | KURAL-I2, KURAL-P5 | B-32 | `test_03_fiyat_onay_stok.py::test_KK41_odemedeki_teslimat_iptal_edilemez` |
| **KK-42** | Kimliksiz istek 401, yetkisiz rol 403 ve veri değişmez | Must | KURAL-G5 | B-24 | `test_01_uretici_ve_yetki.py::test_KK42_kimlik_ve_yetki` |
| **KK-42b** | Yetki matrisi: her korumalı işlem × her rol | Must | KURAL-G5 | B-24 | `test_01_uretici_ve_yetki.py::test_KK42b_yetki_matrisi` |
| **KK-43** | Günlük alım raporu | Should | KURAL-R1 | B-29, B-14 | `test_05_rapor_denetim_parametre.py::test_KK43_gunluk_rapor` |
| **KK-44** | Üretici ekstresi | Should | KURAL-R2 | B-29 | `test_05_rapor_denetim_parametre.py::test_KK44_uretici_ekstresi` |
| **KK-45** | Müstahsil makbuzu yalnızca tamamlanan ödeme için ⚑ | Should | KURAL-P6 | B-17 | `test_04_avans_odeme.py::test_KK45_makbuz_yalnizca_tamamlanan_odeme_icin` |
| **KK-46** | Denetim izi | Must | KURAL-G4 | B-25 | `test_05_rapor_denetim_parametre.py::test_KK46_denetim_izi` |
| **KK-47** | Parametre değişikliği ve yetkisi ⚑ | Should | KURAL-D1, KURAL-G5 | B-17, B-34 | `test_05_rapor_denetim_parametre.py::test_KK47_parametre_degisikligi_ve_yetkisi` |
| **KK-48** | Uçtan uca hasat günü ⚑ | Must | KURAL-K3, KURAL-Q4, KURAL-F2, KURAL-D1, KURAL-A2, KURAL-P6, KURAL-S3 | B-02, B-04, B-07, B-09, B-21 | `test_05_rapor_denetim_parametre.py::test_KK48_uctan_uca_hasat_gunu` |
| **KK-49** | Teslimat durum makinesinde geçersiz geçişler | Must | KURAL-K5, KURAL-Q5, KURAL-I1 | B-08, B-13 | `test_06_durum_ozellik_performans.py::test_KK49_teslimat_gecersiz_gecisler` |
| **KK-50** | Ödeme durum makinesinde geçersiz geçişler | Must | KURAL-P3, KURAL-P4 | B-35 | `test_06_durum_ozellik_performans.py::test_KK50_odeme_gecersiz_gecisler` |
| **KK-51** | Değişmezler her rastgele girdide korunur (özellik tabanlı; alt durumlar KK-51a–d) | Must | KURAL-K3, KURAL-Q4, KURAL-F4, KURAL-D2, KURAL-A2, KURAL-S3 | B-16, B-21, B-26 | `test_06_durum_ozellik_performans.py::test_KK51a_agirlik_ve_kalite_degismezleri`<br>`test_06_durum_ozellik_performans.py::test_KK51b_para_korunumu_ve_avans`<br>`test_06_durum_ozellik_performans.py::test_KK51c_stok_asla_negatif_olmaz`<br>`test_06_durum_ozellik_performans.py::test_KK51d_kalite_kotulesince_odeme_artmaz` |
| **KK-52** | KS-01 Kantar yanıt süresi | Should | KS-01 | B-30 | `test_06_durum_ozellik_performans.py::test_KK52_KS01_kantar_yanit_suresi` |
| **KK-53** | Eksik alanlı istek 400 döner, sistem çökmez | Must | KURAL-G5 | — | `test_01_uretici_ve_yetki.py::test_KK53_eksik_alan_400_doner_sistem_cokmez` |
| **KK-54** | KS-05 Yeniden başlatınca veri korunur | Must | KS-05, KURAL-G4, KURAL-G3 | B-25 | `test_07_kalicilik.py::test_KK54_KS05_yeniden_baslatinca_veri_korunur` |
| **KK-55** | KS-10 Eşzamanlı stok çıkışı tutarlı kalır | Should | KS-10, KURAL-S3 | B-26 | `test_06_durum_ozellik_performans.py::test_KK55_KS10_eszamanli_stok_cikisi_tutarli` |
| **KK-57** | Geçerli IBAN güncellemesi kaydedilir ve izi tutulur | Should | KURAL-U4, KURAL-G4 | B-25 | `test_08_girdi_ve_sorgu.py::test_KK57_gecerli_iban_guncellemesi_kaydedilir` |
| **KK-58** | Teslimat sorgusu üretici, durum ve güne göre süzülür | Should | KURAL-R4 | B-29 | `test_08_girdi_ve_sorgu.py::test_KK58_teslimat_sorgusu_suzgecleri` |
| **KK-59** | Hatalı girdi doğru hata koduyla reddedilir ve hiçbir şey değişmez | Must | KURAL-G6, KURAL-U1, KURAL-U2, KURAL-K2, KURAL-Q1, KURAL-A1, KURAL-S3, KURAL-P1 | B-12 | `test_08_girdi_ve_sorgu.py::test_KK59_hatali_girdi_reddedilir_ve_hicbir_sey_degismez` |
| **KK-60** | Bilinmeyen yol, yanlış yöntem ve bozuk gövde JSON hata döner | Should | KURAL-G6 | — | `test_08_girdi_ve_sorgu.py::test_KK60_arayuz_duzeyi_hatalar_json_doner` |
| **KK-61** | Ekstrede avans bakiyeleri ödeme yaşam döngüsüyle tutarlı | Should | KURAL-R2, KURAL-A2, KURAL-P4 | B-21, B-29 | `test_08_girdi_ve_sorgu.py::test_KK61_ekstre_avans_bakiyeleri_tutarli` |
| **KK-62** | Kullanıcı adı ve şifreyle giriş; rol hesaptan gelir | Must | KURAL-G7, KURAL-G5 | B-24 | `test_09_oturum.py::test_KK62_dogru_sifreyle_giris_rol_hesaptan_gelir`<br>`test_09_oturum.py::test_KK62_rol_basligi_oturumdaki_rolu_degistiremez`<br>`test_09_oturum.py::test_KK62_yanlis_bilgiyle_giris_reddedilir`<br>`test_09_oturum.py::test_KK62_bes_hatali_denemeden_sonra_hesap_kilitlenir`<br>`test_09_oturum.py::test_KK62_ayni_anda_gelen_denemeler_de_sinira_sayilir`<br>`test_09_oturum.py::test_KK62_cikistan_sonra_anahtar_gecersizdir`<br>`test_09_oturum.py::test_KK62_uydurma_anahtar_reddedilir`<br>`test_09_oturum.py::test_KK62_normal_kipte_sifresiz_basliklar_reddedilir` |
| **KK-63** | Ödemeler listelenir ve üreticiye ya da duruma göre süzülür | Should | KURAL-R2 | — | `test_08_girdi_ve_sorgu.py::test_KK63_odeme_listesi_yeniden_eskiye`<br>`test_08_girdi_ve_sorgu.py::test_KK63_odeme_listesi_suzulur` |

## Kriterler (Gherkin)

### Üretici kaydı

**KK-01 — Geçerli TCKN ile üretici kaydı** *( Must · KURAL-U1, KURAL-U2 )*

```gherkin
Senaryo: Geçerli TCKN ile kayıt
    Diyelim ki "10000000146" TCKN'li kayıtlı bir üretici yok
    Eğer ki kantar görevlisi TCKN "10000000146", ad "Ali", soyad "Demir" ile üretici kaydederse
    O zaman yanıt kodu 201 olur
    Ve üreticinin durumu "AKTIF" olur
    Ve üretici sorgulandığında TCKN "10000000146" görünür
```

**KK-02 — Geçersiz TCKN reddedilir** *( Must · KURAL-U2 )*

```gherkin
Senaryo taslağı: Geçersiz TCKN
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
```

**KK-03 — Aynı TCKN ile ikinci kayıt yapılamaz** *( Must · KURAL-U3 )*

```gherkin
Senaryo: Mükerrer üretici
    Diyelim ki "10000000146" TCKN'li üretici kayıtlı
    Eğer ki muhasebe aynı TCKN ile farklı ad-soyadla kayıt yapmak isterse
    O zaman yanıt kodu 409 ve hata kodu "MUKERRER_URETICI" olur
    Ve kayıtlı üretici sayısı 1 kalır
```

**KK-04 — IBAN doğrulaması (TR, 26 karakter, mod-97)** *( Must · KURAL-U4 )*

```gherkin
Senaryo taslağı: IBAN doğrulaması
    Eğer ki üretici IBAN "<iban>" ile kaydedilirse
    O zaman yanıt kodu <kod> olur
    Örnekler:
      | iban                       | kod | açıklama                  |
      | (mod-97 sağlaması doğru)   | 201 | geçerli TR IBAN           |
      | (son hanesi değiştirilmiş) | 400 | GECERSIZ_IBAN             |
      | DE89370400440532013000     | 400 | yabancı IBAN              |
      | TR12                       | 400 | eksik uzunluk             |
```

**KK-04b — Geçersiz güncelleme hiçbir alanı değiştirmez (atomiklik)** *( Must · KURAL-U4, KURAL-U5, KURAL-G5 )*

```gherkin
Senaryo: Geçerli durum ile geçersiz IBAN aynı istekte
    Diyelim ki AKTIF bir üretici var
    Eğer ki yönetici aynı istekte durumu "PASIF", IBAN'ı "TR00" yapmaya çalışırsa
    O zaman istek "GECERSIZ_IBAN" ile reddedilir
    Ve üretici hâlâ "AKTIF" ve IBAN'ı değişmemiştir

Senaryo: Reddedilen güncellemeden sonra teslimat
    Diyelim ki üreticiyi "PASIF" yapmaya çalışan güncelleme "GECERSIZ_IBAN" ile reddedilmiş
    Eğer ki kantar görevlisi bu üretici için teslimat açarsa
    O zaman yanıt kodu 201 olur
```

**KK-05 — PASİF üretici için teslimat açılamaz** *( Should · KURAL-U5 )*

```gherkin
Senaryo: Pasif üretici
    Diyelim ki üretici yönetici tarafından "PASIF" yapılmış
    Eğer ki kantar görevlisi bu üretici için teslimat açmak isterse
    O zaman yanıt kodu 409 ve hata kodu "URETICI_PASIF" olur

Senaryo: Yeniden aktif edilen üretici
    Diyelim ki "PASIF" yapılmış üretici yeniden "AKTIF" yapılmış
    Eğer ki kantar görevlisi bu üretici için teslimat açarsa
    O zaman teslimat "ACIK" durumunda oluşur
```

**KK-57 — Geçerli IBAN güncellemesi kaydedilir ve izi tutulur** *( Should · KURAL-U4, KURAL-G4 )*

```gherkin
Senaryo: Üreticinin IBAN'ı değişir
    Diyelim ki IBAN'ı kayıtlı AKTIF bir üretici var
    Eğer ki yönetici IBAN'ı boşluklu ve küçük harfli yazılmış geçerli yeni bir IBAN ile günceller
    O zaman üretici kaydında yeni IBAN boşluksuz ve büyük harfle görünür

Senaryo: Ödeme yeni IBAN'a hazırlanır
    Diyelim ki üreticinin IBAN'ı güncellenmiş
    Eğer ki muhasebe havale ödemesi hazırlarsa
    O zaman ödemenin IBAN'ı yeni IBAN olur

Senaryo: Diğer alanların değişikliği izlenir
    Diyelim ki IBAN'ı daha önce güncellenmiş AKTIF bir üretici var
    Eğer ki yönetici kooperatif ortaklığını true ve telefonu değiştirirse
    O zaman yeni değerler kayıtta görünür
    Ve üreticinin denetim izinde "iban", "kooperatif_ortagi" ve "telefon" olayları kullanıcı ve rolle yer alır

Senaryo: IBAN silinir
    Diyelim ki üreticinin IBAN'ı null yapılmış
    Eğer ki muhasebe havale ödemesi hazırlamak isterse
    O zaman hata kodu "IBAN_YOK" olur
```

### Kantar tartımı

**KK-06 — Net ağırlık çuval darası düşülerek hesaplanır** *( Must · KURAL-K3 )*

```gherkin
Senaryo: Çuvallı teslimat
    Diyelim ki brüt tartım 12 500 kg
    Eğer ki dara 8 000 kg ve çuval adedi 60 olarak girilirse
    O zaman net ağırlık 4 470,0 kg olur        # 12 500 − 8 000 − 60 × 0,5
    Ve teslimat durumu "TARTILDI" olur
```

**KK-07 — Tartım sınır değerleri** *( Must · KURAL-K2, KURAL-K3 )*

```gherkin
Senaryo taslağı: Dara tartımı sınırları (brüt 10 000 kg)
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
```

**KK-08 — Kantar kapasitesi (brüt)** *( Must · KURAL-K2 )*

```gherkin
Senaryo taslağı: Brüt tartım sınırı
    Eğer ki brüt <brut> kg girilirse
    O zaman yanıt kodu <kod> olur
    Örnekler:
      | brut    | kod |
      | 60000   | 200 |
      | 60000.1 | 400 |
      | 0       | 400 |
      | -5      | 400 |
```

**KK-08b — Tam kapasitedeki tartımın neti hesaplanır** *( Must · KURAL-K2 )*

```gherkin
Senaryo: Azami brütle dara tartımı
    Diyelim ki brüt tartım 60 000 kg
    Eğer ki dara 20 000 kg girilirse
    O zaman teslimat "TARTILDI" olur ve net 40 000,0 kg olur
```

**KK-09 — Aynı gün iki teslimat: ayrı fiş, ayrı fiyat** *( Must · KURAL-K1, KURAL-F2 )*

```gherkin
Senaryo: Aynı gün ikinci teslimat ayrı fiş alır (slayt 24 örneği)
    Diyelim ki üreticinin 15.09.2026 09:00'da tartılmış bir teslimatı var
    Eğer ki aynı üretici 14:00'te ikinci teslimatı tartıya getirirse
    O zaman ikinci teslimatın fiş numarası birincininkinden farklıdır

Senaryo taslağı: Her teslimat kendi tartım anının fiyatını alır
    Diyelim ki 15.09.2026 için sınıf 1 fiyatı 08:00'den itibaren 450,00 TL, 13:00'ten itibaren 470,00 TL
    Ve üretici 09:00'da ve 14:00'te net 1 000,0 kg'lık iki teslimat yapmış
    Eğer ki <tartım> tartılan teslimata sınıf 1 kalite sonucu girilirse
    O zaman birim fiyat <fiyat> TL, tutar <tutar> TL olur

    Örnekler:
      | tartım | fiyat  | tutar       |
      | 09:00  | 450,00 | 450 000,00  |
      | 14:00  | 470,00 | 470 000,00  |
```

**KK-10 — Dara zamanı brüt zamanından önce olamaz** *( Should · KURAL-K4 )*

```gherkin
Senaryo: Saat geri gitmiş dara
    Diyelim ki brüt tartım 09:00:00'da yapılmış
    Eğer ki dara tartımı 08:59:59 zamanıyla gönderilirse
    O zaman yanıt kodu 400 ve hata kodu "GECERSIZ_TARTIM" olur
```

**KK-11 — Tartım sırası ve tek seferlik brüt** *( Must · KURAL-K2, KURAL-K5 )*

```gherkin
Senaryo: Brütten önce dara
    Diyelim ki açık bir teslimat var
    Eğer ki brütten önce dara tartımı gönderilirse
    O zaman hata kodu "DURUM_GECERSIZ" (409) olur

Senaryo: Brüt ikinci kez gönderilir
    Diyelim ki teslimatın brüt tartımı 5 000 kg olarak girilmiş
    Eğer ki brüt 6 000 kg olarak yeniden gönderilirse
    O zaman hata kodu "DURUM_GECERSIZ" olur
    Ve brüt 5 000 kg kalır
```

### Kalite sınıflandırması

**KK-12 — Sınıf sınırları (kapalı tane oranı)** *( Must · KURAL-Q3, KURAL-Q2 )*

```gherkin
Senaryo taslağı: Sınıf sınırları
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
```

**KK-13 — Red eşikleri (eşiğin kendisi kabul)** *( Must · KURAL-Q2 )*

```gherkin
Senaryo taslağı: Red eşikleri
    Diyelim ki net 1 000,0 kg'lık tartılmış bir teslimat var
    Eğer ki nem %<nem>, yabancı madde %<ym>, aflatoksin şüphesi <afl> girilirse
    O zaman teslimatın sınıfı <sinif> olur

    Örnekler:
      | nem  | ym   | afl   | sinif           |
      | 12.0 | 0    | hayır | RED değil       |
      | 12.1 | 0    | hayır | RED (REDDEDILDI) |
      | 6    | 10.0 | hayır | RED değil       |
      | 6    | 10.1 | hayır | RED (REDDEDILDI) |
      | 6    | 0    | evet  | RED (REDDEDILDI) |
```

**KK-14 — Fire kesintisi hesabı** *( Must · KURAL-Q4 )*

```gherkin
Senaryo: Nem ve yabancı madde kesintisi
    Diyelim ki net 1 000,0 kg
    Eğer ki nem %8,5, yabancı madde %1,5, kapalı %5 girilirse
    O zaman kesinti oranı %3,0 olur
    Ve fire 30,0 kg, ödemeye esas ağırlık 970,0 kg olur
    # kesinti oranı = yabancı madde 1,5 + (nem 8,5 − tolerans 7,0)
```

**KK-15 — Nem toleransı sınırı** *( Must · KURAL-Q4 )*

```gherkin
Senaryo taslağı: Nem toleransı (%7,0)
    Diyelim ki net 1 000,0 kg ve yabancı madde %0
    Eğer ki nem %<nem> girilirse
    O zaman ödemeye esas ağırlık <esas> kg olur
    Örnekler:
      | nem | esas   |
      | 6.9 | 1000.0 |
      | 7.0 | 1000.0 |
      | 7.1 | 999.0  |
```

**KK-16 — Geçersiz kalite değerleri reddedilir** *( Must · KURAL-Q1 )*

```gherkin
Senaryo taslağı: Aralık dışı ölçüm
    Eğer ki <alan> değeri "<deger>" girilirse
    O zaman yanıt kodu 400 ve hata kodu "GECERSIZ_KALITE" olur
    Ve teslimat "TARTILDI" durumunda kalır
    Örnekler:
      | alan          | deger |
      | nem           | 100.1 |
      | yabanci_madde | -1    |
      | kapali_oran   | abc   |
```

**KK-17 — Reddedilen teslimat onaylanamaz, stok/ödeme oluşmaz** *( Must · KURAL-Q2, KURAL-O1 )*

```gherkin
Senaryo: Reddedilen teslimat onaylanamaz
    Diyelim ki teslimat aflatoksin şüphesiyle "REDDEDILDI" olmuş
    Eğer ki yönetici teslimatı onaylamak isterse
    O zaman hata kodu "DURUM_GECERSIZ" olur
    Ve depo stoku 0 kalır

Senaryo: Reddedilen teslimat ödenmez
    Diyelim ki üreticinin tek teslimatı "REDDEDILDI" olmuş
    Eğer ki muhasebe bu üretici için ödeme hazırlamak isterse
    O zaman hata kodu "ODENECEK_TESLIMAT_YOK" olur

Senaryo: Reddedilen teslimat son durumdur
    Diyelim ki teslimat "REDDEDILDI" olmuş
    Eğer ki kalite uzmanı yeniden kalite girmek isterse
    O zaman hata kodu "DURUM_GECERSIZ" olur
```

### Günlük fiyat

**KK-18 — Tartımdan sonraki fiyat değişikliği etkilemez** *( Must · KURAL-F2 )*

```gherkin
Senaryo: Tartımdan sonra fiyat artar (slayt 24 örneği)
    Diyelim ki sınıf 1 fiyatı 08:00'den itibaren 450,00 TL
    Ve teslimatın brüt tartımı 09:00'da yapılmış
    Ve 10:00'dan itibaren geçerli 500,00 TL'lik yeni fiyat girilmiş
    Eğer ki kalite sonucu 11:00'de sınıf 1 olarak girilirse
    O zaman teslimatın birim fiyatı 450,00 TL olur

Senaryo: Yeni fiyattan sonra tartılan teslimat
    Diyelim ki sınıf 1 fiyatı 08:00'den 450,00 TL, 10:00'dan 500,00 TL
    Ve teslimatın brüt tartımı 10:30'da yapılmış
    Eğer ki kalite sonucu sınıf 1 olarak girilirse
    O zaman teslimatın birim fiyatı 500,00 TL olur
```

**KK-19 — Geçerlilik anı tartım anına eşitse yeni fiyat** *( Must · KURAL-F2 )*

```gherkin
Senaryo: Sınırda fiyat
    Diyelim ki fiyat 08:00'den itibaren 450,00 TL, 09:00:00'dan itibaren 455,00 TL
    Eğer ki brüt tartım tam 09:00:00'da yapılırsa
    O zaman birim fiyat 455,00 TL olur
```

**KK-20 — Fiyat yoksa bekler, gelince günün ilk fiyatıyla fiyatlanır** *( Must · KURAL-F3 )*

```gherkin
Senaryo: Fiyat girilmeden yapılan tartım
    Diyelim ki 15.09.2026 için hiç fiyat yok
    Ve teslimat 07:00'de tartılmış
    Eğer ki kalite sonucu sınıf 1 olarak girilirse
    O zaman teslimat "FIYAT_BEKLIYOR" olur ve tutarı boştur

Senaryo: Günün ilk fiyatı gelir
    Diyelim ki 07:00'de tartılan sınıf 1 teslimat "FIYAT_BEKLIYOR"
    Eğer ki yönetici 08:00'den geçerli 440,00 TL fiyat girerse
    O zaman teslimat kendiliğinden "FIYATLANDI" olur ve birim fiyatı 440,00 TL olur

Senaryo: Sonraki fiyat sürümü fiyatlanmış teslimatı etkilemez
    Diyelim ki teslimat günün ilk fiyatıyla 440,00 TL'den fiyatlanmış
    Eğer ki yönetici 12:00'den geçerli 460,00 TL girerse
    O zaman teslimatın birim fiyatı 440,00 TL kalır

Senaryo: Başka sınıfın fiyatı bekleyeni fiyatlamaz
    Diyelim ki 15.09 için yalnızca sınıf 1 fiyatları var
    Ve bir teslimat 07:30'da tartılmış
    Eğer ki kalitesi sınıf 2 olarak (kapalı %20) girilirse
    O zaman teslimat "FIYAT_BEKLIYOR" kalır
```

**KK-21 — Gece yarısı ve saat dilimi sınırı** *( Must · KURAL-G1, KURAL-F2 )*

```gherkin
Senaryo: Gece yarısından önceki tartım ertesi günün fiyatını almaz
    Diyelim ki yalnızca 16.09.2026 için 500,00 TL fiyat var
    Ve teslimat 15.09.2026 23:59:59'da tartılmış
    Eğer ki kalite sonucu sınıf 1 olarak girilirse
    O zaman teslimat "FIYAT_BEKLIYOR" olur (16'sının fiyatını almaz)

Senaryo: Günün fiyatı sonradan gelir
    Diyelim ki 15.09.2026 23:59:59'da tartılan teslimat "FIYAT_BEKLIYOR"
    Eğer ki 15.09 için 450,00 TL fiyat girilirse
    O zaman teslimat 450,00 TL ile fiyatlanır

Senaryo taslağı: Tartım anının hangi güne düştüğü
    Diyelim ki 15.09 için 450,00 TL, 16.09 için 500,00 TL fiyat var
    Ve teslimat <zaman> zamanında tartılmış
    Eğer ki kalite sonucu sınıf 1 olarak girilirse
    O zaman birim fiyat <fiyat> TL olur

    Örnekler:
      | zaman                                    | fiyat  |
      | 2026-09-16T00:00:00+03:00                | 500,00 |
      | 2026-09-15T21:00:00Z (UTC = 16.09 00:00) | 500,00 |
      | 2026-09-15T23:30:00 (saat dilimi yok)    | 450,00 |
```

**KK-22 — Fiyat girişi doğrulaması** *( Must · KURAL-F1 )*

```gherkin
Senaryo taslağı: Fiyat doğrulama
    Eğer ki yönetici sınıf "<sinif>" için "<fiyat>" fiyat girerse
    O zaman yanıt kodu <kod> olur
    Örnekler:
      | fiyat | sinif | kod |
      | 0     | 1     | 400 |
      | -1    | 1     | 400 |
      | 450   | 4     | 400 |
      | x     | 1     | 400 |
      | 0.01  | 3     | 201 |
```

**KK-22b — Geriye dönük fiyat sürümü girilemez** *( Should · KURAL-F1 )*

```gherkin
Senaryo taslağı: Sırası bozuk fiyat sürümü
    Diyelim ki 15.09 için 10:00'dan geçerli fiyat var
    Eğer ki geçerlilik başlangıcı <başlangıç> olan yeni fiyat girilmek istenirse
    O zaman yanıt kodu <kod> ve hata kodu <hata> olur

    Örnekler:
      | başlangıç                        | kod | hata                  |
      | 15.09 09:00 (son sürümden önce)  | 409 | FIYAT_SIRASI_GECERSIZ |
      | 15.09 10:00 (son sürümle aynı)   | 409 | FIYAT_SIRASI_GECERSIZ |
      | 16.09 09:00 (başka gün)          | 400 | GECERSIZ_FIYAT        |
```

**KK-22c — Tartımdan sonra girilen güncelleme o teslimatı etkilemez** *( Must · KURAL-F1, KURAL-F2, KURAL-Q5 )*

```gherkin
Senaryo: Başlangıç zamanı verilmeden gün içinde fiyat güncellemesi
    Diyelim ki 15.09 07:00'de 1. sınıf için 450,00 TL girilmiş (günün ilk fiyatı, 00:00'dan geçerli)
    Ve teslimat 09:00'da brüt tartılmış
    Ve yönetici 15:00'te başlangıç vermeden 500,00 TL girmiş (15:00'ten geçerli)
    Eğer ki kalite 16:00'da girilirse
    O zaman teslimat 450,00 TL ile fiyatlanır

Senaryo taslağı: Geriye dönük fiyat sürümü
    Diyelim ki 15.09'un son fiyat sürümü 15:00'ten geçerli
    Eğer ki <giriş> anında <başlangıç>'dan geçerli yeni fiyat girilmek istenirse
    O zaman hata kodu "FIYAT_SIRASI_GECERSIZ" olur

    Örnekler:
      | giriş | başlangıç | neden                                         |
      | 15:30 | 00:00     | son sürümden önce                             |
      | 15:30 | 10:00     | son sürümden önce                             |
      | 17:00 | 16:00     | son sürümden sonra ama giriş anından önce     |

Senaryo: Kalitenin yeniden girilmesi fiyatı değiştirmez
    Diyelim ki teslimat 450,00 TL ile fiyatlanmış ve günün son fiyatı 500,00 TL (15:00'ten)
    Eğer ki kalite 17:00'de yeniden girilirse
    O zaman teslimatın fiyatı 450,00 TL kalır
```

### Onay, depo stoku ve iptal

**KK-23 — Onay, ödemeye esas ağırlığı sınıf stokuna ekler** *( Must · KURAL-O1, KURAL-S1 )*

```gherkin
Senaryo: Stok girişi
    Diyelim ki sınıf 1 (fire sonrası 970,0 kg) ve sınıf 2 (1 000,0 kg) iki teslimat fiyatlanmış
    Ve sınıf 1 teslimatı onaylanmış
    Eğer ki yönetici sınıf 2 teslimatını onaylarsa
    O zaman sınıf 1 stoku 970,0 kg, sınıf 2 stoku 1 000,0 kg, toplam 1 970,0 kg olur
```

**KK-24 — FIYAT_BEKLIYOR teslimat onaylanamaz** *( Must · KURAL-O1, KURAL-F3 )*

```gherkin
Senaryo: Fiyatsız onay
    Diyelim ki teslimat "FIYAT_BEKLIYOR" durumunda
    Eğer ki yönetici onaylamak isterse
    O zaman hata kodu "DURUM_GECERSIZ" olur
```

**KK-25 — Dört göz: kaliteyi giren onaylayamaz** *( Must · KURAL-O1 )*

```gherkin
Senaryo: Aynı kişi
    Diyelim ki kalite sonucunu "hasan" kullanıcısı girmiş
    Eğer ki "hasan" YONETICI rolüyle teslimatı onaylamak isterse
    O zaman yanıt kodu 403 ve hata kodu "DORT_GOZ_IHLALI" olur

Senaryo: Başka yönetici
    Diyelim ki kalite sonucunu "hasan" kullanıcısı girmiş
    Eğer ki "mudur" YONETICI rolüyle teslimatı onaylarsa
    O zaman yanıt kodu 200 olur ve teslimat "ONAYLANDI" olur
```

**KK-26 — Depo kapasitesi sınırı** *( Should · KURAL-S2, KURAL-R3 )*

```gherkin
Senaryo: Kapasite tam dolar
    Diyelim ki depo kapasitesi 1 001 kg ve stokta 1 000,0 kg var
    Eğer ki 1,0 kg'lık teslimat onaylanırsa
    O zaman yanıt kodu 200 olur ve toplam stok tam 1 001,0 kg olur
    Ve stok raporunda doluluk %100,00 görünür

Senaryo: Kapasite aşılır
    Diyelim ki depo kapasitesi 1 001 kg ve stok 1 001,0 kg (depo dolu)
    Eğer ki 1,0 kg'lık bir teslimat daha onaylanmak istenirse
    O zaman hata kodu "DEPO_KAPASITESI_ASILDI" olur
    Ve teslimat "FIYATLANDI" kalır ve stok 1 001,0 kg kalır
```

**KK-27 — Stok çıkışı negatife düşemez** *( Must · KURAL-S3 )*

```gherkin
Senaryo: Stoktan fazla çıkış
    Diyelim ki sınıf 1 stoku 1 000,0 kg
    Eğer ki depo sorumlusu 1 000,1 kg SATIS çıkışı yapmak isterse
    O zaman hata kodu "YETERSIZ_STOK" olur

Senaryo: Stokun tamamı çıkar
    Diyelim ki sınıf 1 stoku 1 000,0 kg
    Eğer ki depo sorumlusu 1 000,0 kg SEVK çıkışı yaparsa
    O zaman sınıf 1 stoku 0 olur

Senaryo taslağı: Geçersiz çıkış isteği
    Diyelim ki sınıf 1 stoku 1 000,0 kg
    Eğer ki <rol> rolü <gerekçe> gerekçesiyle 10 kg çıkış isterse
    O zaman yanıt kodu <kod> olur ve stok değişmez

    Örnekler:
      | rol      | gerekçe | kod |
      | MUHASEBE | SATIS   | 403 |
      | DEPO     | HEDIYE  | 400 |
```

**KK-39 — İptal gerekçesi zorunlu** *( Must · KURAL-I1 )*

```gherkin
Senaryo: Gerekçesiz iptal
    Diyelim ki "TARTILDI" bir teslimat var
    Eğer ki gerekçe boş ya da yalnızca boşluk gönderilirse
    O zaman hata kodu "GEREKCE_ZORUNLU" olur ve teslimat "TARTILDI" kalır

Senaryo: Gerekçeli iptal
    Diyelim ki "TARTILDI" bir teslimat var
    Eğer ki "Yanlış üretici seçildi" gerekçesiyle iptal edilirse
    O zaman teslimat "IPTAL" olur

Senaryo: İkinci iptal
    Diyelim ki teslimat "IPTAL" durumunda
    Eğer ki yeniden iptal edilmek istenirse
    O zaman yanıt kodu 409 olur
```

**KK-40 — Onaylı teslimatı yalnızca yönetici iptal eder, stok düşer** *( Should · KURAL-I2 )*

```gherkin
Senaryo: Kantar görevlisi onaylı teslimatı iptal edemez
    Diyelim ki 1 000,0 kg'lık teslimat onaylanmış
    Eğer ki kantar görevlisi iptal etmek isterse
    O zaman yanıt kodu 403 olur ve stok 1 000,0 kg kalır

Senaryo: Yönetici onaylı teslimatı iptal eder
    Diyelim ki 1 000,0 kg'lık teslimat onaylanmış
    Eğer ki yönetici "Kantar arızası" gerekçesiyle iptal ederse
    O zaman teslimat "IPTAL" olur ve toplam stok 0 olur
```

**KK-40b — Stok çıkmışsa onaylı iptal reddedilir** *( Should · KURAL-I2, KURAL-S3 )*

```gherkin
Senaryo: Satılmış ürünün iptali
    Diyelim ki 1 000,0 kg'lık onaylı teslimatın 500 kg'ı satılmış
    Eğer ki yönetici teslimatı iptal etmek isterse
    O zaman hata kodu "YETERSIZ_STOK" olur ve teslimat "ONAYLANDI" kalır
```

**KK-41 — Ödemedeki teslimat iptal edilemez** *( Must · KURAL-I2, KURAL-P5 )*

```gherkin
Senaryo: Ödemeye bağlı teslimat
    Diyelim ki teslimat hazırlanmış bir ödemede ("ODEMEDE")
    Eğer ki yönetici iptal etmek isterse
    O zaman hata kodu "DURUM_GECERSIZ" olur
```

### Avans, kesintiler ve ödeme

**KK-28 — Ödeme hesabı ve para korunumu** *( Must · KURAL-F4, KURAL-D1, KURAL-D2 )*

```gherkin
Senaryo: Avanssız ödeme
    Diyelim ki üreticinin 970,0 kg sınıf 1 (450,00 TL) onaylı teslimatı var
    Eğer ki muhasebe HAVALE ödemesi hazırlarsa
    O zaman brüt tutar 436 500,00 TL olur
    Ve stopaj 8 730,00 TL (%2), borsa tescil 873,00 TL (%0,2) olur
    Ve net hak ediş ve ödenecek tutar 426 897,00 TL olur
    Ve kesintiler + avans mahsubu + ödenecek = brüt tutar (kuruşu kuruşuna)
```

**KK-28b — Kuruş yuvarlama (yarım yukarı, kalem bazında)** *( Must · KURAL-G2, KURAL-G3 )*

```gherkin
Senaryo: Küsuratlı tutar
    Diyelim ki 1,7 kg × 10,33 TL = 17,561 TL'lik teslimat var
    Eğer ki ödeme hazırlanırsa
    O zaman brüt 17,56 TL, stopaj 0,35 TL (0,3512), borsa 0,04 TL (0,03512), ödenecek 17,17 TL olur
    Ve tüm tutarlar tam iki ondalıklı metin olarak döner (kayan nokta hatası yok)
```

**KK-29 — Avanslar en eskiden başlanarak (FIFO) mahsup edilir** *( Must · KURAL-A1, KURAL-A2 )*

```gherkin
Senaryo: İki avans, yetersiz hak ediş
    Diyelim ki üreticiye 01.03'te 1 000 TL, 01.05'te 10 000 TL avans verilmiş
    Ve 10 000,00 TL brüt (net hak ediş 9 780,00 TL) onaylı teslimatı var
    Eğer ki ödeme hazırlanırsa
    O zaman 1. avanstan 1 000,00 TL, 2. avanstan 8 780,00 TL mahsup edilir
```

**KK-30 — Ödenecek asla negatif olmaz; kalan avans devreder** *( Must · KURAL-A2, KURAL-D2, KURAL-P2 )*

```gherkin
Senaryo: Hak edişin tamamı avansa gider
    Diyelim ki KK-29'daki üreticinin açık avansı hak edişinden büyük
    Eğer ki ödeme hazırlanırsa
    O zaman ödenecek tutar 0,00 TL ve yöntem "MAHSUP" olur

Senaryo: Kalan avans borcu ekstrede görünür
    Diyelim ki MAHSUP ödemesi tamamlanmış
    Eğer ki üreticinin ekstresi istenirse
    O zaman kalan avans borcu 1 220,00 TL görünür

Senaryo: Kalan avans sonraki ödemede mahsup edilir
    Diyelim ki üreticinin 1 220,00 TL kalan avans borcu var
    Eğer ki yeni 10 000,00 TL'lik teslimat için ödeme hazırlanırsa
    O zaman 1 220,00 TL mahsup edilir ve ödenecek 8 560,00 TL olur
```

**KK-31 — Havale için IBAN gerekir** *( Must · KURAL-P2 )*

```gherkin
Senaryo: IBAN'sız üretici
    Diyelim ki üreticinin IBAN'ı yok ve onaylı teslimatı var
    Eğer ki HAVALE ödemesi hazırlanmak istenirse
    O zaman hata kodu "IBAN_YOK" olur ve teslimat "ONAYLANDI" kalır
```

**KK-32 — Nakit ödeme üst sınırı** *( Should · KURAL-P2 )*

```gherkin
Senaryo taslağı: Nakit sınırı (7 000,00 TL; kesinti oranları 0)
    Diyelim ki 8 000,00 TL'lik teslimat ve <avans> TL avans var
    Eğer ki NAKIT ödeme hazırlanırsa
    O zaman yanıt kodu <kod> olur
    Örnekler:
      | avans   | odenecek | kod                        |
      | 1000.00 | 7000.00  | 201                        |
      | 999.99  | 7000.01  | 409 NAKIT_LIMIT_ASILDI     |
```

**KK-33 — Ödemeyi hazırlayan onaylayamaz** *( Must · KURAL-P3 )*

```gherkin
Senaryo: Ödemede dört göz
    Diyelim ki ödemeyi "ayse" hazırlamış
    Eğer ki "ayse" YONETICI rolüyle onaylamak isterse
    O zaman hata kodu "DORT_GOZ_IHLALI" (403) olur

Senaryo taslağı: Onaylanmamış ödemede yapılamayanlar
    Diyelim ki ödeme "HAZIRLANDI" durumunda
    Eğer ki MUHASEBE rolü ödemeyi <işlem> isterse
    O zaman yanıt kodu <kod> olur

    Örnekler:
      | işlem          | kod | neden                     |
      | onaylamak      | 403 | onay yetkisi yöneticinin  |
      | bankaya göndermek | 409 | onaysız ödeme gönderilemez |
```

**KK-34 — Mükerrer ödeme yok** *( Must · KURAL-P1, KURAL-P5 )*

```gherkin
Senaryo: Aynı teslimata ikinci ödeme
    Diyelim ki teslimat bir ödemede
    Eğer ki aynı teslimat için ikinci ödeme hazırlanmak istenirse
    O zaman 409 ile reddedilir

Senaryo: Ödenen teslimat yeniden ödenemez
    Diyelim ki teslimatın ödemesi tamamlanmış ve teslimat "ODENDI"
    Eğer ki aynı teslimat için yeniden ödeme hazırlanmak istenirse
    O zaman yanıt kodu 409 ve hata kodu "DURUM_GECERSIZ" olur

Senaryo: Tamamlanan ödeme iptal edilemez
    Diyelim ki ödeme "TAMAMLANDI"
    Eğer ki ödeme iptal edilmek istenirse
    O zaman hata kodu "DURUM_GECERSIZ" olur
```

**KK-35 — Ödeme iptali teslimatı ve avansı geri bırakır** *( Must · KURAL-P4 )*

```gherkin
Senaryo: Hazırlanmış ödemenin iptali
    Diyelim ki 500 TL avans ödemeye ayrılmış
    Eğer ki muhasebe ödemeyi "IBAN yanlış" açıklamasıyla iptal ederse
    O zaman ödeme "IPTAL", teslimat "ONAYLANDI" olur

Senaryo: Serbest kalan avans yeniden kullanılır
    Diyelim ki 500 TL avansın ayrıldığı ödeme iptal edilmiş
    Eğer ki muhasebe aynı üretici için yeni ödeme hazırlarsa
    O zaman yeni ödeme aynı avanstan 500,00 TL mahsup eder
```

**KK-36 — Başarısız banka gönderimi yeniden denenir** *( Should · KURAL-P3, KURAL-P4 )*

```gherkin
Senaryo: Banka reddi
    Diyelim ki ödeme onaylanıp gönderilmiş
    Eğer ki banka sonucu başarısız dönerse
    O zaman ödeme "BASARISIZ", teslimat "ODEMEDE" kalır

Senaryo: Yeniden deneme
    Diyelim ki ödeme "BASARISIZ" durumunda ve yeniden gönderilmiş
    Eğer ki banka sonucu başarılı dönerse
    O zaman ödeme "TAMAMLANDI", teslimat "ODENDI" olur
```

**KK-37 — Ödenecek teslimat yoksa ödeme hazırlanamaz** *( Must · KURAL-P1 )*

```gherkin
Senaryo: Boş ödeme
    Diyelim ki üreticinin onaylı teslimatı yok
    Eğer ki ödeme hazırlanmak istenirse
    O zaman hata kodu "ODENECEK_TESLIMAT_YOK" olur
```

**KK-38 — Başka üreticinin teslimatı ödenemez** *( Must · KURAL-P1 )*

```gherkin
Senaryo: Yanlış sahiplik
    Diyelim ki teslimat 2 numaralı üreticiye ait
    Eğer ki 1 numaralı üretici için bu teslimatla ödeme hazırlanmak istenirse
    O zaman hata kodu "TESLIMAT_BASKA_URETICININ" olur
```

**KK-45 — Müstahsil makbuzu yalnızca tamamlanan ödeme için** *( Should · KURAL-P6 )*

```gherkin
Senaryo: Tamamlanmamış ödemenin makbuzu
    Diyelim ki ödeme "HAZIRLANDI" durumunda
    Eğer ki makbuz istenirse
    O zaman yanıt kodu 409 olur

Senaryo: Tamamlanan ödemenin makbuzu
    Diyelim ki ödeme "TAMAMLANDI" durumunda
    Eğer ki makbuz istenirse
    O zaman makbuzda üreticinin TCKN'si, teslimatın fiş numarası ve ödenen tutar bulunur
```

### Raporlama, denetim izi, yetki ve parametreler

**KK-42 — Kimliksiz istek 401, yetkisiz rol 403 ve veri değişmez** *( Must · KURAL-G5 )*

```gherkin
Senaryo taslağı: Kimlik ve yetki
    Diyelim ki sistemde hiç fiyat ve üretici yok
    Eğer ki <kimlik> ile <işlem> isteği gönderilirse
    O zaman yanıt kodu <kod> ve hata kodu <hata> olur
    Ve <liste> listesi boş kalır

    Örnekler:
      | kimlik                 | işlem           | kod | hata       | liste   |
      | kimlik başlığı olmadan | üretici kaydı   | 401 | KIMLIK_YOK | üretici |
      | KALITE rolü            | fiyat girme     | 403 | YETKISIZ   | fiyat   |
      | DEPO rolü              | üretici kaydı   | 403 | YETKISIZ   | üretici |
```

**KK-42b — Yetki matrisi: her korumalı işlem × her rol** *( Must · KURAL-G5 )*

```gherkin
Senaryo taslağı: Yetki matrisi (05_Is_Kurallari.md §10)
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
```

**KK-43 — Günlük alım raporu** *( Should · KURAL-R1 )*

```gherkin
Senaryo: 15.09.2026 raporu
    Diyelim ki 15.09'da 1 000,0 kg sınıf 1 (100 TL) ve 1 000,0 kg sınıf 2 (80 TL) onaylı teslimat var
    Ve 1 reddedilen, 1 iptal edilen, 1 onay bekleyen teslimat ve 16.09'da 1 onaylı teslimat var
    Eğer ki 15.09 raporu alınırsa
    O zaman onaylı teslimat sayısı 2, toplam net 2 000,0 kg, brüt tutar 180 000,00 TL olur
    Ve sınıf 1 brüt tutarı 100 000,00 TL, sınıf 2 ödemeye esas 1 000,0 kg olur
    Ve reddedilen 1, iptal 1 olur
```

**KK-44 — Üretici ekstresi** *( Should · KURAL-R2 )*

```gherkin
Senaryo: Ekstre
    Diyelim ki üreticiye 2 000 TL avans verilmiş ve 10 000,00 TL'lik teslimatının ödemesi tamamlanmış
    Eğer ki ekstre alınırsa
    O zaman toplam hak ediş 10 000,00, toplam avans 2 000,00, kalan avans borcu 0 olur
    Ve toplam ödenen 7 780,00 TL olur; 1 teslimat ve 1 ödeme listelenir
```

**KK-46 — Denetim izi** *( Must · KURAL-G4 )*

```gherkin
Senaryo: Teslimat geçmişi
    Diyelim ki bir teslimat açılmış, tartılmış, sınıflandırılmış, fiyatlanmış ve onaylanmış
    Eğer ki teslimat geçmişi istenirse
    O zaman "ac, brut_tartim, dara_tartim, kalite, fiyat, onay" olaylarının hepsi bulunur
    Ve onay olayında kullanıcı "mudur.hasan" ve önceki durum "FIYATLANDI" yazar
```

**KK-47 — Parametre değişikliği ve yetkisi** *( Should · KURAL-D1, KURAL-G5 )*

```gherkin
Senaryo taslağı: Parametre değiştirme reddedilir
    Eğer ki <rol> rolü <değişiklik> isterse
    O zaman yanıt kodu <kod> olur ve parametreler değişmez

    Örnekler:
      | rol      | değişiklik                               | kod |
      | MUHASEBE | stopaj oranını %4 yapmak                 | 403 |
      | YONETICI | bilinmeyen bir parametreyi değiştirmek   | 400 |
      | YONETICI | sınıf eşiklerinin sırasını bozmak        | 400 |

Senaryo: Stopaj oranı değişir
    Diyelim ki YONETICI stopaj oranını %4 yapmış
    Eğer ki brüt 10 000,00 TL'lik yeni bir ödeme hazırlanırsa
    O zaman stopaj 400,00 TL olur
```

**KK-48 — Uçtan uca hasat günü** *( Must · KURAL-K3, KURAL-Q4, KURAL-F2, KURAL-D1, KURAL-A2, KURAL-P6, KURAL-S3 )*

```gherkin
Senaryo: Fatma Yıldız'ın teslimatı sınıflandırılır
    Diyelim ki sınıf 1 fiyatı 07:00'den itibaren 450,00 TL
    Ve 100 çuvallık araç 08:10'da brüt 14 250 kg, 08:40'ta dara 9 100 kg tartılmış (net 5 100,0 kg)
    Eğer ki kalite nem %7,4, yabancı madde %0,8, kapalı %8 girilirse
    O zaman sınıf 1, fire 61,2 kg, ödemeye esas 5 038,8 kg, tutar 2 267 460,00 TL olur

Senaryo: Fatma Yıldız'ın ödemesi hazırlanır
    Diyelim ki Fatma Yıldız'a 50 000 TL avans verilmiş ve 2 267 460,00 TL'lik teslimatı onaylanmış
    Eğer ki ödeme hazırlanırsa
    O zaman stopaj 45 349,20, borsa 4 534,92, avans mahsubu 50 000,00, ödenecek 2 167 575,88 TL olur

Senaryo: Makbuz alınır
    Diyelim ki Fatma Yıldız'ın ödemesi tamamlanmış
    Eğer ki makbuz istenirse
    O zaman yanıt kodu 200 olur

Senaryo: Hasat günü kapanır
    Diyelim ki sınıf 1 stoku 5 038,8 kg
    Eğer ki depo sorumlusu 5 000 kg sevk çıkışı yaparsa
    O zaman sınıf 1 stoku 38,8 kg kalır
```

**KK-53 — Eksik alanlı istek 400 döner, sistem çökmez** *( Must · KURAL-G5 )*

```gherkin
Senaryo taslağı: Eksik alan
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
```

**KK-58 — Teslimat sorgusu üretici, durum ve güne göre süzülür** *( Should · KURAL-R4 )*

```gherkin
Senaryo taslağı: Süzgeçler birlikte uygulanır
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

Senaryo: Sayı olmayan kayıt numarası
    Eğer ki "/teslimatlar/abc" istenirse
    O zaman yanıt 404 ve hata kodu "BULUNAMADI" olur
```

**KK-59 — Hatalı girdi doğru hata koduyla reddedilir ve hiçbir şey değişmez** *( Must · KURAL-G6, KURAL-U1, KURAL-U2, KURAL-K2, KURAL-Q1, KURAL-A1, KURAL-S3, KURAL-P1 )*

```gherkin
Senaryo taslağı: Alan bazında geçersiz değerler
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
```

**KK-60 — Bilinmeyen yol, yanlış yöntem ve bozuk gövde JSON hata döner** *( Should · KURAL-G6 )*

```gherkin
Senaryo taslağı: Arayüz düzeyindeki hatalar
    Eğer ki <istek> gönderilirse
    O zaman yanıt kodu <kod> ve hata kodu <hata> olur
    Ve yanıt gövdesinde "hata_kodu" ve "mesaj" alanları vardır

    Örnekler:
      | istek                                       | kod | hata           |
      | var olmayan bir adres                       | 404 | BULUNAMADI     |
      | DELETE /teslimatlar (desteklenmeyen yöntem) | 405 | GECERSIZ_ISTEK |
      | gövdesi JSON dizi olan POST /ureticiler     | 400 | GECERSIZ_ISTEK |
      | tarih verilmeyen günlük rapor               | 400 | GECERSIZ_ISTEK |
```

**KK-61 — Ekstrede avans bakiyeleri ödeme yaşam döngüsüyle tutarlı** *( Should · KURAL-R2, KURAL-A2, KURAL-P4 )*

```gherkin
Senaryo: Ödeme hazırlanınca avans ayrılır
    Diyelim ki üreticiye 1 000 TL avans verilmiş ve onaylı bir teslimatı var
    Eğer ki ödeme hazırlanırsa
    O zaman kalan avans borcu "1000.00", açık avans bakiyesi "0.00", ayrılmış mahsup "1000.00" olur

Senaryo: Ödeme tamamlanınca mahsup kesinleşir
    Diyelim ki 1 000 TL avansın tamamı hazırlanan ödemeye ayrılmış
    Eğer ki ödeme tamamlanırsa
    O zaman kalan avans borcu, açık avans bakiyesi ve ayrılmış mahsup "0.00" olur
```

**KK-62 — Kullanıcı adı ve şifreyle giriş; rol hesaptan gelir** *( Must · KURAL-G7, KURAL-G5 )*

```gherkin
Senaryo: Doğru şifreyle giriş
    Diyelim ki "kantar.ali" hesabı KANTAR rolüyle tanımlı
    Eğer ki doğru kullanıcı adı ve şifreyle giriş yapılırsa
    O zaman yanıt kodu 201 olur ve oturumun rolü "KANTAR" olur
    Ve yanıtta şifre yer almaz

Senaryo: Rol başlığı oturumdaki rolü değiştiremez
    Diyelim ki "kantar.ali" giriş yapmış
    Eğer ki bu oturumla "X-Rol: YONETICI" başlığı eklenerek parametre güncellenirse
    O zaman yanıt kodu 403 ve hata kodu YETKISIZ olur
    Ve parametreler değişmez

Senaryo taslağı: Hatalı giriş
    Eğer ki <kim> ile giriş yapılırsa
    O zaman yanıt kodu 401 ve hata kodu GIRIS_HATALI olur ve oturum anahtarı verilmez

    Örnekler:
      | kim                         |
      | doğru kullanıcı, yanlış şifre |
      | olmayan bir kullanıcı adı   |

Senaryo: Art arda hatalı denemeden sonra kilit
    Diyelim ki bir hesaba art arda 5 kez yanlış şifre girilmiş
    Eğer ki 5 dakika dolmadan doğru şifreyle giriş yapılırsa
    O zaman yanıt kodu 429 ve hata kodu GIRIS_KILITLI olur

Senaryo: Aynı anda gönderilen denemeler de sınıra sayılır
    Diyelim ki bir hesap için hiç hatalı deneme yok
    Eğer ki aynı anda 20 yanlış şifreli giriş gönderilirse
    O zaman en çok 5 tanesi GIRIS_HATALI, geri kalanı GIRIS_KILITLI alır

Senaryo: Çıkıştan sonra anahtar geçersizdir
    Diyelim ki kullanıcı giriş yapıp çıkış yapmış
    Eğer ki eski anahtarla üretici listesi istenirse
    O zaman yanıt kodu 401 ve hata kodu KIMLIK_YOK olur

Senaryo: Uydurma anahtar reddedilir
    Eğer ki sistemin vermediği bir anahtarla istek yapılırsa
    O zaman yanıt kodu 401 ve hata kodu KIMLIK_YOK olur

Senaryo: Normal çalıştırmada şifresiz başlık kabul edilmez
    Diyelim ki sistem test modu kapalı çalışıyor
    Eğer ki "X-Kullanici" ve "X-Rol: YONETICI" başlıklarıyla üretici kaydedilmek istenirse
    O zaman yanıt kodu 401 ve hata kodu KIMLIK_YOK olur
    Ve hiçbir kayıt oluşmaz
```

**KK-63 — Ödemeler listelenir ve üreticiye ya da duruma göre süzülür** *( Should · KURAL-R2 )*

```gherkin
Senaryo: Ödeme listesi yeniden eskiye sıralanır
    Diyelim ki iki üreticiye birer ödeme hazırlanmış ve ilki tamamlanmış
    Eğer ki ödemeler listelenirse
    O zaman iki ödeme de listede olur ve en yeni ödeme ilk sırada olur

Senaryo taslağı: Süzgeçli liste
    Diyelim ki iki üreticiye birer ödeme hazırlanmış ve ilki tamamlanmış
    Eğer ki ödemeler <suzgec> ile listelenirse
    O zaman listede yalnızca <beklenen> olur

    Örnekler:
      | suzgec                    | beklenen               |
      | ilk üreticinin numarası   | ilk üreticinin ödemesi |
      | durum TAMAMLANDI          | ilk üreticinin ödemesi |
      | durum HAZIRLANDI          | ikinci üreticinin ödemesi |
```

### Durum makineleri, değişmezler ve kalite senaryosu

**KK-49 — Teslimat durum makinesinde geçersiz geçişler** *( Must · KURAL-K5, KURAL-Q5, KURAL-I1 )*

```gherkin
Senaryo taslağı: Geçersiz geçiş (09_Durum_Makineleri.md)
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
```

**KK-50 — Ödeme durum makinesinde geçersiz geçişler** *( Must · KURAL-P3, KURAL-P4 )*

```gherkin
Senaryo taslağı: Ödeme geçersiz geçiş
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
```

**KK-51 — Değişmezler her rastgele girdide korunur (özellik tabanlı; alt durumlar KK-51a–d)** *( Must · KURAL-K3, KURAL-Q4, KURAL-F4, KURAL-D2, KURAL-A2, KURAL-S3 )*

```gherkin
Senaryo taslağı: Değişmezler (her biri en az 40 rastgele örnek)
    Diyelim ki <girdi> rastgele üretilmiş
    Eğer ki bu girdilerle akış çalıştırılırsa
    O zaman <değişmez> her örnekte sağlanır

    Örnekler:
      | girdi                                          | değişmez                                                        |
      | brüt, dara, çuval, nem, yabancı madde, kapalı  | net = brüt − dara − çuval × 0,5; fire ≥ 0; fire + esas = net    |
      | teslimat tutarları ve avanslar                 | brüt = kesintiler + mahsup + ödenecek; ödenecek ≥ 0              |
      | stok giriş ve çıkış dizisi                     | stok hiçbir an negatif olmaz                                     |
      | aynı teslimatın iki yabancı madde değeri       | yabancı madde artınca ödemeye esas ağırlık artmaz (monotonluk)   |
```

**KK-52 — KS-01 Kantar yanıt süresi** *( Should · KS-01 )*

```gherkin
Senaryo: Hasat yoğunluğu (kalite senaryosu KS-01)
    Diyelim ki hasat döneminde art arda 100 araç tartılıyor
    Eğer ki her biri için brüt tartım gönderilirse
    O zaman isteklerin %95'i 500 ms'den kısa sürede yanıtlanır
```

**KK-54 — KS-05 Yeniden başlatınca veri korunur** *( Must · KS-05, KURAL-G4, KURAL-G3 )*

```gherkin
Senaryo: Sunucu kapanıp açılır (kalite senaryosu KS-05)
    Diyelim ki bir üretici, 1 000 TL avans, 450,00 TL fiyat ve onaylı bir teslimat kaydedilmiş
    Eğer ki sunucu kapatılıp yeniden başlatılırsa
    O zaman teslimat "ONAYLANDI" ve tutarı "436500.00" olarak görünür
    Ve stok ve teslimat geçmişi kapanıştan önceki ile aynıdır

Senaryo: Yeniden başlatmadan sonra yeni kayıtlar
    Diyelim ki sunucu, onaylı bir teslimat ve 1 000 TL açık avansla yeniden başlatılmış
    Eğer ki aynı üreticinin yeni bir teslimatı onaylanıp ödeme hazırlanırsa
    O zaman yeni fiş numarası eskisiyle çakışmaz ve ödemede 1 000,00 TL avans mahsup edilir
```

**KK-55 — KS-10 Eşzamanlı stok çıkışı tutarlı kalır** *( Should · KS-10, KURAL-S3 )*

```gherkin
Senaryo: Aynı anda 20 çıkış isteği (kalite senaryosu KS-10)
    Diyelim ki sınıf 1 stoku 1 000,0 kg
    Eğer ki 20 istek aynı anda 100'er kg çıkış yapmaya çalışırsa
    O zaman tam 10 istek 200, 10 istek 409 "YETERSIZ_STOK" alır
    Ve sınıf 1 stoku 0,0 kg olur
```
