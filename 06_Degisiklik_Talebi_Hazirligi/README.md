# Değişiklik Talebi Hazırlığı (Hafta 11 · notun %15'i)

> Hafta 3 slayt 25–26: *"Değişkenlik → Hafta 11'de habersiz değişiklik talebi."* *"Değişiklik talebinin içeriği önceden açıklanmaz; gerçek hayatta da öyledir."* Hafta 1–2 (Lehman, Naur): teoriye sahip ekip, *"bir değişiklik isteğinin nereyi etkileyeceğini bilir ve yapıya uygun biçimde karşılar"* — ve *"nereye asla dokunulmamalı"* olduğunu da bilir.
>
> Talebin içeriğini bilemeyiz; ama (1) **karşılama sürecini**, (2) **en olası taleplerin etki analizini** ve (3) **gerçek bir provayı** önceden hazırlayabiliriz.

## 1. Talep geldiğinde izlenecek süreç (kontrol listesi)

| # | Adım | Çıktı | Sorumlu |
|---|---|---|---|
| 1 | Talebi **aynen** kaydet (tarih, kimden) | `DT-xx` kaydı (§4 şablon) | Belirtici |
| 2 | Talebi belirsizlik avına sok: 6 tür + vurgu tekniği + LLM "önce bana sor" | Yeni `B-xx` kayıtları, AÇIK sorular | Belirtici |
| 3 | Müşteriye sor (senaryolu/seçenekli/nedenli sorular); cevapsız kalanı AÇIK bırak, ÖNERİ'yi yaz | Kararlar | Belirtici |
| 4 | **Etki analizi**: izlenebilirlik matrisinde etkilenen KURAL → KK → test → modül zincirini çıkar | Etki tablosu | İzlenebilirlik sorumlusu |
| 5 | Mimari karar değişiyorsa **yeni ADR** yaz; eskisini "Yerini aldı: ADR-0xx" yap (silme) | ADR | Karar kayıtları sorumlusu |
| 6 | `05_Is_Kurallari.md`'yi ve `kabul_kriteri_verisi.py`'yi güncelle; `belge_uret.py` → "Denetim: TEMİZ" | Spesifikasyon | Belirtici |
| 7 | **Önce test**: yeni/değişen KK'nın testini yaz, eski uygulamaya karşı **kırmızı** olduğunu gör | Kırmızı test | Doğrulayıcı |
| 8 | Kodu değiştir (adaptör → servis → alan katman sınırına uyarak) | Yeşil test | Geliştirici |
| 9 | Tüm paket + mutasyon testi; değişen kural için yeni mutant ekle | Rapor | Doğrulayıcı |
| 10 | Değişiklik kaydını kapat: ne değişti, ne değişmedi, hangi testler eklendi | `DT-xx` kapanışı | Hepsi |

**Asla dokunulmayacaklar (değişmezler):** para korunumu (D-3), stok ≥ 0 (D-1), çift ödeme yok (D-6), denetim izinin silinmezliği (D-9). Bir talep bunlardan birini bozmayı gerektiriyorsa müşteriye *bedeli* açıkça söylenir ve ayrı ADR yazılır.

## 2. Gerçek prova: DT-2 "Avans mahsubu hak edişin en çok %X'i olsun"

Paydaş çatışmasından (muhasebe ↔ üretici, `01_Analiz/02_Paydas_Analizi.md §4`) en olası talep seçildi ve projenin bir **kopyasında** uçtan uca uygulandı (proje değiştirilmedi; değişikliğin tamamı `DT-2_prova.diff`).

| Ölçü | Sonuç |
|---|---|
| Değişen üretim kodu | **2 dosya, 3 satır** (`parametreler.py` +1, `alan.py` +2/−1) |
| Değişmeyen | `api.py`, `servis.py`, `durumlar.py`, arayüz sözleşmesi, web arayüzü (parametre sekmesi yeni değeri otomatik gösterir) |
| Yeni test | `test_KK56_avans_mahsubu_azami_orani` (3 durum: %100, %50, %0) |
| Yeni test, eski sürüme karşı | **3/3 kırmızı** (talep gerçekten yeni davranış) |
| Tüm paket, yeni sürüme karşı | **135 test durumunun hepsi geçti** (prova anındaki 132 + KK-56'nın 3 durumu), 0 başarısız (geriye uyum: varsayılan %100 eski davranış) |
| Sınır koruması | Ad `…_ORANI` ile bittiği için > 100 değer mevcut parametre doğrulamasıyla zaten reddedilir |
| Spesifikasyon değişikliği | KURAL-A2'ye cümle, §1 parametre tablosuna satır, KK-56, B-21 güncelleme |

**Provada öğrendiğimiz:** Provada test dosyasına toplu metin değiştirme ile ekleme yaparken, aynı satırın başka bir testte de geçtiğini fark etmeyip KK-29'u bozduk; tam paket bunu hemen yakaladı. Ders: değişiklikten sonra **yalnızca yeni testi değil tüm paketi** çalıştır (süreç adım 9).

## 3. Olası talepler ve önceden etki analizi

Etki derecesi: 🟢 yalnızca parametre/alan · 🟡 servis + test · 🔴 durum makinesi / sözleşme / ADR değişir.

| No | Olası talep | Kaynak | Etkilenen kural | Etkilenen KK / test | Modüller | Derece | Yaklaşım |
|---|---|---|---|---|---|---|---|
| DT-1 | Kooperatif ortağından borsa tescil kesilmesin / ortağa fiyat primi | B-31 (AÇIK) | D1, F4 | KK-28, 28b, 51b; yeni KK | `alan.yasal_kesintiler` (üretici bilgisi parametresi), `servis.odeme_hazirla` | 🟡 | `kooperatif_ortagi` alanı **zaten tutuluyor**; kesinti hesabına bayrak geçirilir |
| DT-2 | Avans mahsubu en çok %X | B-21 | A2 | KK-29, 30, 56 | `parametreler`, `alan` | 🟢 | **Prova edildi** (§2) |
| DT-3 | Fiyat, tartım anı değil **ödeme günü** fiyatı olsun | B-04 | F2, F3, F4 | KK-09, 18–21, 24, 43 | `servis` (fiyatlama ödemeye taşınır), `durumlar` (FIYATLANDI anlamı), rapor | 🔴 | Yeni ADR (ADR-007'nin yerini alır); onay fiyatsız yapılabilir hâle gelir; durum diyagramı yeniden çizilir |
| DT-4 | Sınıf sayısı 4 olsun (ör. "Ekstra") | B-11 | Q3, F1, R1, R3 | KK-12, 22, 43, 51d | `parametreler` (eşik), `alan.siniflandir`, `servis.SINIFLAR`, web | 🟡 | Sınıf listesi parametreden türetilir; eşik sırası doğrulaması genelleşir |
| DT-5 | Nem kesintisi kademeli tablo olsun (ör. %7–9 → ×1, %9–12 → ×1,5) | B-09 | Q4 | KK-14, 15, 48, 51a | `alan.siniflandir` | 🟢 | Kesinti fonksiyonu tabloya bakar; D-7 değişmezi aynen korunur |
| DT-6 | Hatalı tartım yönetici onayıyla **düzeltilebilsin** | B-08 | K5, G4, I1 | KK-10, 39, 46 | `servis`, `durumlar` (yeni olay), `api` (yeni uç nokta) | 🔴 | ADR-011'in yerini alan ADR; düzeltme izde önce/sonra ile; onaylıysa stok farkı ters kayıt |
| DT-7 | Aynı gün aynı üreticinin teslimatları tek fişte birleşsin | B-02 | K1 | KK-09, 43, 44 | `servis` + rapor | 🔴 | ADR-008'in yerini alan ADR; öneri: kayıt ayrı kalsın, **fiş/rapor** birleşik basılsın (görünüm değişikliği) |
| DT-8 | Kesinti oranları tarihe bağlı olsun (yıl ortası mevzuat değişikliği) | B-17, B-34 | D1 | KK-28, 47 | `parametreler` (sürüm listesi), `servis.odeme_hazirla` | 🟡 | Fiyat sürümleriyle aynı desen (geçerlilik başlangıcı); ödeme zaten oranları donduruyor |
| DT-9 | Ödeme taksitli/parçalı yapılabilsin | B-22 | P1–P5 | KK-31..38, 45 | `servis`, `durumlar` (KISMEN_ODENDI) | 🔴 | Yeni durum; D-6 değişmezi "teslimat başına ödenen ≤ tutar" olarak genelleşir |
| DT-10 | Tartım sonrası üreticiye SMS gitsin | Kano heyecan | — | yeni KK | yeni `bildirim.py` adaptörü, `servis._iz` kancası | 🟢 | Dış sistem sınırın dışında kalır; servis olay yayınlar, adaptör gönderir |
| DT-11 | Kantar cihazından otomatik okuma | Kapsam diyagramı | K2 | KK-06..08 | yeni adaptör, `api` | 🟡 | Elle giriş korunur (cihaz arızası); kaynak bilgisi (`elle`/`cihaz`) izde |
| DT-12 | Nakit sınırı ya da stopaj oranı değişsin | Mevzuat | P2 / D1 | KK-32 / 28 | yok (parametre) | 🟢 | `PUT /parametreler` — kod değişmez (KS-07) |

## 4. Değişiklik kaydı şablonu

```markdown
## DT-xx: <talebin aynen metni>
- Tarih / kimden:
- Belirsizlikler: B-xx (tür), B-yy …  · Sorular ve cevaplar:
- Karar: (ÖNERİ/KARAR) · ADR: ADR-0xx (yerini aldı: ADR-0yy)
- Etki: KURAL … → KK … → test … → modül …
- Değişmeyenler ve neden:
- Yeni/değişen testler: … · Eski sürüme karşı kırmızı mı? …
- Tüm paket: … geçti · Mutasyon: …/… · Yeni mutant: …
- Kapanış:
```
