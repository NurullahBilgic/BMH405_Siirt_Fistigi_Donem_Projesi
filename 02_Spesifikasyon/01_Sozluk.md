# Sözlük (Alan Terimleri)

> Sözcüksel belirsizliğin (Hafta 4) panzehiri: her terimin projede **tek** anlamı vardır. Kod, test ve belgeler bu adları kullanır.

| Terim | Tanım | Kodda | Not |
|---|---|---|---|
| **Üretici** | Fıstığı teslim eden gerçek kişi; TCKN ile tekildir | `ureticiler`, `uretici_id` | B-01, B-31 |
| **Teslimat** | Bir aracın **bir** kantar girişi. Ayrı fiş numarası taşır | `teslimatlar`, `fis_no` (T-YYYY-NNNNNN) | "Günlük teslimat" diye bir varlık yoktur (B-02) |
| **Brüt** | Dolu aracın kantar ağırlığı (kg) | `brut_kg` | |
| **Dara (araç)** | Boşaltılmış aracın ağırlığı (kg) | `dara_kg` | |
| **Çuval darası** | Çuval başına düşülen ambalaj ağırlığı | `CUVAL_DARA_KG` | B-07 |
| **Net** | brüt − araç darası − çuval adedi × çuval darası (0,1 kg'a yuvarlı) | `net_kg` | |
| **Numune** | Kalite ölçümü için yığından alınan örnek | `kalite` | |
| **Nem** | Numunenin nem oranı (%) | `nem` | |
| **Nem toleransı** | Kesinti uygulanmayan azami nem (%) | `NEM_TOLERANS` | B-09 |
| **Yabancı madde** | Taş, sap, yaprak, toprak oranı (%) | `yabanci_madde` | |
| **Kapalı tane** | Kabuğu açılmamış (çıtlamamış) fıstık; oranı sınıfı belirler | `kapali_oran` | B-11 |
| **Aflatoksin şüphesi** | Küf/aflatoksin belirtisi; varsa ürün alınmaz | `aflatoksin_supheli` | |
| **Sınıf** | 1, 2, 3 ya da RED | `sinif` | |
| **Kesinti oranı** | yabancı madde + max(0, nem − tolerans), yüzde puanı | `kesinti_orani` | |
| **Fire** | net × kesinti oranı / 100 (kg) | `fire_kg` | |
| **Ödemeye esas ağırlık** | net − fire; parası ödenen ve stoka giren ağırlık | `odemeye_esas_kg` | B-26 |
| **Günlük fiyat** | Belirli gün ve sınıf için TL/kg fiyat; gün içinde sürümleri olabilir | `fiyatlar` | B-15 |
| **Geçerlilik başlangıcı** | Bir fiyat sürümünün yürürlüğe girdiği an | `gecerlilik` | |
| **Tartım anı / fiyat anı** | Brüt tartımın zamanı; uygulanacak fiyatı belirler | `brut_zamani` | B-04 |
| **Gün** | Europe/Istanbul takvim günü 00:00:00–23:59:59 | `ISTANBUL` | B-03 |
| **Teslimat tutarı (brüt tutar)** | ödemeye esas ağırlık × birim fiyat | `tutar` | |
| **Onay** | Yöneticinin teslimatı kabul edip stoka alması | `teslimat_onayla` | |
| **Dört göz** | Bir işlemi giren kişi ile onaylayan kişinin farklı olması | `DORT_GOZ_IHLALI` | B-24 |
| **Stok** | Sınıf bazında depodaki ödemeye esas ağırlık | `stok` | |
| **Avans** | Hasattan önce üreticiye verilen, faizsiz, ürün bedelinden düşülen para | `avanslar` | B-20 |
| **Mahsup** | Avansın ürün bedelinden düşülmesi (FIFO) | `avans_mahsuplari` | B-21 |
| **Kalan avans borcu** | Verilen avans − kesinleşmiş mahsup | `kalan_avans_borcu` | |
| **Stopaj** | Gelir vergisi tevkifatı (müstahsil makbuzu) | `STOPAJ_ORANI` | B-17 AÇIK |
| **Borsa tescil ücreti** | Ticaret borsasına ödenen ücret | `BORSA_TESCIL_ORANI` | B-18 AÇIK |
| **Net hak ediş** | brüt − yasal kesintiler | `net_hak_edis` | |
| **Ödenecek tutar** | net hak ediş − avans mahsubu (≥ 0) | `odenecek_tutar` | |
| **Ödeme** | Bir üreticinin bir ya da daha çok onaylı teslimatının tek seferde ödenmesi | `odemeler` | |
| **Ödeme yöntemi** | HAVALE, NAKIT ya da (ödenecek 0 ise) MAHSUP | `yontem` | |
| **Müstahsil makbuzu** | Tamamlanan ödeme için üretici, teslimat, kesinti ve ödeme dökümü | `makbuz` | GİB'e gönderim kapsam dışı |
| **Denetim izi** | Değiştirilemez olay kaydı: kim, hangi rol, ne zaman, önceki → sonraki | `gecmis` | |
| **Parametre** | Koda gömülmeyen, yöneticinin değiştirebildiği değer | `parametreler.py` | ADR-004 |
