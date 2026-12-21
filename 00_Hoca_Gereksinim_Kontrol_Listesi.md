# Hocanın İstekleri → Teslim Dosyası (Kontrol Listesi)

> Kaynak: `Downloads\BMH405_Hafta01–05*.pptx` slaytları ve konuşmacı notları (Dr. Musa Ataş, 2026–27 Güz). Her satır slayttaki bir isteği ve onu karşılayan dosyayı gösterir. ✅ = hazır · 🟡 = grubun yapması gereken (bilgisayarda yapılamayan) · ➕ = istenmeyen ama eklenen.

## A. Ara teslim (Hafta 9) — Hafta 3 slayt 26

| # | Slayttaki istek | Dosya | Durum |
|---|---|---|---|
| A1 | Kapsam diyagramı | `02_Spesifikasyon/02_Kapsam_Diyagrami.md` + `diyagramlar/kapsam_diyagrami.png/.svg` | ✅ |
| A2 | Kabul kriterleri | `02_Spesifikasyon/06_Kabul_Kriterleri.md` + `kabul_kriterleri/*.feature` (106 senaryo, resmî Gherkin ayrıştırıcısıyla doğrulandı) | ✅ |
| A3 | Durum makineleri | `02_Spesifikasyon/09_Durum_Makineleri.md` + `durum_teslimat.png`, `durum_odeme.png` | ✅ |
| A4 | Karar kayıtları | `03_Karar_Kayitlari/ADR-001…015.md` + `README.md` (dizin ve şablon) | ✅ |
| A5 | Kara kutu doğrulama paketi | `04_Dogrulama_Paketi/` (67 test fonksiyonu, 162 test durumu; `FISTIK_URL` ile dış sisteme yöneltilebilir) | ✅ |
| A6 | Belirsizlik kaydı *"ara teslimin bir parçasıdır"* (Hafta 4) | `01_Analiz/03_Belirsizlik_Kaydi.md` + `08_Rapor_ve_Tablolar/Belirsizlik_Kaydi.xlsx` (35 kayıt) | ✅ |
| A7 | *"Kod yazmak gerekmiyor"* | Yine de referans uygulama yazıldı: `05_Uygulama/` | ➕ |

## B. Proje tanımı ve kurallar — Hafta 3 slayt 24–28 (27: gruplar, roller, kurallar)

| # | İstek / kural | Karşılığı | Durum |
|---|---|---|---|
| B1 | 8 konu: üretici kaydı, kantar, kalite, günlük fiyat, avans ve kesintiler, ödeme, depo stoku, raporlama | Her biri için iş kuralı (`05_Is_Kurallari.md`), KK, test; kapsam diyagramı | ✅ |
| B2 | Örnek belirsizlik: *aynı üretici aynı gün iki kez* | B-02 → KURAL-K1 → KK-09 → ADR-008 | ✅ |
| B3 | Örnek belirsizlik: *tartımdan sonra fiyat değişirse* | B-04 → KURAL-F2 → KK-18/19 → ADR-007 | ✅ |
| B4 | Problem tanımı belgesi (derste dağıtıldı) | **Bilgisayarda yok.** Kayıttaki cümleler slayt 24'ten ve alan bilgisinden; gerçek belgeyle eşleştirilecek | 🟡 |
| B5 | Sabit arayüz sözleşmesi | **Hocanınki yok.** Grup önerisi: `11_Arayuz_Sozlesmesi.md` + `openapi.yaml`; gelince yalnızca `api.py` + `yardimci.py` uyarlanır | 🟡 |
| B6 | Roller: Belirtici / Doğrulayıcı; üçlü grupta karar kayıtları ve izlenebilirlik sorumlusu; H10'da roller değişir | Rapor kapağı, `07_Sozlu_Savunma` (rol bazlı sorular), `06_…` süreç tablosu (sorumlu sütunu) | ✅ (isimler 🟡) |
| B7 | AI serbest; *"o kısmı arkadaşım yaptı" geçersiz* | `07_Sozlu_Savunma/README.md` §5–6: her üye her şeye hâkim olmalı | ✅ |
| B8 | Brooks eşlemesi (karmaşıklık → müşteri saatleri … sorumluluk → sözlü savunma) | `01_Analiz/01_Problem_Anlayisi.md §3`, rapor §1 | ✅ |
| B8b | *"Müşteri saatindeki her cevap tüm gruplarla paylaşılır"* (slayt 27) | Ortak belgedeki **tüm grupların** cevapları da işlenmeli: `05_Musteri_Saati_Sorulari.md` sonundaki cevap işleme listesi; kaynak sütununa "MS-n, grup X sorusu" yazılır | ✅ (cevaplar 🟡) |
| B9 | Grup listesi (11 ikili + 1 üçlü) | Rapor kapağı, sunum kapağı, ADR başlıkları: `__________` | 🟡 |

## C. Takvim kilometre taşları — Hafta 3 slayt 26

| Hafta | Olay | Hazırlık | Durum |
|---|---|---|---|
| H4–H8 | Müşteri saatleri | `01_Analiz/05_Musteri_Saati_Sorulari.md` (3 oturum, senaryolu/seçenekli/nedenli, öncelik sıralı) + cevap işleme kontrol listesi | ✅ |
| H9 | Ara teslim | Bölüm A + rapor (`08_…/BMH405_Ara_Teslim_Raporu.docx/.pdf`) + sunum (`09_Sunum/`) | ✅ |
| H10 | Geliştirme, roller değişir | Referans uygulama hazır temel; `05_Uygulama/README.md` | ➕ |
| H11 | Habersiz değişiklik talebi (%15) | `06_Degisiklik_Talebi_Hazirligi/` — 10 adımlı süreç, 12 etki analizi, DT-2 gerçek provası | ✅ |
| H13 | Gizli testlerin 1/3'ü açılır | `04_…/README.md`: açılan testlere göre yeni mutant ekleme adımı | ✅ |
| H15 | Son teslim | `araclar/hepsini_uret.py` tüm belgeleri yeniden üretir ve denetler | ➕ |
| Final | Gizli testler + canlı değişiklikli sözlü savunma | `07_Sozlu_Savunma/README.md` (Naur'un üç yeteneği, kod turu, soru seti) | ✅ |

## D. Notlandırma — Hafta 3 slayt 28

| Ölçüt | Ağırlık | Hazırlık |
|---|---|---|
| Gizli kabul testleri | %30 | Ayrıntılı kurallar + sınır örnekleri (`07_Sinirdaki_Ornekler.md`); referans uygulamada paket yeşil |
| Değişiklik talebinin karşılanması | %15 | `06_Degisiklik_Talebi_Hazirligi/` |
| Hatalı sürümleri yakalama | %20 | Kara kutu paket + mutasyon testi 57/57 (`mutasyon/MUTASYON_RAPORU.md`) |
| Spesifikasyon ve karar kayıtları | %15 | `02_Spesifikasyon/`, `03_Karar_Kayitlari/`, otomatik izlenebilirlik (`Izlenebilirlik_Matrisi.xlsx`) |
| Sözlü savunma | %20 | `07_Sozlu_Savunma/` |

## E. Haftalık proje görevleri

| Hafta | İstek | Dosya | Durum |
|---|---|---|---|
| H3 ödev S4 (15 p) | Problem tanımında ≥10 belirsizlik + her biri için LLM'in sessiz varsayımı | `01_Analiz/04_Hafta3_Odev_S4.md` (15 madde) | ✅ |
| H4 D1 | Fıstık sistemi için paydaş soğanı (slayt notu) | `01_Analiz/02_Paydas_Analizi.md` + `paydas_sogani.png` | ✅ |
| H4 D1 | 6 belirsizlik türü, vurgu tekniği, belirsizlik kaydı biçimi (No, Cümle, Tür, Olası yorumlar, Soru, Karar, Kaynak; AÇIK) | `03_Belirsizlik_Kaydi.md` (biçim aynen + LLM varsayımı, öncelik, kural/KK bağı) | ✅ |
| H4 D1 | MoSCoW, Kano | `01_Analiz/06_Onceliklendirme_MoSCoW_Kano.md`, KK'larda `@Must/@Should` | ✅ |
| H4 D2 | Müşteri saati kuralları: yazılı, önceliklendirilmiş sorular; cevabı kayda işlemek | `05_Musteri_Saati_Sorulari.md` | ✅ |
| H4 → H5 | Belirsizlik kaydını güncelle + 2. müşteri saati için **3 yeni soru** | `05_Musteri_Saati_Sorulari.md` MS2 ★ işaretli 3 soru | ✅ (cevaplar 🟡) |
| H5 | Kapsam diyagramı (*ara teslimin ilk parçası*) | A1 | ✅ |
| H5 | Aktörler, kullanım senaryoları (alternatif akışlar), kullanıcı hikâyeleri | `03_Aktorler_ve_Kullanim_Senaryolari.md`, `04_Kullanici_Hikayeleri.md` | ✅ |
| H5 | Given-When-Then, sınırdaki örnekler, Gherkin | A2, `07_Sinirdaki_Ornekler.md` | ✅ |
| H5 | 4 parçalı kalite senaryosu | `08_Kalite_Senaryolari.md` (10 senaryo; KS-01, 05, 10 otomatik test) | ✅ |
| H5 → H6 | *"Projenizin kapsam diyagramını ve ilk kabul kriterlerini tamamlayın"* | A1, A2 | ✅ |
| H6 (konu başlığı) | Durum makineleri, ön/son koşul, değişmez, sözleşmeyle tasarım | A3, `10_Sozlesmeler.md` | ✅ |
| H9 (konu başlığı) | ADR | A4 | ✅ |
| H10–H11 (konu başlığı) | Sınır değer, mutasyon ve özellik tabanlı test | `04_Dogrulama_Paketi/` | ✅ |

## F. Bilgisayarda yapılamayan, grubun yapması gerekenler (🟡)

1. Grup üyelerinin adları ve numaraları: rapor kapağı (`araclar/rapor_uret.py`), sunum kapağı (`araclar/sunum_uret.py`), ADR başlıkları — sonra `python araclar/hepsini_uret.py`.
2. Kâğıt **problem tanımı belgesi** ile belirsizlik kaydındaki *Cümle* sütununu eşleştirmek; belgede olup kayıtta olmayan belirsizlikleri eklemek (`araclar/belirsizlik_verisi.py`).
3. **Müşteri saati cevaplarını** işlemek: ÖNERİ → KARAR, kaynak sütunu, ADR durumu "Kabul edildi" (`05_Musteri_Saati_Sorulari.md` sonundaki kontrol listesi).
4. Hocanın **arayüz sözleşmesi** gelince `api.py` ve `yardimci.py`'yi uyarlamak; `python araclar/openapi_uret.py` ile denetlemek.
5. Her üyenin `07_Sozlu_Savunma/README.md` §6 kontrol listesini tamamlaması.
