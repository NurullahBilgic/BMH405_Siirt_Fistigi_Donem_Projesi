# Sınırdaki Örnekler (Örneklerle Spesifikasyon)

> Hafta 5 (Adzic, *Specification by Example*): Kural tek başına yanlış anlaşılır; **sınırdaki somut örnekler** anlaşmayı kesinleştirir. Hafta 10'da sınır değer analizi: hatalar sınırlarda kümelenir — sınırın hemen altı, üstü ve kendisi sınanır. Bu tabloların her satırı bir test durumudur (sütun: *Test*).

## 1. Kalite sınıfı (KURAL-Q3) — net 1 000,0 kg, nem %6, ym %0

| Kapalı oran % | Beklenen sınıf | Neden sınır? | Test |
|---|---|---|---|
| 0,0 | 1 | alt uç | KK-12 |
| 10,0 | **1** | eşiğin kendisi daha iyi (küçük numaralı) sınıfa dahil | KK-12 |
| 10,1 | 2 | eşiğin hemen üstü | KK-12 |
| 25,0 | 2 | | KK-12 |
| 25,1 | 3 | | KK-12 |
| 50,0 | 3 | | KK-12 |
| 50,1 | RED | red eşiği | KK-12 |

## 2. Red eşikleri (KURAL-Q2) — net 1 000,0 kg

| Nem % | Yabancı madde % | Aflatoksin | Sonuç | Test |
|---|---|---|---|---|
| 12,0 | 0 | hayır | kabul | KK-13 |
| 12,1 | 0 | hayır | RED | KK-13 |
| 6 | 10,0 | hayır | kabul (fire 100,0 kg → ödemeye esas 900,0 kg) | KK-13 |
| 6 | 10,1 | hayır | RED | KK-13 |
| 6 | 0 | **evet** | RED | KK-13, KK-17 |

## 3. Nem toleransı ve fire (KURAL-Q4) — net 1 000,0 kg

| Nem % | Ym % | Kesinti oranı | Fire kg | Ödemeye esas kg | Test |
|---|---|---|---|---|---|
| 6,9 | 0 | 0 | 0,0 | 1 000,0 | KK-15 |
| 7,0 | 0 | 0 | 0,0 | 1 000,0 | KK-15 |
| 7,1 | 0 | 0,1 | 1,0 | 999,0 | KK-15 |
| 8,5 | 1,5 | 3,0 | 30,0 | 970,0 | KK-14 |
| 7,4 | 0,8 | 1,2 | 61,2 (net 5 100) | 5 038,8 | KK-48 |

## 4. Tartım (KURAL-K2, K3) — brüt 10 000 kg

| Dara | Çuval | Net | Sonuç | Test |
|---|---|---|---|---|
| 9 999 | 0 | 1,0 | kabul (asgari) | KK-07 |
| 9 999,1 | 0 | 0,9 | red | KK-07 |
| 10 000 | 0 | 0 | red (dara = brüt) | KK-07 |
| 10 001 | 0 | — | red | KK-07 |
| 0 | 0 | — | red (dara 0) | KK-07 |
| 9 000 | 2 000 | 0 | red (çuval darası 1 000 kg) | KK-07 |
| 9 000 | −1 | — | red | KK-07 |

| Brüt | Sonuç | Test |
|---|---|---|
| 60 000 | kabul (kapasitenin kendisi) | KK-08, KK-08b |
| 60 000,1 | red | KK-08 |
| 0 / −5 | red | KK-08 |

## 5. Fiyat seçimi (KURAL-F2, F3, G1) — tarih 15.09.2026, sınıf 1

| Fiyat sürümleri (geçerlilik → fiyat) | Brüt tartım anı | Uygulanan | Neden | Test |
|---|---|---|---|---|
| 08:00→450 ; 10:00→500 (sonradan girildi) | 09:00 | **450** | tartımdan sonraki değişiklik etkilemez | KK-18 |
| aynı | 10:30 | 500 | | KK-18 |
| 08:00→450 ; 09:00→455 | **09:00:00** | **455** | geçerlilik = tartım anı → yeni fiyat | KK-19 |
| 08:00→450 ; 13:00→470 | 09:00 / 14:00 | 450 / 470 | aynı gün iki teslimat | KK-09 |
| (yok) → sonra 08:00→440, 12:00→460 | 07:00 | **440** | o gün fiyat yoksa bekler; günün ilk fiyatı | KK-20 |
| yalnızca 16.09→500 | 15.09 23:59:59 | bekler | gün sınırı | KK-21 |
| 16.09→500 | 16.09 00:00:00 | 500 | | KK-21 |
| 16.09→500 | 15.09T21:00:00**Z** | 500 | UTC 21:00 = İstanbul 00:00 ertesi gün | KK-21 |

## 6. Para (KURAL-G2, D1, A2, P2)

| Durum | Hesap | Sonuç | Test |
|---|---|---|---|
| 970,0 kg × 450,00 | brüt 436 500,00 · stopaj %2 = 8 730,00 · borsa %0,2 = 873,00 | ödenecek 426 897,00 | KK-28 |
| 1,7 kg × 10,33 = 17,561 | brüt 17,56 · stopaj 0,3512→0,35 · borsa 0,03512→0,04 | 17,17 | KK-28b |
| Avans 1 000 (Mart) + 10 000 (Mayıs); brüt 10 000,00 | net hak 9 780,00 → 1 000 + 8 780 | ödenecek 0 (MAHSUP), devreden 1 220,00 | KK-29/30 |
| Sonraki brüt 10 000,00 | net 9 780,00 − 1 220,00 | 8 560,00 | KK-30 |
| Nakit, oranlar 0, brüt 8 000; avans 1 000,00 | ödenecek 7 000,00 | **kabul** (sınırın kendisi) | KK-32 |
| aynı; avans 999,99 | ödenecek 7 000,01 | NAKIT_LIMIT_ASILDI | KK-32 |

## 7. Depo (KURAL-S2, S3)

| Durum | Sonuç | Test |
|---|---|---|
| Kapasite 1 001; stok 1 000,0; +1,0 | kabul (tam dolu, %100,00) | KK-26 |
| aynı; +1,0 daha | DEPO_KAPASITESI_ASILDI | KK-26 |
| Stok 1 000,0; çıkış 1 000,1 | YETERSIZ_STOK | KK-27 |
| Stok 1 000,0; çıkış 1 000,0 | kabul, stok 0 | KK-27 |
