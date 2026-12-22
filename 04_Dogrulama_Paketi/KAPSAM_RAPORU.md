# Kod Kapsamı Raporu (kara kutu paketi → referans uygulama)

Tarih: 2026-12-22 11:24  
Paket sonucu: 172 passed, 2 skipped, 1 deselected in 58.61s (performans testi hariç; KK-54 yeniden başlatma testi dış sunucuda atlanır)

Kara kutu paket uygulamanın kodunu görmez; bu ölçüm yalnızca *paketin hiç denemediği* kod yollarını bulmak içindir. Kapsam tek başına kalite ölçüsü değildir — yakalama gücünü mutasyon testi ölçer (`mutasyon/MUTASYON_RAPORU.md`).

| Modül | Satır | Çalışmayan | Kapsam | Çalışmayan satırlar |
|---|---:|---:|---:|---|
| `fistik/__init__.py` | 1 | 0 | %100.0 | — |
| `fistik/alan.py` | 108 | 0 | %100.0 | — |
| `fistik/api.py` | 227 | 7 | %96.9 | 59, 92, 97-98, 103, 107, 295 |
| `fistik/dogrulama.py` | 18 | 1 | %94.4 | 24 |
| `fistik/durumlar.py` | 14 | 0 | %100.0 | — |
| `fistik/hatalar.py` | 9 | 0 | %100.0 | — |
| `fistik/oturum.py` | 81 | 9 | %88.9 | 46, 53-56, 60, 65, 96-97 |
| `fistik/parametreler.py` | 4 | 0 | %100.0 | — |
| `fistik/servis.py` | 476 | 22 | %95.4 | 52, 594-599, 602-607, 611-615, 619-623 |
| **Toplam** | **938** | **39** | **%95.8** | |

## Çalışmayan satırların yorumu

Aşağıdaki açıklama `araclar/kapsam_olc.py` içindeki YORUM sözlüğünden gelir; yeni bir boşluk çıktığında ya test yazılır ya da neden gerekmediği buraya yazılır.

- `servis.py` kalıcılık bölümü (`_kaydet`, `_yukle`, dosyadan okuma): bu ölçümde sunucu test modunda (bellekte) çalışır. Bu kod KK-54 (`test_07_kalicilik.py`) ile, test modu kapalı ayrı bir sunucu sürecinde sınanır; o test dış sunucuya karşı atlandığı için burada görünmez. **Beklenen.**
- `api.py` KeyError / ValueError / TypeError yakalayıcıları: servis katmanı bu hataları zaten iş kuralı hatasına çevirdiği için normalde ulaşılmaz; beklenmedik bir hatanın 500 yerine JSON 400 dönmesi için **savunma amaçlı** duruyor.
- `api.py` `/` ve `/web/...`: tarayıcı arayüzünün statik dosyaları; arayüz sözleşmesinin parçası değil, ekran görüntüleriyle (`08_Rapor_ve_Tablolar/ekran_goruntuleri`) gösterildi.
- `dogrulama.py` IBAN'ın metin olmaması: servis katmanı IBAN'ı her zaman metne çevirdiği için HTTP üzerinden ulaşılamaz; fonksiyon tek başına kullanıldığında korur.
- Kalan tekil satırlar ölçümden sonra eklenen KK-59 satırlarıyla (NaN, true, biçimsiz zaman, saat dilimsiz zaman) kapatıldı; güncel durum için aracı yeniden çalıştırın.

Yeniden üretmek için: `python araclar/kapsam_olc.py` (ayrıntılı HTML rapor: `%TEMP%/fistik_kapsam_html/index.html`).
