# İzlenebilirlik Matrisi

> Belirsizlik → iş kuralı → kabul kriteri → kara kutu testi → kod. Değişiklik talebinde (Hafta 11) etki analizi bu tablodan başlar: değişen kuralın satırı, dokunulacak testleri ve kod modüllerini gösterir.

## 1. İş kuralı → kabul kriteri → test → kod

| İş kuralı | Kabul kriterleri | Test sayısı | Kod (modül.fonksiyon) |
|---|---|:-:|---|
| KURAL-A1 | KK-29, KK-59 | 2 | alan.avans_mahsubu · servis.avans_ver |
| KURAL-A2 | KK-29, KK-30, KK-48, KK-51, KK-61 | 7 | alan.avans_mahsubu · servis.avans_ver |
| KURAL-D1 | KK-28, KK-47, KK-48 | 3 | alan.yasal_kesintiler · alan.odeme_hesapla |
| KURAL-D2 | KK-28, KK-30, KK-51 | 6 | alan.yasal_kesintiler · alan.odeme_hesapla |
| KURAL-F1 | KK-22, KK-22b, KK-22c | 3 | alan.uygulanacak_fiyat · servis.fiyat_gir |
| KURAL-F2 | KK-09, KK-18, KK-19, KK-21, KK-22c, KK-48 | 6 | alan.uygulanacak_fiyat · servis.fiyat_gir |
| KURAL-F3 | KK-20, KK-24 | 1 | alan.uygulanacak_fiyat · servis.fiyat_gir |
| KURAL-F4 | KK-28, KK-51 | 5 | alan.uygulanacak_fiyat · servis.fiyat_gir |
| KURAL-G1 | KK-21 | 1 | api.py · servis._iz · alan.tl_yuvarla |
| KURAL-G2 | KK-28b | 1 | api.py · servis._iz · alan.tl_yuvarla |
| KURAL-G3 | KK-28b, KK-54 | 2 | api.py · servis._iz · alan.tl_yuvarla |
| KURAL-G4 | KK-46, KK-54, KK-57 | 3 | api.py · servis._iz · alan.tl_yuvarla |
| KURAL-G5 | KK-04b, KK-42, KK-42b, KK-47, KK-53, KK-62 | 13 | api.py · servis._iz · alan.tl_yuvarla |
| KURAL-G6 | KK-59, KK-60 | 2 | api.py · servis._iz · alan.tl_yuvarla |
| KURAL-G7 | KK-62 | 8 | api.py · servis._iz · alan.tl_yuvarla |
| KURAL-I1 | KK-39, KK-49 | 2 | servis.teslimat_iptal |
| KURAL-I2 | KK-40, KK-40b, KK-41 | 3 | servis.teslimat_iptal |
| KURAL-K1 | KK-09 | 1 | alan.net_agirlik · servis.brut_tartim/dara_tartim |
| KURAL-K2 | KK-07, KK-08, KK-08b, KK-11, KK-59 | 5 | alan.net_agirlik · servis.brut_tartim/dara_tartim |
| KURAL-K3 | KK-06, KK-07, KK-48, KK-51 | 7 | alan.net_agirlik · servis.brut_tartim/dara_tartim |
| KURAL-K4 | KK-10 | 1 | alan.net_agirlik · servis.brut_tartim/dara_tartim |
| KURAL-K5 | KK-11, KK-49 | 2 | alan.net_agirlik · servis.brut_tartim/dara_tartim |
| KURAL-O1 | KK-17, KK-23, KK-24, KK-25 | 4 | servis.teslimat_onayla |
| KURAL-P1 | KK-34, KK-37, KK-38, KK-59 | 3 | servis.odeme_hazirla · servis.odeme_islem · durumlar.py |
| KURAL-P2 | KK-30, KK-31, KK-32 | 3 | servis.odeme_hazirla · servis.odeme_islem · durumlar.py |
| KURAL-P3 | KK-33, KK-36, KK-50 | 3 | servis.odeme_hazirla · servis.odeme_islem · durumlar.py |
| KURAL-P4 | KK-35, KK-36, KK-50, KK-61 | 4 | servis.odeme_hazirla · servis.odeme_islem · durumlar.py |
| KURAL-P5 | KK-34, KK-41 | 2 | servis.odeme_hazirla · servis.odeme_islem · durumlar.py |
| KURAL-P6 | KK-45, KK-48 | 2 | servis.odeme_hazirla · servis.odeme_islem · durumlar.py |
| KURAL-Q1 | KK-16, KK-59 | 2 | alan.siniflandir · servis.kalite_gir |
| KURAL-Q2 | KK-12, KK-13, KK-17 | 3 | alan.siniflandir · servis.kalite_gir |
| KURAL-Q3 | KK-12 | 1 | alan.siniflandir · servis.kalite_gir |
| KURAL-Q4 | KK-14, KK-15, KK-48, KK-51 | 7 | alan.siniflandir · servis.kalite_gir |
| KURAL-Q5 | KK-22c, KK-49 | 2 | alan.siniflandir · servis.kalite_gir |
| KURAL-R1 | KK-43 | 1 | servis.gunluk_rapor · servis.uretici_ekstresi |
| KURAL-R2 | KK-44, KK-61, KK-63 | 4 | servis.gunluk_rapor · servis.uretici_ekstresi |
| KURAL-R3 | KK-26 | 1 | servis.gunluk_rapor · servis.uretici_ekstresi |
| KURAL-R4 | KK-58 | 1 | servis.gunluk_rapor · servis.uretici_ekstresi |
| KURAL-S1 | KK-23 | 1 | servis._stok_hareket · servis.stok_cikis |
| KURAL-S2 | KK-26 | 1 | servis._stok_hareket · servis.stok_cikis |
| KURAL-S3 | KK-27, KK-40b, KK-48, KK-51, KK-55, KK-59 | 9 | servis._stok_hareket · servis.stok_cikis |
| KURAL-U1 | KK-01, KK-59 | 2 | servis.uretici_kaydet · dogrulama.py |
| KURAL-U2 | KK-01, KK-02, KK-59 | 3 | servis.uretici_kaydet · dogrulama.py |
| KURAL-U3 | KK-03 | 1 | servis.uretici_kaydet · dogrulama.py |
| KURAL-U4 | KK-04, KK-04b, KK-57 | 3 | servis.uretici_kaydet · dogrulama.py |
| KURAL-U5 | KK-04b, KK-05 | 2 | servis.uretici_kaydet · dogrulama.py |
| KS-01 | KK-52 | 1 | api.py (tüm uç noktalar) |
| KS-05 | KK-54 | 1 | servis._kaydet / _yukle (atomik yazma) |
| KS-10 | KK-55 | 1 | servis.Sistem._kilit (RLock) |

## 2. Belirsizlik → kural → kabul kriteri

| Belirsizlik | Tür | Durum | Kurallar | Kabul kriterleri |
|---|---|---|---|---|
| B-01 | Eksiklik | ÖNERİ | KURAL-U1, KURAL-U3 | KK-01, KK-02, KK-03, KK-04b, KK-05 |
| B-02 | Sözcüksel | ÖNERİ | KURAL-K1 | KK-09, KK-48 |
| B-03 | Sözcüksel | ÖNERİ | KURAL-G1, KURAL-K4 | KK-10, KK-21 |
| B-04 | Eksiklik | ÖNERİ | KURAL-F1, KURAL-F2 | KK-09, KK-18, KK-19, KK-22b, KK-22c, KK-48 |
| B-05 | Eksiklik | ÖNERİ | KURAL-F3 | KK-20, KK-24 |
| B-06 | Eksiklik | ÖNERİ | KURAL-K2, KURAL-K3 | KK-07, KK-08, KK-08b |
| B-07 | Eksiklik | ÖNERİ | KURAL-K3 | KK-06, KK-48 |
| B-08 | Eksiklik | ÖNERİ | KURAL-K5, KURAL-I1, KURAL-G4 | KK-11, KK-39, KK-49 |
| B-09 | Muğlaklık | ÖNERİ | KURAL-Q4 | KK-14, KK-15, KK-48 |
| B-10 | Muğlaklık | ÖNERİ | KURAL-Q2 | KK-13, KK-17 |
| B-11 | Sözcüksel | ÖNERİ | KURAL-Q3 | KK-12 |
| B-12 | Kapsam | ÖNERİ | KURAL-Q1 | KK-12, KK-16, KK-59 |
| B-13 | Eksiklik | AÇIK | KURAL-Q5 | KK-49 |
| B-14 | Sözcüksel | ÖNERİ | KURAL-Q2 | KK-17, KK-43 |
| B-15 | Kapsam | ÖNERİ | KURAL-F1 | KK-22, KK-22b, KK-22c |
| B-16 | Eksiklik | ÖNERİ | KURAL-G2, KURAL-G3 | KK-28b, KK-51 |
| B-17 | Muğlaklık | AÇIK | KURAL-D1 | KK-28, KK-45, KK-47 |
| B-18 | Eksiklik | AÇIK | KURAL-D1 | KK-28 |
| B-19 | Kapsam | AÇIK | KURAL-D1 | KK-28 |
| B-20 | Eksiklik | ÖNERİ | KURAL-A1 | KK-29 |
| B-21 | Eksiklik | ÖNERİ | KURAL-A2, KURAL-D2 | KK-29, KK-30, KK-35, KK-48, KK-51, KK-61 |
| B-22 | Kapsam | AÇIK | KURAL-P2 | KK-04, KK-31, KK-32 |
| B-23 | Eksiklik | ÖNERİ | KURAL-P1, KURAL-P5 | KK-34, KK-37, KK-38 |
| B-24 | Eksiklik | ÖNERİ | KURAL-G5, KURAL-O1, KURAL-P3 | KK-25, KK-33, KK-42, KK-42b, KK-62 |
| B-25 | Muğlaklık | ÖNERİ | KURAL-G4 | KK-46, KK-54, KK-57 |
| B-26 | Sözcüksel | ÖNERİ | KURAL-S1 | KK-23, KK-51, KK-55 |
| B-27 | Eksiklik | ÖNERİ | KURAL-S2 | KK-26 |
| B-28 | Kapsam | ÖNERİ | KURAL-S3 | KK-27 |
| B-29 | Muğlaklık | ÖNERİ | KURAL-R1, KURAL-R2, KURAL-R3 | KK-43, KK-44, KK-58, KK-61 |
| B-30 | Muğlaklık | AÇIK | KS-01 | KK-52 |
| B-31 | Yapısal | AÇIK | KURAL-U1 | KK-01 |
| B-32 | Eksiklik | ÖNERİ | KURAL-I1, KURAL-I2 | KK-39, KK-40, KK-40b, KK-41 |
| B-33 | Gönderim | ÖNERİ | KURAL-O1, KURAL-S1 | KK-23, KK-25 |
| B-34 | Eksiklik | ÖNERİ | KURAL-D1 | KK-47 |
| B-35 | Eksiklik | ÖNERİ | KURAL-P3, KURAL-P4 | KK-35, KK-36, KK-50 |

## 3. Denetim sonucu

✅ Tüm denetimler geçti (her kriterin testi var, her test bir kritere bağlı, her kural en az bir kriterle sınanıyor, her belirsizlik bir kritere bağlı).
