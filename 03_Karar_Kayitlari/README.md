# Karar Kayıtları (ADR)

> Hafta 9: Mimari Karar Kaydı — *bir kararın neden alındığını ve hangi seçeneklerin neden reddedildiğini* yazıya döker (Nygard, 2011). Naur'a göre teori tamamen dışsallaştırılamaz; ADR'ler onun **gerekçeli** kısmıdır, testler **çalıştırılabilir** kısmıdır (Hafta 2).
> Durum değerleri: *Önerildi* (müşteri teyidi bekliyor) · *Kabul edildi* · *Yerini aldı: ADR-xxx*. *Kabul edildi (teknik kısım) · iş kuralı kısmı Önerildi*: kararın yazılım tarafı (ör. Decimal kullanmak) kesin, iş tarafı (ör. hangi yuvarlama) müşteri teyidi bekliyor. Bir karar değişirse eski ADR silinmez; yeni ADR yazılır ve eskisi "yerini aldı" olarak işaretlenir.

### İş kararları (paydaşı doğrudan etkiler — müşteri saatinde teyit edilecekler)

| No | Karar | Durum | İlgili |
|---|---|---|---|
| [ADR-003](ADR-003.md) | Para ve ağırlık için Decimal, ROUND_HALF_UP; JSON'da metin | Kabul edildi (teknik kısım) · iş kuralı kısmı Önerildi | B-16 · KURAL-G2, G3 · KK-28, 28b, 51b, 54 |
| [ADR-006](ADR-006.md) | Saat dilimi: sabit UTC+03:00, "gün" = İstanbul takvim günü | Kabul edildi (teknik kısım) · iş kuralı kısmı Önerildi | B-03 · KURAL-G1 · KK-21 |
| [ADR-007](ADR-007.md) | Uygulanacak fiyat: brüt tartım anında geçerli fiyat | Önerildi (müşteriye teyit edilecek) | B-04, B-15 · KURAL-F2 · KK-18, 19, 21 |
| [ADR-008](ADR-008.md) | Her kantar girişi ayrı teslimat ve ayrı fiş | Önerildi (müşteriye teyit edilecek) | B-02 · KURAL-K1 · KK-09 |
| [ADR-009](ADR-009.md) | Avans mahsubu: FIFO, tam mahsup, ödenecek asla negatif değil | Önerildi (müşteriye teyit edilecek) | B-20, B-21 · KURAL-A1, A2 · KK-29, 30, 35 |
| [ADR-010](ADR-010.md) | Dört göz ilkesi: giren onaylayamaz | Önerildi | B-24 · KURAL-O1, P3 · KK-25, 33 |
| [ADR-011](ADR-011.md) | Kayıtlar düzenlenmez: iptal + yeni kayıt ve değiştirilemez denetim izi | Kabul edildi (teknik kısım) · iş kuralı kısmı Önerildi | B-08, B-25, B-32 · KURAL-G4, I1, I2 · KK-39..41, 46 |
| [ADR-014](ADR-014.md) | Fiyat girilmemişse kantar durmaz: FIYAT_BEKLIYOR | Önerildi | B-05, B-15 · KURAL-F3 · KK-20, 24 |
| [ADR-015](ADR-015.md) | Gün içi fiyat güncellemesi: başlangıç giriş anı, kesin sıra, geriye dönük sürüm yok | Önerildi (müşteriye teyit edilecek) | B-04, B-15 · KURAL-F1, F2 · KK-22b, 22c |
| [ADR-016](ADR-016.md) | Kimlik doğrulama: kullanıcı adı ve şifreyle giriş, rol hesaptan gelir | Önerildi | KURAL-G5, G7 · KK-42, 62 |

### Teknik kararlar (yazılımın nasıl kurulduğu; paydaş görmez)

| No | Karar | Durum | İlgili |
|---|---|---|---|
| [ADR-001](ADR-001.md) | Teknoloji yığını ve HTTP/JSON kara kutu arayüzü | Kabul edildi | KK-tümü · `04_Dogrulama_Paketi/conftest.py`, `yardimci.py` |
| [ADR-002](ADR-002.md) | Katmanlı mimari: adaptör (HTTP) → servis → saf alan fonksiyonları | Kabul edildi | `diyagramlar/mimari_katmanlar.png` · KURAL-G5 · KK-49/50 |
| [ADR-004](ADR-004.md) | İş sabitleri koda gömülmez: parametre tablosu | Kabul edildi | B-07, 09, 11, 17–19, 34 · KK-47 |
| [ADR-005](ADR-005.md) | Kalıcılık: tek JSON dosyası, atomik yazma (ileride SQLite) | Kabul edildi | KURAL-G4 · KS-05 · KK-54 |
| [ADR-012](ADR-012.md) | Tek kaynaktan belge üretimi ve otomatik izlenebilirlik denetimi | Kabul edildi | Tümü · `08_Rapor_ve_Tablolar/Izlenebilirlik_Matrisi.*` |
| [ADR-013](ADR-013.md) | Doğrulama paketinin gücünü mutasyon testiyle ölçmek | Kabul edildi | KK-08b, 42b · `mutasyon/MUTASYON_RAPORU.md` |

## ADR şablonu (yeni karar için)

```markdown
# ADR-0XX: <kısa başlık>
- **Durum:** Önerildi | Kabul edildi | Yerini aldı: ADR-0YY
- **Tarih:** 
## Bağlam  (hangi belirsizlik/kuvvet bu kararı zorladı?)
## Karar  (ne yapacağız — tek paragraf, test edilebilir)
## Değerlendirilen ve reddedilen seçenekler  (seçenek | neden seçilmedi)
## Sonuçlar  (+ kazanılan / − ödenen bedel)
## İlgili  (B-xx · KURAL-xx · KK-xx)
```
