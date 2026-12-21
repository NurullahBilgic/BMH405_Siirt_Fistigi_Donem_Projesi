# Problem Anlayışı

> BMH-405 Yazılım Mühendisliği (Dr. Musa Ataş, 2026–27 Güz) · Dönem Projesi · Hafta 3 Ders 2 slayt 24–27
> Grup: `__________` · Belirtici: `__________` · Doğrulayıcı: `__________` · (üçlü grupsa) Karar kayıtları ve izlenebilirlik sorumlusu: `__________`

## 1. Slayttaki tanım (aynen)

> Bir alım firması ya da kooperatif, üreticilerden fıstık teslim alıyor ve ödeme yapıyor. Sistemin konuları:
> **Üretici kaydı · Kantar tartımı · Kalite sınıflandırması · Günlük fiyat · Avans ve kesintiler · Ödeme · Depo stoku · Raporlama**
>
> *Problem tanımı belgesi: Bugün dağıtılıyor. Bilerek eksik ve yer yer belirsiz yazıldı; tıpkı gerçek bir müşterinin anlatımı gibi. Bu bir hata değil, işin kendisi.*
>
> *Örnek belirsizlik: Aynı üretici aynı gün iki kez teslimat yaparsa ne olur? Tartımdan sonra fiyat değişirse hangi fiyat geçerli?*

> ⚠️ **Eksik girdi:** Derste kâğıt olarak dağıtılan *problem tanımı belgesi* ve Hafta 3'te sözü geçen *sabit arayüz sözleşmesi* bu bilgisayarda bulunamadı. Bu paket o yüzden slayttaki 8 konuyu, slayttaki iki örnek belirsizliği ve gerçek bir Siirt fıstığı alım sürecinin bilgisini temel alır; bilinmeyen her şeyi **ÖNERİ** ya da **AÇIK** diye işaretler (Hafta 4: *"Cevapsız kalan belirsizlik AÇIK diye işaretlenir; asla gizli bir varsayıma dönüşmez."*). Belge elinize geçince `03_Belirsizlik_Kaydi.md`'deki *Cümle* sütununu gerçek cümlelerle eşleştirin; arayüz sözleşmesi geldiğinde yalnızca `05_Uygulama/fistik/api.py` uyarlanır (ADR-002).

## 2. Alanı kendi sözlerimizle anlatmak (Naur: "teoriye sahip olmak")

Siirt fıstığı hasadı Ağustos–Eylül'de, birkaç hafta içinde yoğunlaşır. Üretici (çoğunlukla aile işletmesi) ürününü çuvalla ya da dökme olarak traktör/kamyonla getirir. Alım noktasında:

1. **Kantar:** Dolu araç tartılır (*brüt*), ürün boşaltılır, boş araç tartılır (*dara*). Aradaki fark, çuvalların darası da düşülünce, **net** ağırlıktır.
2. **Kalite:** Yığından numune alınır. Siirt fıstığında değeri en çok belirleyen şey, kabuğu kendiliğinden açılmış (*çıtlak*) tanelerin oranıdır; kapalı (çıtlamamış) tane düşük değerlidir. Ayrıca **nem** (yaş ürün kuruyunca fire verir), **yabancı madde** (taş, sap, yaprak) ve küf/aflatoksin şüphesi kontrol edilir.
3. **Fiyat:** Alıcı her gün, piyasaya (borsa, ihracat talebi) göre sınıf başına kilo fiyatı ilan eder; hasatta fiyat gün içinde bile değişebilir — slayttaki ikinci örnek belirsizlik buradan doğar.
4. **Avans:** Üreticiler yıl boyunca (gübre, ilaçlama, işçilik için) alıcıdan avans alır; hasatta bu avans ürün bedelinden düşülür.
5. **Kesintiler ve ödeme:** Tarım ürünü alımında alıcı **müstahsil makbuzu** düzenler ve yasal kesintileri (gelir vergisi stopajı, borsa tescil ücreti, bazı durumlarda SGK) üreticinin hak edişinden keserek ilgili kurumlara öder. Kalan tutar üreticiye genellikle bankaya havale edilir.
6. **Depo:** Alınan ürün sınıfına göre depolanır; satış/sevk ile çıkar.
7. **Rapor:** Yönetim günlük ne kadar ürün, hangi sınıftan, kaça alındığını; üretici ise kendisine ne kadar borçlu/alacaklı olunduğunu görmek ister.

## 3. Problemin özü (Brooks'un dört zorluğu bu projede)

| Zorluk | Bu projede nerede? | Bizim cevabımız |
|---|---|---|
| **Karmaşıklık** | Belirsiz tanım, birbirine bağlı kurallar (fiyat ↔ tartım anı ↔ sınıf ↔ avans) | 35 kayıtlık belirsizlik kaydı, 43 numaralı iş kuralı, tek doğruluk kaynağı (`05_Is_Kurallari.md`) |
| **Uyum** | Sabit arayüz sözleşmesi, vergi/borsa mevzuatı | Katmanlı mimari (ADR-002), mevzuat oranları parametre (ADR-004) |
| **Değişkenlik** | Hafta 11'de habersiz değişiklik talebi | Parametreler, saf alan fonksiyonları, izlenebilirlik matrisi, olası değişiklik talepleri için önceden yapılmış etki analizleri (`06_Degisiklik_Talebi_Hazirligi`) |
| **Görünmezlik** | Gizli kabul testleri, hatalı sürümler | Kara kutu doğrulama paketi (67 test fonksiyonu, 162 test durumu), sınır değerleri, özellik tabanlı testler, mutasyon testiyle ölçülmüş yakalama gücü (mutasyon testi 57/57) |
| **Sorumluluk (Naur)** | Canlı değişiklikli sözlü savunma | Karar kayıtları (ADR), savunma hazırlık belgesi |

## 4. Sistem ne DEĞİLDİR (sınır)

Satış/ihracat faturası, kurutma-işleme hattı, banka yazılımı, kantar cihazının yazılımı, GİB e-Müstahsil portalına doğrudan gönderim, üretici mobil uygulaması. Sistem bunlarla yalnızca *konuşur* ya da *döküm üretir* (bkz. `02_Spesifikasyon/02_Kapsam_Diyagrami.md`).

## 5. Gereksinim mühendisliğinin 7 adımı bu pakette (Hafta 4)

| Adım | Ne yaptık | Belge |
|---|---|---|
| 1. Keşif (paydaşları bul) | Paydaş soğanı, unutulan paydaş analizi | `02_Paydas_Analizi.md` |
| 2. Ortaya çıkarma (sor, dinle) | Senaryolu, seçenek açan, nedenini soran soru listeleri | `05_Musteri_Saati_Sorulari.md` |
| 3. Analiz (belirsizliği avla) | 6 tür + vurgu tekniği + LLM "önce bana sor" | `03_Belirsizlik_Kaydi.md` |
| 4. Uzlaşma (çatışmaları çöz) | Paydaş çatışmaları ve önerilen uzlaşmalar | `02_Paydas_Analizi.md §4` |
| 5. Belirtim (yaz) | İş kuralları, kabul kriterleri, durum makineleri, sözleşmeler | `02_Spesifikasyon/` |
| 6. Doğrulama (doğru mu yazdık?) | Kara kutu paketi, mutasyon testi, izlenebilirlik denetimi | `04_Dogrulama_Paketi/` |
| 7. Yönetim (değişikliği izle) | Belirsizlik kaydı günlüğü, ADR'ler, etki analizi | `03_Karar_Kayitlari/`, `06_Degisiklik_Talebi_Hazirligi/` |
