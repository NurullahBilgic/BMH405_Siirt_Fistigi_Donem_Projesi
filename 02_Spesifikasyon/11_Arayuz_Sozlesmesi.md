# Arayüz Sözleşmesi (HTTP/JSON)

> Bu sözleşme grubun önerisidir. Sabit bir arayüz sözleşmesi verilirse yalnızca `05_Uygulama/fistik/api.py` (adaptör katmanı, ADR-002) ve `04_Dogrulama_Paketi/yardimci.py` uyarlanır; iş kuralları ve test mantığı aynen kalır.
> Makine okunur sürüm: `openapi.yaml` (OpenAPI 3.0).

## 1. Genel kurallar

| Konu | Kural |
|---|---|
| Biçim | İstek ve yanıt gövdesi UTF-8 JSON |
| Kimlik | `POST /oturum` (`{"kullanici", "sifre"}`) ile alınan anahtar her istekte `Authorization: Bearer <anahtar>` başlığıyla gönderilir; rol hesaptan gelir (KURAL-G7, ADR-016). `POST /oturum/kapat` çıkış yapar. **Yalnızca otomatik test kiplerinde** (`--test`, `--baslik-kimligi`) kimlik `X-Kullanici: <kullanıcı adı>` ve `X-Rol: KANTAR \| KALITE \| YONETICI \| MUHASEBE \| DEPO` başlıklarıyla da verilebilir. Kimlik yok/geçersizse 401 `KIMLIK_YOK`. |
| Sayılar | Para ve ağırlık **metin** olarak döner: `"436500.00"`, `"970.0"` (kayan nokta hatası olmasın diye, ADR-003). İstekte sayı ya da metin kabul edilir; ondalık ayırıcı `.` (`,` de kabul). |
| Zaman | ISO-8601. Saat dilimi verilmezse `+03:00` kabul edilir; yanıtlar `+03:00` ile döner. İsteğe bağlı `zaman` alanı işlem anını verir (yoksa sunucu saati) — testlerin belirlenimci olması içindir. |
| Kimlikler | Tam sayı `id`; insan için `fis_no` (T-YYYY-NNNNNN) ve `makbuz_no` (M-YYYY-NNNNNN) |
| Başarı kodları | 200 (işlem), 201 (oluşturma) |
| Hata gövdesi | `{"hata_kodu": "…", "mesaj": "…"}` — testler **yalnızca** `hata_kodu`na bakar; mesaj insan içindir |

## 2. Uç noktalar

| Yöntem | Yol | Rol | Gövde / parametre | Başarı | Kural |
|---|---|---|---|---|---|
| GET | `/saglik` | — | | 200 `{durum, surum}` | |
| GET | `/parametreler` | herkes | | 200 parametreler | ADR-004 |
| PUT | `/parametreler` | YONETICI | `{AD: değer, …}` | 200 | KK-47 |
| POST | `/ureticiler` | KANTAR, YONETICI, MUHASEBE | `tckn, ad, soyad, [telefon, koy_ilce, iban, cks_no, kooperatif_ortagi]` | 201 üretici | U1–U4 |
| GET | `/ureticiler` · `/ureticiler/{id}` | herkes | | 200 | |
| PATCH | `/ureticiler/{id}` | KANTAR, YONETICI, MUHASEBE | `[durum, iban, telefon, koy_ilce, cks_no, kooperatif_ortagi]` | 200 | U1, U4, U5, G4 |
| GET | `/ureticiler/{id}/gecmis` | herkes | | 200 denetim izi | G4 |
| GET | `/ureticiler/{id}/ekstre` | herkes | | 200 ekstre | R2 |
| POST | `/fiyatlar` | YONETICI | `tarih, sinif, fiyat, [gecerlilik_baslangic]` | 201 | F1 |
| GET | `/fiyatlar?tarih=` | herkes | | 200 liste | |
| POST | `/teslimatlar` | KANTAR | `uretici_id, [plaka, zaman]` | 201 teslimat (ACIK) | K1 |
| GET | `/teslimatlar?uretici_id=&durum=&tarih=` | herkes | | 200 liste | R4 |
| GET | `/teslimatlar/{id}` · `/teslimatlar/{id}/gecmis` | herkes | | 200 | G4 |
| POST | `/teslimatlar/{id}/brut-tartim` | KANTAR | `kg, [zaman]` | 200 | K2 |
| POST | `/teslimatlar/{id}/dara-tartim` | KANTAR | `kg, [cuval_adedi], [zaman]` | 200 | K2–K4 |
| POST | `/teslimatlar/{id}/kalite` | KALITE | `nem, yabanci_madde, kapali_oran, aflatoksin_supheli` | 200 | Q1–Q5, F2 |
| POST | `/teslimatlar/{id}/onay` | YONETICI | | 200 | O1, S1, S2 |
| POST | `/teslimatlar/{id}/iptal` | KANTAR, YONETICI (onaylıda yalnız YONETICI) | `gerekce` | 200 | I1, I2 |
| POST | `/avanslar` | MUHASEBE | `uretici_id, tutar, [aciklama, zaman]` | 201 | A1 |
| POST | `/odemeler` | MUHASEBE | `uretici_id, yontem (HAVALE\|NAKIT), [teslimat_idler]` | 201 ödeme | P1, P2, A2, D1 |
| GET | `/odemeler/{id}` | herkes | | 200 | |
| POST | `/odemeler/{id}/onay` | YONETICI | | 200 | P3 |
| POST | `/odemeler/{id}/gonder` | MUHASEBE | | 200 | P3 |
| POST | `/odemeler/{id}/sonuc` | MUHASEBE | `basarili (bool), [aciklama]` | 200 | P3, P4 |
| POST | `/odemeler/{id}/iptal` | YONETICI, MUHASEBE | `[aciklama]` | 200 | P4 |
| GET | `/odemeler/{id}/makbuz` | herkes | | 200 (yalnız TAMAMLANDI; aksi 409) | P6 |
| GET | `/stok` | herkes | | 200 `{siniflar, toplam_kg, kapasite_kg, doluluk_yuzde}` | R3 |
| POST | `/stok/cikis` | DEPO | `sinif, kg, gerekce (SATIS\|SEVK\|FIRE)` | 200 stok | S3 |
| GET | `/raporlar/gunluk?tarih=YYYY-AA-GG` | herkes | | 200 rapor | R1 |
| POST | `/_test/sifirla` | — | | 200 — **yalnızca `--test` modunda** vardır; doğrulama paketi her testten önce çağırır | |

## 3. Hata kodları

| HTTP | `hata_kodu` | Ne zaman |
|---|---|---|
| 400 | `GECERSIZ_ISTEK` | Eksik/bozuk alan, geçersiz sınıf/gerekçe/yöntem |
| 400 | `GECERSIZ_TCKN` · `GECERSIZ_IBAN` | KURAL-U2 · U4 |
| 400 | `GECERSIZ_TARTIM` | KURAL-K2..K4 |
| 400 | `GECERSIZ_KALITE` | Oran 0–100 dışında / sayı değil |
| 400 | `GECERSIZ_FIYAT` · `GECERSIZ_TUTAR` | ≤ 0 ya da sayı değil; fiyat isteğinde ayrıca geçersiz sınıf, tarih biçimi ya da başka güne düşen geçerlilik başlangıcı (`GECERSIZ_FIYAT`) |
| 400 | `GEREKCE_ZORUNLU` | İptal gerekçesi boş |
| 400 | `GECERSIZ_PARAMETRE` | Bilinmeyen parametre, eşik sırası bozuk, oran toplamı > 100 |
| 401 | `KIMLIK_YOK` | Oturum anahtarı yok, geçersiz ya da süresi dolmuş (test kipinde: kimlik başlıkları yok/geçersiz rol) |
| 401 | `GIRIS_HATALI` | Kullanıcı adı ya da şifre hatalı (KURAL-G7) |
| 429 | `GIRIS_KILITLI` | Art arda 5 hatalı giriş; hesap 5 dakika kilitli (KURAL-G7) |
| 403 | `YETKISIZ` | Rol bu işlemi yapamaz |
| 403 | `DORT_GOZ_IHLALI` | Giren = onaylayan |
| 404 | `BULUNAMADI` | Kayıt/yol yok (sayı olmayan numara dahil) |
| 405 | `GECERSIZ_ISTEK` | Yol var ama HTTP yöntemi desteklenmiyor (KURAL-G6) |
| 409 | `MUKERRER_URETICI` · `URETICI_PASIF` | KURAL-U3 · U5 |
| 409 | `DURUM_GECERSIZ` | Durum makinesinde olmayan geçiş |
| 409 | `FIYAT_SIRASI_GECERSIZ` | Geriye dönük fiyat sürümü |
| 409 | `DEPO_KAPASITESI_ASILDI` · `YETERSIZ_STOK` | KURAL-S2 · S3 |
| 409 | `IBAN_YOK` · `NAKIT_LIMIT_ASILDI` | KURAL-P2 |
| 409 | `ODENECEK_TESLIMAT_YOK` · `TESLIMAT_BASKA_URETICININ` | KURAL-P1 |

## 4. Örnek akış (curl, PowerShell'de `curl.exe`)

```
curl -X POST localhost:5000/ureticiler -H "X-Kullanici: kantar.ali" -H "X-Rol: KANTAR" -H "Content-Type: application/json" -d "{\"tckn\":\"10000000146\",\"ad\":\"Ali\",\"soyad\":\"Demir\"}"
→ 201 {"id":1,"tckn":"10000000146","durum":"AKTIF",...}

curl -X POST localhost:5000/teslimatlar/1/kalite -H "X-Kullanici: kalite.ayse" -H "X-Rol: KALITE" -H "Content-Type: application/json" -d "{\"nem\":\"8.5\",\"yabanci_madde\":\"1.5\",\"kapali_oran\":\"5\",\"aflatoksin_supheli\":false}"
→ 200 {"durum":"FIYATLANDI","sinif":"1","fire_kg":"30.0","odemeye_esas_kg":"970.0","birim_fiyat":"450.00","tutar":"436500.00",...}
```
