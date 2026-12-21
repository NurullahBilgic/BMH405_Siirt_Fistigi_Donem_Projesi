# Aktörler ve Kullanım Senaryoları

> Hafta 5: Aktör, sistemle etkileşen **rol**dür (kişi değil). Kullanım senaryosu, aktörün bir amaca ulaşmak için sistemle yaptığı etkileşimlerin hikâyesidir; ana akış + alternatif akışlar (Cockburn numaralandırması: 3a = 3. adımın alternatifi).

## 1. Aktörler

| Aktör | Tür | Amaçları |
|---|---|---|
| Kantar görevlisi (KANTAR) | Birincil | Üretici kaydı, teslimat açma, brüt/dara tartımı, onay öncesi iptal |
| Kalite uzmanı (KALITE) | Birincil | Numune sonuçlarını girmek |
| Yönetici (YONETICI) | Birincil | Fiyat girmek, teslimat ve ödeme onayı, parametre, onaylı iptal |
| Muhasebe (MUHASEBE) | Birincil | Avans, ödeme hazırlama/gönderme/sonuç, üretici kaydı |
| Depo sorumlusu (DEPO) | Birincil | Stok çıkışı, stok izleme |
| Üretici | Dolaylı (sahne dışı) | Adil ödeme; sistemi doğrudan kullanmaz |
| Banka, GİB e-Müstahsil, Ticaret borsası | Destekleyici dış sistem | Sistem yalnızca döküm üretir; banka sonucu muhasebe aracılığıyla girer (bkz. kapsam diyagramı) |
| Kantar cihazı, SMS servisi | Gelecek sürümdeki dış sistem | Bu sürümde bağlantı yok: ağırlık elle girilir, bildirim gönderilmez (Could) |

## 2. Kullanım senaryoları listesi

| No | Ad | Birincil aktör | Kurallar | Kabul kriterleri |
|---|---|---|---|---|
| KS-U1 | Üreticiyi kaydet | Kantar görevlisi | U1–U5 | KK-01..05 |
| KS-U2 | Teslimatı tart | Kantar görevlisi | K1–K5 | KK-06..11 |
| KS-U3 | Kaliteyi sınıflandır | Kalite uzmanı | Q1–Q5, F2–F4 | KK-12..17 |
| KS-U4 | Günlük fiyatı gir | Yönetici | F1–F3 | KK-18..22b |
| KS-U5 | Teslimatı onayla | Yönetici | O1, S1, S2 | KK-23..26 |
| KS-U6 | Avans ver | Muhasebe | A1 | KK-29 |
| KS-U7 | Üreticiye ödeme yap | Muhasebe (+ Yönetici onayı) | A2, D1, D2, P1–P6 | KK-28..38, 45 |
| KS-U8 | Stok çıkışı yap | Depo sorumlusu | S3 | KK-27 |
| KS-U9 | Teslimatı iptal et | Kantar / Yönetici | I1, I2 | KK-39..41 |
| KS-U10 | Rapor al | Herkes | R1–R3 | KK-43, 44 |

## 3. Ayrıntılı senaryolar

### KS-U2 Teslimatı tart
- **Birincil aktör:** Kantar görevlisi · **Paydaşlar ve ilgileri:** Üretici (doğru ağırlık), şoför (kısa bekleme), yönetici (kayıp yok)
- **Ön koşul:** Üretici kayıtlı ve AKTIF. · **Başarı garantisi (son koşul):** Teslimat TARTILDI, net ağırlık kayıtlı, denetim izinde iki tartım olayı var.
- **Tetikleyici:** Araç kantara gelir.

**Ana akış**
1. Görevli üreticiyi TCKN/ad ile bulur, plakayı girer; sistem teslimatı ACIK durumunda açar ve fiş numarası verir.
2. Dolu araç tartılır; görevli brüt ağırlığı girer. Sistem brütü ve **tartım anını** kaydeder (bu an fiyat anıdır), durum BRUT_TARTILDI.
3. Araç boşaltılır, boş araç tartılır; görevli dara ağırlığını ve çuval adedini girer.
4. Sistem neti hesaplar (brüt − dara − çuval × 0,5 kg), durum TARTILDI; fiş numarası ve net görünür.

**Alternatif akışlar**
- **1a.** Üretici kayıtlı değil → KS-U1 çalıştırılır, 1'e dönülür.
- **1b.** Üretici PASIF → sistem `URETICI_PASIF` ile reddeder; görevli yöneticiye yönlendirir.
- **2a.** Girilen brüt ≤ 0 ya da kantar kapasitesinin (60 000 kg) üstünde → `GECERSIZ_TARTIM`; görevli tartımı tekrarlar.
- **3a.** Dara ≥ brüt, net < 1 kg ya da çuval adedi negatif → `GECERSIZ_TARTIM`; teslimat BRUT_TARTILDI kalır.
- **3b.** Dara zamanı brüt zamanından önce (saat hatası) → `GECERSIZ_TARTIM`.
- **3c.** Görevli yanlış değer girdiğini sonradan fark eder → KS-U9 ile gerekçeli iptal + yeni teslimat (tartım düzenlenmez; B-08).
- **\*a.** Aynı üretici aynı gün yeniden gelir → **yeni teslimat** açılır (ayrı fiş, kendi tartım anının fiyatı; B-02).

### KS-U3 Kaliteyi sınıflandır
- **Ön koşul:** Teslimat TARTILDI (ya da FIYAT_BEKLIYOR/FIYATLANDI — onaydan önce yeniden ölçüm).
- **Son koşul:** Sınıf, fire, ödemeye esas ağırlık kayıtlı; fiyat varsa tutar hesaplı.

**Ana akış**
1. Uzman numuneden nem, yabancı madde, kapalı oran ve aflatoksin şüphesini girer.
2. Sistem red koşullarını denetler; yoksa kapalı orana göre sınıfı belirler.
3. Sistem fireyi ve ödemeye esas ağırlığı hesaplar.
4. Sistem brüt tartım anında geçerli o sınıfın fiyatını bulur, tutarı hesaplar; durum FIYATLANDI.

**Alternatif akışlar**
- **1a.** Değer 0–100 dışında ya da sayı değil → `GECERSIZ_KALITE`, durum değişmez.
- **2a.** Red koşulu var (nem > %12, ym > %10, kapalı > %50, aflatoksin) → durum REDDEDILDI; ürün iade edilir; stok/ödeme oluşmaz.
- **4a.** O gün o sınıf için fiyat yok → durum FIYAT_BEKLIYOR; fiyat girilince otomatik FIYATLANDI (günün ilk fiyatı).
- **4b.** Tartımdan sonra fiyat değişmiş → değişiklik dikkate alınmaz; tartım anındaki fiyat kullanılır (B-04).

### KS-U5 Teslimatı onayla
- **Ön koşul:** Teslimat FIYATLANDI. · **Son koşul:** ONAYLANDI; ödemeye esas ağırlık sınıf stokuna eklendi.

1. Yönetici onay bekleyen teslimatları listeler ve birini onaylar.
2. Sistem dört göz kuralını (kaliteyi giren ≠ onaylayan) ve depo kapasitesini denetler.
3. Sistem stoku artırır ve onayı denetim izine yazar.

- **1a.** Teslimat FIYAT_BEKLIYOR/REDDEDILDI → `DURUM_GECERSIZ`.
- **2a.** Yönetici kaliteyi kendisi girmiş → `DORT_GOZ_IHLALI`; başka yönetici onaylar.
- **2b.** Kapasite aşılıyor → `DEPO_KAPASITESI_ASILDI`; teslimat FIYATLANDI kalır; depo çıkışı sonrası yeniden denenir.

### KS-U7 Üreticiye ödeme yap
- **Birincil aktör:** Muhasebe · **Destekleyici:** Yönetici (onay), banka (dışarıda)
- **Ön koşul:** Üreticinin ONAYLANDI ve başka ödemede olmayan teslimatı var. · **Son koşul (başarı):** Ödeme TAMAMLANDI, teslimatlar ODENDI, mahsuplar kesin, makbuz alınabilir; para korunumu sağlanmış.

1. Muhasebe üreticiyi ve yöntemi seçip ödeme hazırlar (isteğe bağlı teslimat listesiyle).
2. Sistem brüt toplamı, stopaj/borsa/SGK kesintilerini, FIFO avans mahsubunu ve ödenecek tutarı hesaplar; teslimatlar ODEMEDE olur, avans payları bu ödemeye ayrılır.
3. Yönetici ödemeyi onaylar (hazırlayan ≠ onaylayan).
4. Muhasebe havale talimatını bankaya gönderir (sistem dışı) ve ödemeyi GONDERILDI yapar.
5. Banka sonucu gelince muhasebe "başarılı" girer; ödeme TAMAMLANDI, teslimatlar ODENDI.
6. Muhasebe müstahsil makbuzunu alır ve üreticiye verir.

- **1a.** Onaylı teslimat yok → `ODENECEK_TESLIMAT_YOK`. **1b.** Listede başka üreticinin teslimatı → `TESLIMAT_BASKA_URETICININ`.
- **2a.** Avans hak edişten büyük → ödenecek 0, yöntem MAHSUP, kalan avans devreder (adım 4–5 yine yapılır, banka işlemi yoktur).
- **2b.** HAVALE ama IBAN yok → `IBAN_YOK`. **2c.** NAKIT ve tutar > 7 000 TL → `NAKIT_LIMIT_ASILDI`.
- **3a.** Hazırlayan onaylamaya çalışır → `DORT_GOZ_IHLALI`.
- **5a.** Banka reddeder → BASARISIZ; düzeltilip yeniden gönderilir (4'e dön) ya da iptal edilir.
- **\*a.** HAZIRLANDI/ONAYLANDI/BASARISIZ iken iptal → teslimatlar ONAYLANDI'ya, avans payları geri döner. GONDERILDI/TAMAMLANDI iken iptal edilemez.

### KS-U9 Teslimatı iptal et
1. Görevli teslimatı seçer, gerekçe yazar. 2. Sistem durumu ve yetkiyi denetler, IPTAL yapar, izine yazar.
- **1a.** Gerekçe boş → `GEREKCE_ZORUNLU`.
- **2a.** Teslimat ONAYLANDI → yalnızca yönetici; stok yetmezse `YETERSIZ_STOK`; yeterse stok ters kayıtla düşer.
- **2b.** ODEMEDE/ODENDI/REDDEDILDI/IPTAL → `DURUM_GECERSIZ`.

## 4. Sequence diyagramı — KS-U7 (Mermaid)

```mermaid
sequenceDiagram
  actor M as Muhasebe
  actor Y as Yönetici
  participant S as Sistem
  participant B as Banka (dış)
  M->>S: POST /odemeler {uretici_id, yontem}
  S->>S: brüt, kesintiler, FIFO mahsup, ödenecek
  S-->>M: 201 HAZIRLANDI (teslimatlar ODEMEDE)
  Y->>S: POST /odemeler/{id}/onay
  S-->>Y: 200 ONAYLANDI (hazırlayan ≠ onaylayan)
  M->>B: havale talimatı (sistem dışı)
  M->>S: POST /odemeler/{id}/gonder
  B-->>M: sonuç
  M->>S: POST /odemeler/{id}/sonuc {basarili:true}
  S-->>M: 200 TAMAMLANDI (teslimatlar ODENDI, mahsup kesin)
  M->>S: GET /odemeler/{id}/makbuz
```
