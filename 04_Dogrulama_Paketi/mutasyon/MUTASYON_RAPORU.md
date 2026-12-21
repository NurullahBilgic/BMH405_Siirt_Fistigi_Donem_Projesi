# Mutasyon Testi Raporu

Tarih: 2026-12-22 01:00  
Mutant sayısı: 50 · Öldürülen: 50 · **Mutasyon skoru: %100.0**

Her mutant referans uygulamada tek bir bilinçli hatadır (hocanın 'hatalı sürümleri' gibi). Kara kutu paketi hatayı en az bir testin başarısız olmasıyla yakalarsa mutant 'öldürülmüş' sayılır.

| No | Bilinçli hata | Kural / belirsizlik | Sonuç | Yakalayan ilk test | Süre (sn) |
|---|---|---|---|---|---|
| M01 | Nem red eşiğinde > yerine >= (sınır değer hatası) | KURAL-Q2 / B-10 | ÖLDÜRÜLDÜ | `test_01_uretici_ve_yetki.py::test_KK42b_yetki_matrisi[KANTAR-brut_tartim]` | 5 |
| M02 | Sınıf 1 üst sınırında <= yerine < | KURAL-Q3 / B-11 | ÖLDÜRÜLDÜ | `test_01_uretici_ve_yetki.py::test_KK42b_yetki_matrisi[KALITE-teslimat_onay]` | 5 |
| M03 | Nem toleransı hiç uygulanmıyor | KURAL-Q4 / B-09 | ÖLDÜRÜLDÜ | `test_01_uretici_ve_yetki.py::test_KK42b_yetki_matrisi[KANTAR-brut_tartim]` | 5 |
| M04 | Para yuvarlama yarım-yukarı yerine aşağı | KURAL-G2 / B-16 | ÖLDÜRÜLDÜ | `test_01_uretici_ve_yetki.py::test_KK42b_yetki_matrisi[KANTAR-kalite_gir]` | 5 |
| M05 | Tartım anındaki değil günün en son fiyatı uygulanıyor | KURAL-F2 / B-04 | ÖLDÜRÜLDÜ | `test_02_kantar_ve_kalite.py::test_KK09_ayni_gun_iki_teslimat_ayri_fis_ayri_fiyat` | 9 |
| M06 | Çuval darası düşülmüyor | KURAL-K3 / B-07 | ÖLDÜRÜLDÜ | `test_02_kantar_ve_kalite.py::test_KK06_net_agirlik_cuval_darasi_dahil` | 8 |
| M07 | Kantar azami kapasitesinde <= yerine < | KURAL-K2 / B-06 | ÖLDÜRÜLDÜ | `test_02_kantar_ve_kalite.py::test_KK08b_azami_brut_ile_net_hesaplanir[60000-20000-True]` | 9 |
| M08 | Avans mahsubu FIFO yerine LIFO | KURAL-A2 / B-21 | ÖLDÜRÜLDÜ | `test_04_avans_odeme.py::test_KK29_KK30_avans_fifo_mahsup_ve_devir` | 13 |
| M09 | Stopaj yerine borsa oranı kullanılıyor | KURAL-D1 / B-17 | ÖLDÜRÜLDÜ | `test_04_avans_odeme.py::test_KK28_odeme_hesabi_ve_para_korunumu` | 13 |
| M10 | Teslimat onayında dört göz kontrolü yok | KURAL-O1 / B-24 | ÖLDÜRÜLDÜ | `test_03_fiyat_onay_stok.py::test_KK25_dort_goz_kaliteyi_giren_onaylayamaz` | 12 |
| M11 | Depo kapasitesi kontrolü yok | KURAL-S2 / B-27 | ÖLDÜRÜLDÜ | `test_03_fiyat_onay_stok.py::test_KK26_depo_kapasitesi_siniri` | 12 |
| M12 | Stok negatife düşebiliyor | KURAL-S3 / B-28 | ÖLDÜRÜLDÜ | `test_03_fiyat_onay_stok.py::test_KK27_stok_cikisi_negatife_dusemez` | 12 |
| M13 | Nakit üst sınırında > yerine >= | KURAL-P2 / B-22 | ÖLDÜRÜLDÜ | `test_04_avans_odeme.py::test_KK29_KK30_avans_fifo_mahsup_ve_devir` | 14 |
| M14 | Mükerrer üretici kontrolü yok | KURAL-U3 / B-01 | ÖLDÜRÜLDÜ | `test_01_uretici_ve_yetki.py::test_KK03_mukerrer_tckn` | 3 |
| M15 | TCKN 11. hane kontrolü yok | KURAL-U2 | ÖLDÜRÜLDÜ | `test_01_uretici_ve_yetki.py::test_KK02_gecersiz_tckn_reddedilir` | 3 |
| M16 | Ödeme onayında dört göz kontrolü yok | KURAL-P3 / B-24 | ÖLDÜRÜLDÜ | `test_02_kantar_ve_kalite.py::test_KK13_red_esikleri[6-10.0-False-False]` | 10 |
| M17 | Aflatoksin şüphesi reddettirmiyor | KURAL-Q2 | ÖLDÜRÜLDÜ | `test_02_kantar_ve_kalite.py::test_KK12_sinif_sinirlari[25.1-3]` | 10 |
| M18 | Yabancı madde red eşiğinde > yerine >= | KURAL-Q2 / B-10 | ÖLDÜRÜLDÜ | `test_02_kantar_ve_kalite.py::test_KK13_red_esikleri[6-10.0-False-False]` | 11 |
| M19 | Fire binde olarak hesaplanıyor | KURAL-Q4 | ÖLDÜRÜLDÜ | `test_01_uretici_ve_yetki.py::test_KK03_mukerrer_tckn` | 4 |
| M20 | Ödenecek 0 iken yöntem MAHSUP olmuyor | KURAL-P2 / B-21 | ÖLDÜRÜLDÜ | `test_03_fiyat_onay_stok.py::test_KK21_gece_yarisi_siniri` | 12 |
| M21 | IBAN sağlama (mod-97) kontrolü yok | KURAL-U4 | ÖLDÜRÜLDÜ | `test_01_uretici_ve_yetki.py::test_KK04_iban_dogrulamasi` | 3 |
| M22 | Kantar görevlisi teslimat onaylayabiliyor (yetki) | KURAL-G5 / §10 / B-24 | ÖLDÜRÜLDÜ | `test_01_uretici_ve_yetki.py::test_KK42b_yetki_matrisi[KANTAR-teslimat_onay]` | 4 |
| M23 | Sınıf 2 üst sınırında <= yerine < | KURAL-Q3 / B-11 | ÖLDÜRÜLDÜ | `test_02_kantar_ve_kalite.py::test_KK08_kantar_kapasitesi[-5-400]` | 8 |
| M24 | Asgari net ağırlık kontrolü yok | KURAL-K3 / B-06 | ÖLDÜRÜLDÜ | `test_02_kantar_ve_kalite.py::test_KK07_tartim_sinirlari[10000-9999.1-0-False]` | 8 |
| M25 | Fiyat girilince bekleyen teslimatlar fiyatlanmıyor | KURAL-F3 / B-05 | ÖLDÜRÜLDÜ | `test_03_fiyat_onay_stok.py::test_KK20_KK24_fiyat_yoksa_bekler_gelince_fiyatlanir` | 11 |
| M26 | Negatif çuval adedi kabul ediliyor (net şişer) | KURAL-K3 / B-07 | ÖLDÜRÜLDÜ | `test_02_kantar_ve_kalite.py::test_KK07_tartim_sinirlari[10000-9000--1-False]` | 8 |
| M27 | Geriye dönük fiyat sürümü engellenmiyor | KURAL-F1 / B-15 | ÖLDÜRÜLDÜ | `test_03_fiyat_onay_stok.py::test_KK22b_geriye_donuk_fiyat_surumu_reddedilir` | 11 |
| M28 | Sıfır fiyat kabul ediliyor | KURAL-F1 | ÖLDÜRÜLDÜ | `test_03_fiyat_onay_stok.py::test_KK22_fiyat_dogrulama[0-1-400]` | 11 |
| M29 | Dara zamanı brüt zamanından önce olabiliyor | KURAL-K4 / B-03 | ÖLDÜRÜLDÜ | `test_02_kantar_ve_kalite.py::test_KK10_dara_bruttan_once_olamaz` | 8 |
| M30 | PASİF üretici için teslimat açılabiliyor | KURAL-U5 | ÖLDÜRÜLDÜ | `test_01_uretici_ve_yetki.py::test_KK05_pasif_uretici_teslimat_acamaz` | 4 |
| M31 | İptal gerekçesi zorunlu değil | KURAL-I1 / B-32 | ÖLDÜRÜLDÜ | `test_03_fiyat_onay_stok.py::test_KK39_iptal_gerekcesi_zorunlu` | 12 |
| M32 | Onaylı teslimat iptalinde stok ters kaydı yapılmıyor | KURAL-I2 / B-32 | ÖLDÜRÜLDÜ | `test_03_fiyat_onay_stok.py::test_KK40_onayli_teslimat_iptali_stoktan_duser` | 12 |
| M33 | Kantar görevlisi onaylı teslimatı iptal edebiliyor | KURAL-I2 / §10 | ÖLDÜRÜLDÜ | `test_03_fiyat_onay_stok.py::test_KK40_onayli_teslimat_iptali_stoktan_duser` | 12 |
| M34 | Ödeme iptalinde ayrılan avans geri bırakılmıyor | KURAL-P4 / B-21 | ÖLDÜRÜLDÜ | `test_04_avans_odeme.py::test_KK35_odeme_iptali_teslimat_ve_avansi_geri_birakir` | 13 |
| M35 | Ödeme tamamlanınca teslimatlar ODENDI olmuyor | KURAL-P4 / B-35 | ÖLDÜRÜLDÜ | `test_01_uretici_ve_yetki.py::test_KK42b_yetki_matrisi[DEPO-teslimat_onay]` | 8 |
| M36 | Başka üreticinin teslimatı ödemeye alınabiliyor | KURAL-P1 / B-23 | ÖLDÜRÜLDÜ | `test_01_uretici_ve_yetki.py::test_KK42b_yetki_matrisi[DEPO-stok_cikis]` | 7 |
| M37 | IBAN'sız üreticiye havale hazırlanabiliyor | KURAL-P2 / B-22 | ÖLDÜRÜLDÜ | `test_01_uretici_ve_yetki.py::test_KK42b_yetki_matrisi[DEPO-kalite_gir]` | 8 |
| M38 | Tamamlanmamış ödeme için makbuz üretilebiliyor | KURAL-P6 | ÖLDÜRÜLDÜ | `test_02_kantar_ve_kalite.py::test_KK16_gecersiz_kalite_degerleri[nem-100.1]` | 11 |
| M39 | Günlük rapor ödenmiş teslimatları saymıyor | KURAL-R1 / B-29 | ÖLDÜRÜLDÜ | `test_01_uretici_ve_yetki.py::test_KK04b_gecersiz_guncelleme_hicbir_alani_degistirmez` | 8 |
| M40 | Ekstrede kalan avans borcundan mahsup düşülmüyor | KURAL-R2 / B-29 | ÖLDÜRÜLDÜ | `test_01_uretici_ve_yetki.py::test_KK53_eksik_alan_400_doner_sistem_cokmez[/teslimatlar-govde2-KANTAR]` | 8 |
| M41 | Borsa tescil ücreti hesaplanmıyor | KURAL-D1 / B-18 | ÖLDÜRÜLDÜ | `test_01_uretici_ve_yetki.py::test_KK53_eksik_alan_400_doner_sistem_cokmez[/avanslar-govde3-MUHASEBE]` | 8 |
| M42 | Geçerlilik anı = tartım anı iken eski fiyat uygulanıyor | KURAL-F2 / B-04 | ÖLDÜRÜLDÜ | `test_03_fiyat_onay_stok.py::test_KK19_gecerlilik_ani_tartim_anina_esitse_yeni_fiyat` | 11 |
| M43 | O gün fiyat yoksa önceki günün fiyatı kullanılıyor | KURAL-F3 / B-05 | ÖLDÜRÜLDÜ | `test_03_fiyat_onay_stok.py::test_KK21_gece_yarisi_siniri` | 11 |
| M44 | Muhasebe parametre değiştirebiliyor | KURAL-G5 / §10 | ÖLDÜRÜLDÜ | `test_01_uretici_ve_yetki.py::test_KK42b_yetki_matrisi[MUHASEBE-parametre_degistir]` | 7 |
| M45 | Teslimat onayı denetim izine yazılmıyor | KURAL-G4 / B-25 | ÖLDÜRÜLDÜ | `test_02_kantar_ve_kalite.py::test_KK12_sinif_sinirlari[10.0-1]` | 9 |
| M46 | Kalite oranında 100 üstü kabul ediliyor | KURAL-Q1 / B-12 | ÖLDÜRÜLDÜ | `test_01_uretici_ve_yetki.py::test_KK42b_yetki_matrisi[KANTAR-odeme_hazirla]` | 5 |
| M47 | Gönderilmiş ödeme iptal edilebiliyor | KURAL-P3 / B-35 | ÖLDÜRÜLDÜ | `test_01_uretici_ve_yetki.py::test_KK42b_yetki_matrisi[KANTAR-odeme_hazirla]` | 4 |
| M48 | Onaylanmış teslimatın kalitesi yeniden girilebiliyor | KURAL-Q5 / B-33 | ÖLDÜRÜLDÜ | `test_01_uretici_ve_yetki.py::test_KK42b_yetki_matrisi[KANTAR-teslimat_onay]` | 4 |
| M49 | Saat dilimi UTC alınıyor (gün sınırı kayar) | KURAL-G1 / B-03 | ÖLDÜRÜLDÜ | `test_01_uretici_ve_yetki.py::test_KK04_iban_dogrulamasi` | 4 |
| M50 | Avans mahsubu net hak ediş yerine brüt tutar üzerinden | KURAL-A2 / B-21 | ÖLDÜRÜLDÜ | `test_01_uretici_ve_yetki.py::test_KK01_gecerli_tckn_ile_kayit` | 3 |

## Geçmiş: paket nasıl güçlendi?

| Ölçüm | Skor | Hayatta kalan | Yapılan |
|---|---|---|---|
| 1 | 22/24 (%91,7) | M07 kantar azamisi sınırı, M22 kantar görevlisinin onay yetkisi | Azami brütün kendisi (60 000 kg) yalnızca reddedilmeme açısından sınanıyordu, net hesabı doğrulanmıyordu → **KK-08b**; yetki testi 8 işlemden yalnızca bazılarını deniyordu → **KK-42b** (8 işlem × 5 rol tam matris) |
| 2 | 24/24 (%100) | — | — |
| 3 | 26 yeni mutant (M25–M50) eklendi: 25/26 | M26 (ilk hâli) | İnceleme: **eşdeğer mutant** — değişen satırın etkisi alan katmanındaki aynı filtreyle siliniyordu; hiçbir test yakalayamaz, çünkü davranış değişmemişti. Gerçek bir hatayla (negatif çuval adedi) değiştirildi |
| 4 | 50/50 (%100) | — | — |

Ders: testlerin hepsinin geçmesi, hata yakalayacakları anlamına gelmez (Hafta 11). Hocanın gizli testlerinin 1/3'ü Hafta 13'te açılınca, onların yakaladığı hata türleri yeni mutant olarak buraya eklenecek.

Yeniden üretmek için: `python mutasyon/mutasyon_testi.py` (04_Dogrulama_Paketi klasöründen).
