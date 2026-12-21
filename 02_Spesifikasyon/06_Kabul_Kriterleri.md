# Kabul Kriterleri

> Hafta 5: *"Kabul kriterleri, teslim alırken neye bakacağınızı baştan yazmaktır."* Her kriter dışarıdan gözlenebilir, tek bir olayı sınar, somut değerler ve sınır değerleri içerir (Given-When-Then = Diyelim ki / Eğer ki / O zaman). Gherkin dosyaları: `kabul_kriterleri/*.feature`. Her kriterin kara kutu testi `04_Dogrulama_Paketi` içindedir; eşleme bu belgenin son sütunundadır ve `araclar/belge_uret.py` tarafından otomatik denetlenir.

Toplam **67** kriter · Must: 49 · Should: 18 · Could: 0 · Bu kriterleri sınayan test fonksiyonu: 67 (parametrelerle birlikte 162 test durumu). KK-56 numarası değişiklik talebi provası (DT-2) için ayrılmıştır; prova ana dalda değil `06_Degisiklik_Talebi_Hazirligi/DT-2_prova.diff` içindedir.

| KK | Başlık | MoSCoW | İş kuralları | Belirsizlik | Kara kutu testi |
|---|---|---|---|---|---|
| **KK-01** | Geçerli TCKN ile üretici kaydı | Must | KURAL-U1, KURAL-U2 | B-01, B-31 | `test_01_uretici_ve_yetki.py::test_KK01_gecerli_tckn_ile_kayit` |
| **KK-02** | Geçersiz TCKN reddedilir | Must | KURAL-U2 | B-01 | `test_01_uretici_ve_yetki.py::test_KK02_gecersiz_tckn_reddedilir` |
| **KK-03** | Aynı TCKN ile ikinci kayıt yapılamaz | Must | KURAL-U3 | B-01 | `test_01_uretici_ve_yetki.py::test_KK03_mukerrer_tckn` |
| **KK-04** | IBAN doğrulaması (TR, 26 karakter, mod-97) | Must | KURAL-U4 | B-22 | `test_01_uretici_ve_yetki.py::test_KK04_iban_dogrulamasi` |
| **KK-04b** | Geçersiz güncelleme hiçbir alanı değiştirmez (atomiklik) | Must | KURAL-U4, KURAL-U5, KURAL-G5 | B-01 | `test_01_uretici_ve_yetki.py::test_KK04b_gecersiz_guncelleme_hicbir_alani_degistirmez` |
| **KK-05** | PASİF üretici için teslimat açılamaz | Should | KURAL-U5 | B-01 | `test_01_uretici_ve_yetki.py::test_KK05_pasif_uretici_teslimat_acamaz` |
| **KK-06** | Net ağırlık çuval darası düşülerek hesaplanır | Must | KURAL-K3 | B-07 | `test_02_kantar_ve_kalite.py::test_KK06_net_agirlik_cuval_darasi_dahil` |
| **KK-07** | Tartım sınır değerleri | Must | KURAL-K2, KURAL-K3 | B-06 | `test_02_kantar_ve_kalite.py::test_KK07_tartim_sinirlari` |
| **KK-08** | Kantar kapasitesi (brüt) | Must | KURAL-K2 | B-06 | `test_02_kantar_ve_kalite.py::test_KK08_kantar_kapasitesi` |
| **KK-08b** | Tam kapasitedeki tartımın neti hesaplanır | Must | KURAL-K2 | B-06 | `test_02_kantar_ve_kalite.py::test_KK08b_azami_brut_ile_net_hesaplanir` |
| **KK-09** | Aynı gün iki teslimat: ayrı fiş, ayrı fiyat | Must | KURAL-K1, KURAL-F2 | B-02, B-04 | `test_02_kantar_ve_kalite.py::test_KK09_ayni_gun_iki_teslimat_ayri_fis_ayri_fiyat` |
| **KK-10** | Dara zamanı brüt zamanından önce olamaz | Should | KURAL-K4 | B-03 | `test_02_kantar_ve_kalite.py::test_KK10_dara_bruttan_once_olamaz` |
| **KK-11** | Tartım sırası ve tek seferlik brüt | Must | KURAL-K2, KURAL-K5 | B-08 | `test_02_kantar_ve_kalite.py::test_KK11_ikinci_brut_tartim_ve_sirasiz_islem` |
| **KK-12** | Sınıf sınırları (kapalı tane oranı) | Must | KURAL-Q3, KURAL-Q2 | B-11, B-12 | `test_02_kantar_ve_kalite.py::test_KK12_sinif_sinirlari` |
| **KK-13** | Red eşikleri (eşiğin kendisi kabul) | Must | KURAL-Q2 | B-10 | `test_02_kantar_ve_kalite.py::test_KK13_red_esikleri` |
| **KK-14** | Fire kesintisi hesabı | Must | KURAL-Q4 | B-09 | `test_02_kantar_ve_kalite.py::test_KK14_fire_kesintisi` |
| **KK-15** | Nem toleransı sınırı | Must | KURAL-Q4 | B-09 | `test_02_kantar_ve_kalite.py::test_KK15_nem_toleransi_siniri` |
| **KK-16** | Geçersiz kalite değerleri reddedilir | Must | KURAL-Q1 | B-12 | `test_02_kantar_ve_kalite.py::test_KK16_gecersiz_kalite_degerleri` |
| **KK-17** | Reddedilen teslimat onaylanamaz, stok/ödeme oluşmaz | Must | KURAL-Q2, KURAL-O1 | B-10, B-14 | `test_02_kantar_ve_kalite.py::test_KK17_reddedilen_teslimat_onaylanamaz_stok_degismez` |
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
| **KK-26** | Depo kapasitesi sınırı | Should | KURAL-S2, KURAL-R3 | B-27 | `test_03_fiyat_onay_stok.py::test_KK26_depo_kapasitesi_siniri` |
| **KK-27** | Stok çıkışı negatife düşemez | Must | KURAL-S3 | B-28 | `test_03_fiyat_onay_stok.py::test_KK27_stok_cikisi_negatife_dusemez` |
| **KK-28** | Ödeme hesabı ve para korunumu | Must | KURAL-F4, KURAL-D1, KURAL-D2 | B-17, B-18, B-19 | `test_04_avans_odeme.py::test_KK28_odeme_hesabi_ve_para_korunumu` |
| **KK-28b** | Kuruş yuvarlama (yarım yukarı, kalem bazında) | Must | KURAL-G2, KURAL-G3 | B-16 | `test_04_avans_odeme.py::test_KK28b_kurus_yuvarlama` |
| **KK-29** | Avanslar en eskiden başlanarak (FIFO) mahsup edilir | Must | KURAL-A1, KURAL-A2 | B-20, B-21 | `test_04_avans_odeme.py::test_KK29_KK30_avans_fifo_mahsup_ve_devir` |
| **KK-30** | Ödenecek asla negatif olmaz; kalan avans devreder | Must | KURAL-A2, KURAL-D2, KURAL-P2 | B-21 | `test_04_avans_odeme.py::test_KK29_KK30_avans_fifo_mahsup_ve_devir` |
| **KK-31** | Havale için IBAN gerekir | Must | KURAL-P2 | B-22 | `test_04_avans_odeme.py::test_KK31_havale_icin_iban_gerekir` |
| **KK-32** | Nakit ödeme üst sınırı | Should | KURAL-P2 | B-22 | `test_04_avans_odeme.py::test_KK32_nakit_odeme_ust_siniri` |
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
| **KK-45** | Müstahsil makbuzu yalnızca tamamlanan ödeme için | Should | KURAL-P6 | B-17 | `test_04_avans_odeme.py::test_KK45_makbuz_yalnizca_tamamlanan_odeme_icin` |
| **KK-46** | Denetim izi | Must | KURAL-G4 | B-25 | `test_05_rapor_denetim_parametre.py::test_KK46_denetim_izi` |
| **KK-47** | Parametre değişikliği ve yetkisi | Should | KURAL-D1, KURAL-G5 | B-17, B-34 | `test_05_rapor_denetim_parametre.py::test_KK47_parametre_degisikligi_ve_yetkisi` |
| **KK-48** | Uçtan uca hasat günü | Must | KURAL-K3, KURAL-Q4, KURAL-F2, KURAL-D1, KURAL-A2, KURAL-P6, KURAL-S3 | B-02, B-04, B-07, B-09, B-21 | `test_05_rapor_denetim_parametre.py::test_KK48_uctan_uca_hasat_gunu` |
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
    O zaman yanıt kodu 400 ve hata kodu "GECERSIZ_TCKN" olur
    Ve üretici listesi boş kalır
    Örnekler:
      | tckn        | neden                     |
      | 10000000147 | 11. hane sağlaması bozuk  |
      | 01234567890 | ilk hane 0                |
      | 1234567890  | 10 hane                   |
      | 1234567890a | rakam olmayan karakter    |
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
    Ve üretici için yeni teslimat açılabilir
```

**KK-05 — PASİF üretici için teslimat açılamaz** *( Should · KURAL-U5 )*

```gherkin
Senaryo: Pasif üretici
    Diyelim ki üretici yönetici tarafından "PASIF" yapılmış
    Eğer ki kantar görevlisi bu üretici için teslimat açmak isterse
    O zaman yanıt kodu 409 ve hata kodu "URETICI_PASIF" olur
    Ve üretici yeniden "AKTIF" yapılınca teslimat açılabilir
```

**KK-57 — Geçerli IBAN güncellemesi kaydedilir ve izi tutulur** *( Should · KURAL-U4, KURAL-G4 )*

```gherkin
Senaryo: Üreticinin IBAN'ı değişir
    Diyelim ki IBAN'ı kayıtlı AKTIF bir üretici var
    Eğer ki yönetici IBAN'ı boşluklu ve küçük harfli yazılmış geçerli yeni bir IBAN ile günceller
    O zaman üretici kaydında yeni IBAN boşluksuz ve büyük harfle görünür
    Ve sonraki havale ödemesi yeni IBAN'a hazırlanır
    Ve kooperatif ortaklığı ve telefon değişikliği kaydedilir ve denetim izine yazılır
    Ve IBAN null yapılınca havale "IBAN_YOK" ile reddedilir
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
    Eğer ki dara <dara> kg ve çuval adedi <cuval> girilirse
    O zaman sonuç <sonuc> olur
    Ve reddedilirse hata kodu "GECERSIZ_TARTIM" olur ve teslimat "BRUT_TARTILDI" durumunda kalır
    Örnekler:
      | dara   | cuval | sonuc  | açıklama                  |
      | 9999   | 0     | kabul  | net 1,0 kg = asgari       |
      | 9999.1 | 0     | red    | net 0,9 kg                |
      | 10000  | 0     | red    | dara = brüt               |
      | 10001  | 0     | red    | dara > brüt               |
      | 0      | 0     | red    | dara 0                    |
      | 9000   | 2000  | red    | çuval darası neti eksiltir|
      | 9000   | -1    | red    | negatif çuval             |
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
    O zaman teslimat "TARTILDI" olur ve net 40 000,0 kg hesaplanır
    # Mutasyon testi (M07) bu kriterin eksikliğini ortaya çıkardı; sonradan eklendi.
```

**KK-09 — Aynı gün iki teslimat: ayrı fiş, ayrı fiyat** *( Must · KURAL-K1, KURAL-F2 )*

```gherkin
Senaryo: Aynı üretici aynı gün iki kez gelir (slayt 24 örneği)
    Diyelim ki 15.09.2026 için sınıf 1 fiyatı 08:00'den itibaren 450,00 TL, 13:00'ten itibaren 470,00 TL
    Ve üretici 09:00'da ve 14:00'te net 1 000,0 kg'lık iki teslimat yapmış
    Eğer ki her iki teslimata da sınıf 1 kalite sonucu girilirse
    O zaman iki teslimatın fiş numaraları farklıdır
    Ve birinci teslimatın birim fiyatı 450,00 TL, tutarı 450 000,00 TL olur
    Ve ikinci teslimatın birim fiyatı 470,00 TL, tutarı 470 000,00 TL olur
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
Senaryo: Sırasız ve tekrar eden tartım
    Diyelim ki açık bir teslimat var
    Eğer ki brütten önce dara tartımı gönderilirse
    O zaman hata kodu "DURUM_GECERSIZ" (409) olur
    Eğer ki brüt 5 000 kg girildikten sonra brüt 6 000 kg yeniden gönderilirse
    O zaman hata kodu "DURUM_GECERSIZ" olur ve brüt 5 000 kg kalır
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
    Eğer ki nem %<nem>, yabancı madde %<ym>, aflatoksin şüphesi <afl> girilirse
    O zaman teslimat <sonuc> olur
    Örnekler:
      | nem  | ym   | afl   | sonuc       |
      | 12.0 | 0    | hayır | kabul       |
      | 12.1 | 0    | hayır | REDDEDILDI  |
      | 6    | 10.0 | hayır | kabul       |
      | 6    | 10.1 | hayır | REDDEDILDI  |
      | 6    | 0    | evet  | REDDEDILDI  |
```

**KK-14 — Fire kesintisi hesabı** *( Must · KURAL-Q4 )*

```gherkin
Senaryo: Nem ve yabancı madde kesintisi
    Diyelim ki net 1 000,0 kg
    Eğer ki nem %8,5, yabancı madde %1,5, kapalı %5 girilirse
    O zaman kesinti oranı %3,0 olur          # 1,5 + (8,5 − 7,0)
    Ve fire 30,0 kg, ödemeye esas ağırlık 970,0 kg olur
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
Senaryo: Aflatoksin şüphesi
    Diyelim ki teslimat aflatoksin şüphesiyle "REDDEDILDI" olmuş
    Eğer ki yönetici teslimatı onaylamak isterse
    O zaman hata kodu "DURUM_GECERSIZ" olur
    Ve depo stoku 0 kalır
    Ve bu üretici için ödeme hazırlanmak istenirse hata kodu "ODENECEK_TESLIMAT_YOK" olur
    Ve teslimata yeniden kalite girilemez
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
    Ve 10:30'da tartılan yeni teslimatın birim fiyatı 500,00 TL olur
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
    Ve teslimat 07:00'de tartılıp sınıf 1 olarak sınıflandırılmış
    O zaman teslimat "FIYAT_BEKLIYOR" olur ve tutarı boştur
    Eğer ki yönetici 08:00'den geçerli 440,00 TL fiyat girerse
    O zaman teslimat kendiliğinden "FIYATLANDI" olur ve birim fiyatı 440,00 TL olur
    Ve 12:00'den geçerli 460,00 TL girilse de birim fiyat 440,00 TL kalır
    Ve sınıf 2'ye ait bekleyen teslimat sınıf 1 fiyatıyla fiyatlanmaz
```

**KK-21 — Gece yarısı ve saat dilimi sınırı** *( Must · KURAL-G1, KURAL-F2 )*

```gherkin
Senaryo: Gün sınırı
    Diyelim ki yalnızca 16.09.2026 için 500,00 TL fiyat var
    Eğer ki teslimat 15.09.2026 23:59:59'da tartılırsa
    O zaman teslimat "FIYAT_BEKLIYOR" olur (16'sının fiyatını almaz)
    Ve 15.09 fiyatı 450,00 TL girilince 450,00 TL ile fiyatlanır
    Ve 16.09.2026 00:00:00'da tartılan teslimat 500,00 TL alır
    Ve "2026-09-15T21:00:00Z" (UTC) zamanında tartılan teslimat 16.09 sayılır ve 500,00 TL alır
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
Senaryo: Geçmişe fiyat yazmak
    Diyelim ki 15.09 için 10:00'dan geçerli fiyat var
    Eğer ki 09:00'dan geçerli yeni fiyat girilmek istenirse
    O zaman yanıt kodu 409 ve hata kodu "FIYAT_SIRASI_GECERSIZ" olur
    Ve geçerlilik başlangıcı başka güne düşen fiyat 400 ile reddedilir
    Ve son sürümle aynı başlangıç zamanını taşıyan fiyat da "FIYAT_SIRASI_GECERSIZ" ile reddedilir
```

**KK-22c — Tartımdan sonra girilen güncelleme o teslimatı etkilemez** *( Must · KURAL-F1, KURAL-F2, KURAL-Q5 )*

```gherkin
Senaryo: Başlangıç zamanı verilmeden gün içinde fiyat güncellemesi
    Diyelim ki 15.09 07:00'de 1. sınıf için 450,00 TL girilmiş (günün ilk fiyatı, 00:00'dan geçerli)
    Ve teslimat 09:00'da brüt tartılmış
    Eğer ki yönetici 15:00'te başlangıç vermeden 500,00 TL girerse
    O zaman yeni fiyat 15:00'ten geçerli olur ve 16:00'da girilen kaliteyle teslimat 450,00 TL ile fiyatlanır
    Ve 15:30'da "00:00'dan geçerli" ya da "10:00'dan geçerli" diye girilen fiyat "FIYAT_SIRASI_GECERSIZ" ile reddedilir
    Ve 17:00'de "16:00'dan geçerli" diye girilen fiyat da (son sürümden sonra olsa bile giriş anından önce) reddedilir
    Ve kalite yeniden girilse bile teslimatın fiyatı 450,00 TL kalır
```

### Onay, depo stoku ve iptal

**KK-23 — Onay, ödemeye esas ağırlığı sınıf stokuna ekler** *( Must · KURAL-O1, KURAL-S1 )*

```gherkin
Senaryo: Stok girişi
    Diyelim ki sınıf 1 (fire sonrası 970,0 kg) ve sınıf 2 (1 000,0 kg) iki teslimat fiyatlanmış
    Eğer ki yönetici ikisini de onaylarsa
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
    Ve başka bir yönetici onaylayabilir (200)
```

**KK-26 — Depo kapasitesi sınırı** *( Should · KURAL-S2, KURAL-R3 )*

```gherkin
Senaryo: Kapasite tam dolar, sonra aşılır
    Diyelim ki depo kapasitesi 1 001 kg ve stokta 1 000,0 kg var
    Eğer ki 1,0 kg'lık teslimat onaylanırsa
    O zaman onay başarılı olur (toplam tam 1 001,0 kg)
    Eğer ki bir 1,0 kg'lık teslimat daha onaylanmak istenirse
    O zaman hata kodu "DEPO_KAPASITESI_ASILDI" olur, teslimat "FIYATLANDI" kalır, stok 1 001,0 kg kalır
    Ve stok raporunda kapasite 1 001 kg ve doluluk %100,00 görünür
```

**KK-27 — Stok çıkışı negatife düşemez** *( Must · KURAL-S3 )*

```gherkin
Senaryo: Stok çıkışı
    Diyelim ki sınıf 1 stoku 1 000,0 kg
    Eğer ki depo sorumlusu 1 000,1 kg SATIS çıkışı yapmak isterse
    O zaman hata kodu "YETERSIZ_STOK" olur
    Eğer ki 1 000,0 kg SEVK çıkışı yaparsa
    O zaman sınıf 1 stoku 0 olur
    Ve muhasebe stok çıkışı yapamaz (403); "HEDIYE" gerekçesi reddedilir (400)
```

**KK-39 — İptal gerekçesi zorunlu** *( Must · KURAL-I1 )*

```gherkin
Senaryo: Gerekçesiz iptal
    Diyelim ki "TARTILDI" bir teslimat var
    Eğer ki gerekçe boş ya da yalnızca boşluk gönderilirse
    O zaman hata kodu "GEREKCE_ZORUNLU" olur
    Eğer ki gerekçe "Yanlış üretici seçildi" ile iptal edilirse
    O zaman teslimat "IPTAL" olur ve ikinci iptal 409 ile reddedilir
```

**KK-40 — Onaylı teslimatı yalnızca yönetici iptal eder, stok düşer** *( Should · KURAL-I2 )*

```gherkin
Senaryo: Onay sonrası iptal
    Diyelim ki 1 000,0 kg'lık teslimat onaylanmış
    Eğer ki kantar görevlisi iptal etmek isterse
    O zaman yanıt kodu 403 olur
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
Senaryo: Devreden avans borcu (KK-29'un devamı)
    O zaman ödenecek tutar 0,00 TL ve yöntem "MAHSUP" olur
    Ve ödeme tamamlanınca ekstrede kalan avans borcu 1 220,00 TL görünür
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
    Ve MUHASEBE rolü onaylayamaz (403); onaysız ödeme gönderilemez (409)
```

**KK-34 — Mükerrer ödeme yok** *( Must · KURAL-P1, KURAL-P5 )*

```gherkin
Senaryo: Aynı teslimata ikinci ödeme
    Diyelim ki teslimat bir ödemede
    Eğer ki aynı teslimat için ikinci ödeme hazırlanmak istenirse
    O zaman 409 ile reddedilir
    Ve ödeme tamamlanınca teslimat "ODENDI" olur, yeniden ödenemez, tamamlanan ödeme iptal edilemez
```

**KK-35 — Ödeme iptali teslimatı ve avansı geri bırakır** *( Must · KURAL-P4 )*

```gherkin
Senaryo: Hazırlanmış ödemenin iptali
    Diyelim ki 500 TL avans ödemeye ayrılmış
    Eğer ki muhasebe ödemeyi "IBAN yanlış" açıklamasıyla iptal ederse
    O zaman ödeme "IPTAL", teslimat "ONAYLANDI" olur
    Ve yeni ödeme aynı 500,00 TL avansı yeniden mahsup eder
```

**KK-36 — Başarısız banka gönderimi yeniden denenir** *( Should · KURAL-P3, KURAL-P4 )*

```gherkin
Senaryo: Banka reddi
    Diyelim ki ödeme onaylanıp gönderilmiş
    Eğer ki banka sonucu başarısız dönerse
    O zaman ödeme "BASARISIZ", teslimat "ODEMEDE" kalır
    Eğer ki yeniden gönderilip başarılı dönerse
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
Senaryo: Makbuz
    Diyelim ki ödeme "HAZIRLANDI" durumunda
    Eğer ki makbuz istenirse
    O zaman 409 döner
    Eğer ki ödeme tamamlandıktan sonra makbuz istenirse
    O zaman makbuzda üreticinin TCKN'si, teslimatın fiş numarası ve ödenen tutar bulunur
```

### Raporlama, denetim izi, yetki ve parametreler

**KK-42 — Kimliksiz istek 401, yetkisiz rol 403 ve veri değişmez** *( Must · KURAL-G5 )*

```gherkin
Senaryo: Kimlik ve yetki
    Eğer ki kimlik başlıkları olmadan üretici kaydı gönderilirse
    O zaman yanıt kodu 401 ve hata kodu "KIMLIK_YOK" olur
    Eğer ki KALITE rolü fiyat girmek isterse
    O zaman 403 "YETKISIZ" döner ve fiyat listesi boş kalır
    Eğer ki DEPO rolü üretici kaydetmek isterse
    O zaman 403 döner ve üretici listesi boş kalır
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
    # 8 işlem × 5 rol = 40 durum. Mutasyon testi (M22) sonrası eklendi.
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
Senaryo: Stopaj oranı değişir
    Eğer ki MUHASEBE stopaj oranını değiştirmek isterse 403 döner
    Ve bilinmeyen parametre ya da sınıf eşiklerinin sırasını bozan değer 400 ile reddedilir
    Eğer ki YONETICI stopaj oranını %4 yaparsa
    O zaman 10 000,00 TL'lik yeni ödemenin stopajı 400,00 TL olur
```

**KK-48 — Uçtan uca hasat günü** *( Must · KURAL-K3, KURAL-Q4, KURAL-F2, KURAL-D1, KURAL-A2, KURAL-P6, KURAL-S3 )*

```gherkin
Senaryo: Fatma Yıldız'ın teslimatı
    Diyelim ki Fatma Yıldız'a 50 000 TL avans verilmiş, sınıf 1 fiyatı 07:00'den itibaren 450,00 TL
    Ve 100 çuvallık araç 08:10'da brüt 14 250 kg, 08:40'ta dara 9 100 kg tartılmış (net 5 100,0 kg)
    Eğer ki kalite nem %7,4, yabancı madde %0,8, kapalı %8 girilirse
    O zaman sınıf 1, fire 61,2 kg, ödemeye esas 5 038,8 kg, tutar 2 267 460,00 TL olur
    Eğer ki onaylanıp ödeme hazırlanırsa
    O zaman stopaj 45 349,20, borsa 4 534,92, avans mahsubu 50 000,00, ödenecek 2 167 575,88 TL olur
    Ve ödeme tamamlanınca makbuz alınır; 5 000 kg sevk sonrası sınıf 1 stoku 38,8 kg kalır
```

**KK-53 — Eksik alanlı istek 400 döner, sistem çökmez** *( Must · KURAL-G5 )*

```gherkin
Senaryo taslağı: Eksik alan
    Eğer ki "<yol>" isteği "<eksik>" alanı olmadan gönderilirse
    O zaman yanıt kodu 400 olur ve sistem çalışmaya devam eder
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
Senaryo: Süzgeçlerin birlikte uygulanması
    Diyelim ki A üreticisinin 15 Eylül'de 1 onaylı ve 1 reddedilmiş, 16 Eylül'de 1 onaylı teslimatı var
    Ve B üreticisinin 15 Eylül'de 1 onaylı ve tartılmamış 1 açık teslimatı var
    Eğer ki "uretici_id=A&durum=ONAYLANDI&tarih=2026-09-15" ile sorgulanırsa
    O zaman yalnızca A'nın 15 Eylül'deki onaylı teslimatı döner
    Ve "tarih=2026-09-15" sorgusu açık (tartılmamış) teslimatı içermez
    Ve sayı olmayan bir teslimat numarası 404 "BULUNAMADI" döner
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
Senaryo: Arayüz düzeyindeki hatalar
    Eğer ki var olmayan bir adres istenirse
    O zaman yanıt 404 ve hata kodu "BULUNAMADI" olur
    Ve "DELETE /teslimatlar" isteği 405 ve "GECERSIZ_ISTEK" döner
    Ve gövdesi JSON dizi olan "POST /ureticiler" isteği 400 "GECERSIZ_ISTEK" döner
    Ve "tarih" verilmeyen günlük rapor isteği 400 "GECERSIZ_ISTEK" döner
    Ve her hata yanıtının gövdesinde "hata_kodu" ve "mesaj" alanları vardır
```

**KK-61 — Ekstrede avans bakiyeleri ödeme yaşam döngüsüyle tutarlı** *( Should · KURAL-R2, KURAL-A2, KURAL-P4 )*

```gherkin
Senaryo: Avans borcu, ayrılan ve açık bakiye
    Diyelim ki üreticiye 1 000 TL avans verilmiş ve onaylı bir teslimatı var
    Eğer ki ödeme hazırlanırsa
    O zaman kalan avans borcu "1000.00", açık avans bakiyesi "0.00", ayrılmış mahsup "1000.00" olur
    Ve ödeme tamamlanınca üçü de "0.00" olur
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
Senaryo: Özellikler (hypothesis; her biri 40 rastgele örnek)
    O zaman her tartımda net = brüt − dara − çuval × 0,5 (0,1 kg'a yuvarlı)
    Ve kabul edilen her teslimatta fire ≥ 0 ve fire + ödemeye esas = net ve tutar = esas × fiyat
    Ve her ödemede brüt = kesintiler + mahsup + ödenecek, ödenecek ≥ 0, mahsup ≤ toplam avans
    Ve hiçbir giriş/çıkış dizisinde stok negatif olmaz
    Ve yabancı madde artarsa ödemeye esas ağırlık artmaz (monotonluk)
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
    Diyelim ki sistem test modu kapalı ve bir veri dosyasıyla çalışıyor
    Ve bir üretici, 1 000 TL avans, 450,00 TL fiyat ve onaylı bir teslimat kaydedilmiş
    Eğer ki sistem kapatılıp aynı veri dosyasıyla yeniden başlatılırsa
    O zaman teslimat "ONAYLANDI" ve tutarı "436500.00" olarak görünür
    Ve stok ve denetim izi kapanıştan önceki ile aynıdır
    Ve yeni fiş numarası eskisiyle çakışmaz ve avans yeni ödemede mahsup edilir
```

**KK-55 — KS-10 Eşzamanlı stok çıkışı tutarlı kalır** *( Should · KS-10, KURAL-S3 )*

```gherkin
Senaryo: Aynı anda 20 çıkış isteği (kalite senaryosu KS-10)
    Diyelim ki sınıf 1 stoku 1 000,0 kg
    Eğer ki 20 istek aynı anda 100'er kg çıkış yapmaya çalışırsa
    O zaman tam 10 istek 200, 10 istek 409 "YETERSIZ_STOK" alır
    Ve sınıf 1 stoku 0 olur, hiçbir an negatif olmaz
```
