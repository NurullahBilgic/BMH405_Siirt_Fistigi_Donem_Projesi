# Mutasyon Testi Raporu

Tarih: 2026-12-22 00:48  
Mutant sayısı: 24 · Öldürülen: 24 · **Mutasyon skoru: %100.0**

Her mutant referans uygulamada tek bir bilinçli hatadır (hocanın 'hatalı sürümleri' gibi). Kara kutu paketi hatayı en az bir testin başarısız olmasıyla yakalarsa mutant 'öldürülmüş' sayılır.

| No | Bilinçli hata | Kural / belirsizlik | Sonuç | Yakalayan ilk test | Süre (sn) |
|---|---|---|---|---|---|
| M01 | Nem red eşiğinde > yerine >= (sınır değer hatası) | KURAL-Q2 / B-10 | ÖLDÜRÜLDÜ | `test_02_kantar_ve_kalite.py::test_KK13_red_esikleri[12.0-0-False-False]` | 9 |
| M02 | Sınıf 1 üst sınırında <= yerine < | KURAL-Q3 / B-11 | ÖLDÜRÜLDÜ | `test_02_kantar_ve_kalite.py::test_KK12_sinif_sinirlari[10.0-1]` | 9 |
| M03 | Nem toleransı hiç uygulanmıyor | KURAL-Q4 / B-09 | ÖLDÜRÜLDÜ | `test_02_kantar_ve_kalite.py::test_KK09_ayni_gun_iki_teslimat_ayri_fis_ayri_fiyat` | 9 |
| M04 | Para yuvarlama yarım-yukarı yerine aşağı | KURAL-G2 / B-16 | ÖLDÜRÜLDÜ | `test_04_avans_odeme.py::test_KK28b_kurus_yuvarlama` | 12 |
| M05 | Tartım anındaki değil günün en son fiyatı uygulanıyor | KURAL-F2 / B-04 | ÖLDÜRÜLDÜ | `test_02_kantar_ve_kalite.py::test_KK09_ayni_gun_iki_teslimat_ayri_fis_ayri_fiyat` | 8 |
| M06 | Çuval darası düşülmüyor | KURAL-K3 / B-07 | ÖLDÜRÜLDÜ | `test_02_kantar_ve_kalite.py::test_KK06_net_agirlik_cuval_darasi_dahil` | 7 |
| M07 | Kantar azami kapasitesinde <= yerine < | KURAL-K2 / B-06 | ÖLDÜRÜLDÜ | `test_02_kantar_ve_kalite.py::test_KK08b_azami_brut_ile_net_hesaplanir[60000-20000-True]` | 8 |
| M08 | Avans mahsubu FIFO yerine LIFO | KURAL-A2 / B-21 | ÖLDÜRÜLDÜ | `test_04_avans_odeme.py::test_KK29_KK30_avans_fifo_mahsup_ve_devir` | 13 |
| M09 | Stopaj yerine borsa oranı kullanılıyor | KURAL-D1 / B-17 | ÖLDÜRÜLDÜ | `test_04_avans_odeme.py::test_KK28_odeme_hesabi_ve_para_korunumu` | 12 |
| M10 | Teslimat onayında dört göz kontrolü yok | KURAL-O1 / B-24 | ÖLDÜRÜLDÜ | `test_03_fiyat_onay_stok.py::test_KK25_dort_goz_kaliteyi_giren_onaylayamaz` | 11 |
| M11 | Depo kapasitesi kontrolü yok | KURAL-S2 / B-27 | ÖLDÜRÜLDÜ | `test_03_fiyat_onay_stok.py::test_KK26_depo_kapasitesi_siniri` | 11 |
| M12 | Stok negatife düşebiliyor | KURAL-S3 / B-28 | ÖLDÜRÜLDÜ | `test_03_fiyat_onay_stok.py::test_KK27_stok_cikisi_negatife_dusemez` | 12 |
| M13 | Nakit üst sınırında > yerine >= | KURAL-P2 / B-22 | ÖLDÜRÜLDÜ | `test_04_avans_odeme.py::test_KK32_nakit_odeme_ust_siniri[1000.00-201]` | 13 |
| M14 | Mükerrer üretici kontrolü yok | KURAL-U3 / B-01 | ÖLDÜRÜLDÜ | `test_01_uretici_ve_yetki.py::test_KK03_mukerrer_tckn` | 3 |
| M15 | TCKN 11. hane kontrolü yok | KURAL-U2 | ÖLDÜRÜLDÜ | `test_01_uretici_ve_yetki.py::test_KK02_gecersiz_tckn_reddedilir` | 4 |
| M16 | Ödeme onayında dört göz kontrolü yok | KURAL-P3 / B-24 | ÖLDÜRÜLDÜ | `test_04_avans_odeme.py::test_KK33_hazirlayan_onaylayamaz` | 13 |
| M17 | Aflatoksin şüphesi reddettirmiyor | KURAL-Q2 | ÖLDÜRÜLDÜ | `test_02_kantar_ve_kalite.py::test_KK13_red_esikleri[6-0-True-True]` | 10 |
| M18 | Yabancı madde red eşiğinde > yerine >= | KURAL-Q2 / B-10 | ÖLDÜRÜLDÜ | `test_02_kantar_ve_kalite.py::test_KK13_red_esikleri[6-10.0-False-False]` | 9 |
| M19 | Fire binde olarak hesaplanıyor | KURAL-Q4 | ÖLDÜRÜLDÜ | `test_02_kantar_ve_kalite.py::test_KK14_fire_kesintisi` | 9 |
| M20 | Ödenecek 0 iken yöntem MAHSUP olmuyor | KURAL-P2 / B-21 | ÖLDÜRÜLDÜ | `test_04_avans_odeme.py::test_KK29_KK30_avans_fifo_mahsup_ve_devir` | 12 |
| M21 | IBAN sağlama (mod-97) kontrolü yok | KURAL-U4 | ÖLDÜRÜLDÜ | `test_01_uretici_ve_yetki.py::test_KK04_iban_dogrulamasi` | 3 |
| M22 | Kantar görevlisi teslimat onaylayabiliyor (yetki) | KURAL-G5 / §10 / B-24 | ÖLDÜRÜLDÜ | `test_01_uretici_ve_yetki.py::test_KK42b_yetki_matrisi[KANTAR-teslimat_onay]` | 4 |
| M23 | Sınıf 2 üst sınırında <= yerine < | KURAL-Q3 / B-11 | ÖLDÜRÜLDÜ | `test_02_kantar_ve_kalite.py::test_KK12_sinif_sinirlari[25.0-2]` | 8 |
| M24 | Asgari net ağırlık kontrolü yok | KURAL-K3 / B-06 | ÖLDÜRÜLDÜ | `test_02_kantar_ve_kalite.py::test_KK07_tartim_sinirlari[10000-9999.1-0-False]` | 7 |

## Geçmiş: paket nasıl güçlendi?

| Ölçüm | Skor | Hayatta kalan | Yapılan |
|---|---|---|---|
| 1 | 22/24 (%91,7) | M07 kantar azamisi sınırı, M22 kantar görevlisinin onay yetkisi | Azami brütün kendisi (60 000 kg) yalnızca reddedilmeme açısından sınanıyordu, net hesabı doğrulanmıyordu → **KK-08b**; yetki testi 8 işlemden yalnızca bazılarını deniyordu → **KK-42b** (8 işlem × 5 rol tam matris) |
| 2 | 24/24 (%100) | — | — |

Ders: testlerin hepsinin geçmesi, hata yakalayacakları anlamına gelmez (Hafta 11). Hocanın gizli testlerinin 1/3'ü Hafta 13'te açılınca, onların yakaladığı hata türleri yeni mutant olarak buraya eklenecek.

Yeniden üretmek için: `python mutasyon/mutasyon_testi.py` (04_Dogrulama_Paketi klasöründen).
