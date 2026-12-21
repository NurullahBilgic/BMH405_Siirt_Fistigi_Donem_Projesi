# Önceliklendirme: MoSCoW ve Kano

> Hafta 4 Ders 1. MoSCoW: *Must / Should / Could / Won't (bu sürümde değil)*. Kano: *temel (olmazsa olmaz, varlığı fark edilmez) / performans (ne kadar çok o kadar iyi) / heyecan (beklenmeyen, memnuniyet yaratan)*.
> Kabul kriterlerinin MoSCoW etiketleri `02_Spesifikasyon/06_Kabul_Kriterleri.md` ve `.feature` dosyalarında `@Must/@Should` olarak durur.

## 1. Özellik bazında

| # | Özellik | MoSCoW | Kano | Gerekçe |
|---|---|---|---|---|
| 1 | Üretici kaydı (TCKN doğrulama, mükerrer engeli) | Must | Temel | Ödeme ve vergi kişiye bağlı |
| 2 | Kantar: brüt/dara, çuval darası, net | Must | Temel | Paranın kaynağı ağırlıktır |
| 3 | Aynı gün çoklu teslimat, ayrı fiş | Must | Temel | Slayttaki örnek belirsizlik |
| 4 | Kalite sınıfı, red, fire kesintisi | Must | Temel | Fiyat sınıfa bağlı |
| 5 | Günlük sınıf fiyatı, tartım anı kuralı, FIYAT_BEKLIYOR | Must | Temel | Slayttaki örnek belirsizlik |
| 6 | Onay + dört göz | Must | Temel | Kayıp-kaçak kontrolü |
| 7 | Depo stoku (giriş, çıkış, negatif olamaz) | Must | Temel | |
| 8 | Avans ve FIFO mahsup | Must | Temel | Konu listesinde |
| 9 | Yasal kesintiler, para korunumu | Must | Temel | Konu listesinde; vergi riski |
| 10 | Ödeme yaşam döngüsü, mükerrer ödeme engeli | Must | Temel | |
| 11 | Denetim izi | Must | Temel | Görünmezlik zorluğu |
| 12 | Yetki (roller) | Must | Temel | |
| 13 | Günlük rapor, üretici ekstresi, stok raporu | Should | Performans | Konu listesinde; biçimi esnek |
| 14 | Müstahsil makbuzu dökümü | Should | Temel | Mevzuat |
| 15 | Nakit ödeme sınırı | Should | Temel | Mevzuat (AÇIK oran) |
| 16 | Depo kapasitesi kontrolü | Should | Performans | |
| 17 | Başarısız banka gönderiminin yeniden denenmesi | Should | Performans | |
| 18 | Onaylı teslimatın iptali (stok ters kaydı) | Should | Performans | |
| 19 | Web arayüzü | Should | Performans | Değerlendirme arayüz sözleşmesi üzerinden |
| 20 | KS-01 yanıt süresi | Should | Performans | Şoför/kuyruk |
| 21 | SMS ile tartım/ödeme bildirimi | Could | **Heyecan** | Üretici güveni |
| 22 | Kantar cihazından otomatik ağırlık okuma | Could | Performans | Elle giriş hatasını bitirir |
| 23 | Borsa referans fiyatının otomatik çekilmesi | Could | Heyecan | |
| 24 | Kooperatif ortağına farklı kurallar | Won't (şimdilik) | — | B-31 AÇIK; gelirse değişiklik talebi |
| 25 | GİB e-Müstahsil'e doğrudan gönderim | Won't | — | Entegrasyon riski; döküm yeterli |
| 26 | Satış/ihracat faturası, kurutma hattı | Won't | — | Sınırın dışında |
| 27 | Üretici mobil uygulaması | Won't | — | |

## 2. Kano gözlemi

Kano'ya göre zamanla heyecan özellikleri temel özelliğe dönüşür: bugün SMS bildirimi heyecan verir, birkaç sezon sonra beklenir. Bu yüzden bildirim için mimaride yer bırakıldı (servis katmanında her durum değişikliği tek noktadan geçiyor → `_iz()`); eklemek bir olay dinleyicisi yazmaktır (bkz. `06_Degisiklik_Talebi_Hazirligi`).

## 3. Kabul kriterlerinin dağılımı

Ayrıntılı sayılar `02_Spesifikasyon/06_Kabul_Kriterleri.md` başlığında otomatik üretilir.
