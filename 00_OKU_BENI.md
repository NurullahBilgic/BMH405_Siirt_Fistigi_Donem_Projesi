# BMH-405 Dönem Projesi — Siirt Fıstığı Alım ve Üretici Ödeme Sistemi

> Siirt Üniversitesi · BMH-405 Yazılım Mühendisliği · Dr. Musa Ataş · 2026–2027 Güz
> Proje duyurusu: Hafta 3, Ders 2, slayt 24–28 (`Downloads\BMH405_Hafta03_Surec.pptx`)

## Değerlendirici için 5 dakikalık yol (Hafta 3, slayt 26: ara teslimde istenenler)

| İstenen | Tek dosya | Durum |
|---|---|---|
| Kapsam diyagramı | [`02_Spesifikasyon/02_Kapsam_Diyagrami.md`](02_Spesifikasyon/02_Kapsam_Diyagrami.md) | Hazır |
| Kabul kriterleri | [`02_Spesifikasyon/06_Kabul_Kriterleri.md`](02_Spesifikasyon/06_Kabul_Kriterleri.md) (Gherkin: `kabul_kriterleri/*.feature`) | Hazır; ⚑ işaretli sayılar müşteri teyidi bekliyor |
| Durum makineleri | [`02_Spesifikasyon/09_Durum_Makineleri.md`](02_Spesifikasyon/09_Durum_Makineleri.md) | Hazır |
| Karar kayıtları | [`03_Karar_Kayitlari/README.md`](03_Karar_Kayitlari/README.md) (iş kararları önce) | Hazır; "Karar sahibi" adları grupta |
| Kara kutu doğrulama paketi | [`04_Dogrulama_Paketi/README.md`](04_Dogrulama_Paketi/README.md) | Hazır |
| Belirsizlik kaydı (Hafta 4) | [`01_Analiz/03_Belirsizlik_Kaydi.md`](01_Analiz/03_Belirsizlik_Kaydi.md) | Hazır; **kaynak/karar sütunları müşteri saati cevaplarıyla doldurulacak** |

Hepsi tek belgede: `08_Rapor_ve_Tablolar/BMH405_Ara_Teslim_Raporu.pdf`. Bu altı kalem dışındaki her şey **ek**tir (aşağıdaki "Ekler" tablosu): istenmedi, değerlendirmeyi kolaylaştırmak ve sonraki haftalara (değişiklik talebi, hatalı sürüm yakalama, sözlü savunma) hazırlık için eklendi.

> **Bağımsızlık sınırı (açıkça):** Referans uygulamayı, testleri ve mutantları aynı grup yazdı. Hafta 3'teki uyarı burada da geçerli: *aynı kaynak aynı varsayımla testleri de yazarsa testler kodu değil varsayımı doğrular.* Mutasyon skoru yalnızca **kendi** uygulamamızın bozulmuş hâllerini yakaladığımızı gösterir; hocanın hatalı sürümlerinde farklı yorumlar olabilir. Bu riski azaltmak için: kurallar koddan önce yazıldı, dört bağımsız inceleme yaptırıldı (biri 13 spesifikasyon–kod çelişkisi, biri testin denetlemediği 8 senaryo iddiası buldu), ÖNERİ'ye dayanan bulgular raporda ayrıca işaretlenir (`araclar/hatali_surum_raporu.py`).

## Önce bunu okuyun

1. **Ne istendi?** → [`00_Hoca_Gereksinim_Kontrol_Listesi.md`](00_Hoca_Gereksinim_Kontrol_Listesi.md): slaytlardaki her istek ve onu karşılayan dosya.
2. **Teslim edilecek rapor** → `08_Rapor_ve_Tablolar/BMH405_Ara_Teslim_Raporu.docx` (ve `.pdf`)
3. **Sunum** → `09_Sunum/BMH405_Ara_Teslim_Sunumu.pptx` (ve `.pdf`, konuşmacı notlu)
4. **Grubun tamamlaması gerekenler** (bilgisayarda yapılamayanlar) → kontrol listesinin **F** bölümü: grup adları, kâğıt problem tanımıyla eşleştirme, müşteri saati cevapları, hocanın arayüz sözleşmesi.

> ⚠️ **Önemli:** Derste kâğıt olarak dağıtılan *problem tanımı belgesi* ve *sabit arayüz sözleşmesi* bu bilgisayarda bulunamadı. Bu yüzden bütün kararlar **ÖNERİ** (müşteriye teyit edilecek) ya da **AÇIK** (cevap bekliyor) olarak işaretlendi; hiçbiri gizli varsayım değildir. Mevzuata bağlı oranlar (stopaj, borsa tescil, SGK, nakit sınırı) koda gömülmedi, parametre yapıldı.

## Klasörler

**Ara teslim kalemleri:**

| Klasör | İçerik | Ara teslimdeki yeri |
|---|---|---|
| `01_Analiz/` | Problem anlayışı, paydaş analizi, **belirsizlik kaydı** (35), Hafta 3 ödevi S4, müşteri saati soruları, MoSCoW/Kano | Belirsizlik kaydı |
| `02_Spesifikasyon/` | Sözlük, **kapsam diyagramı**, aktörler ve kullanım senaryoları, kullanıcı hikâyeleri, **iş kuralları** (tek doğruluk kaynağı), **kabul kriterleri** (67, Gherkin), sınırdaki örnekler, kalite senaryoları, **durum makineleri**, sözleşmeler, arayüz sözleşmesi + OpenAPI, diyagramlar | Kapsam, kabul kriterleri, durum makineleri |
| `03_Karar_Kayitlari/` | **15 ADR**, reddedilen seçenekleriyle | Karar kayıtları |
| `04_Dogrulama_Paketi/` | **Kara kutu doğrulama paketi** (67 test fonksiyonu / 162 test durumu), mutasyon testi (57/57) | Doğrulama paketi |
| `08_Rapor_ve_Tablolar/` | Rapor (docx/pdf), izlenebilirlik matrisi ve belirsizlik kaydı (xlsx/md), ekran görüntüleri | Teslim |
| `09_Sunum/` | Ara teslim / savunma sunumu (pptx/pdf) | Teslim |

**Ekler (istenmedi; sonraki haftalara hazırlık):**

| Klasör / dosya | İçerik | Ne işe yarar |
|---|---|---|
| `05_Uygulama/` | Çalışan referans uygulama (Python/Flask) ve web arayüzü | Spesifikasyonun uygulanabilir ve paketin çalışır olduğunu gösterir |
| `04_Dogrulama_Paketi/mutasyon/`, `KAPSAM_RAPORU.md` | Mutasyon testi, kod kapsamı | Paketin hata yakalama gücünü ölçer (notun %20'si: hatalı sürüm yakalama) |
| `04_Dogrulama_Paketi/bulgular/` + `araclar/hatali_surum_raporu.py` | Hatalı sürüm bulgu raporu aracı ve örneği | Hafta 13'te hocanın sürümleri gelince tek komutla bulgu raporu |
| `06_Degisiklik_Talebi_Hazirligi/` | Süreç, 12 olası talebin etki analizi, gerçek prova (DT-2) | Hafta 11 canlı değişiklik talebi (%15) |
| `07_Sozlu_Savunma/` | Naur'un üç yeteneğine göre savunma hazırlığı | Final sözlü savunma (%20) |
| `araclar/` | Belgeleri, diyagramları, sözleşmeyi, raporu ve sunumu **tek kaynaktan** üreten ve denetleyen betikler | Tutarlılık (ADR-012) |

## Hızlı başlangıç

```powershell
pip install -r requirements.txt
```

Uygulamayı çalıştırıp tarayıcıda açmak (http://127.0.0.1:5000):

```powershell
python 05_Uygulama\calistir.py --test
```

Demo verisi yüklemek (uygulama çalışırken, ayrı pencerede):

```powershell
python araclar\ornek_veri_yukle.py
```

Doğrulama paketini çalıştırmak (~1 dk):

```powershell
cd 04_Dogrulama_Paketi; python -m pytest -q
```

Her şeyi yeniden üretip tüm denetimleri çalıştırmak (belgeler, izlenebilirlik, Gherkin, OpenAPI, diyagramlar, testler, rapor, sunum, PDF):

```powershell
python araclar\hepsini_uret.py
```

## Nasıl düzenlenir? (tek kaynak ilkesi, ADR-012)

| Değiştirmek istediğiniz | Düzenleyeceğiniz dosya | Sonra |
|---|---|---|
| Belirsizlik kaydı | `araclar/belirsizlik_verisi.py` | `python araclar\hepsini_uret.py` |
| Kabul kriterleri | `araclar/kabul_kriteri_verisi.py` (+ ilgili test) | aynı |
| İş kuralları | `02_Spesifikasyon/05_Is_Kurallari.md` | aynı (her kuralın KK'sı var mı denetlenir) |
| Grup adları | `araclar/rapor_uret.py`, `araclar/sunum_uret.py`, ADR başlıkları | aynı |

`01_Analiz/03_…`, `04_…`, `05_…`, `02_Spesifikasyon/06_Kabul_Kriterleri.md`, `kabul_kriterleri/*.feature`, `openapi.yaml`, diyagramlar, rapor ve sunum **üretilen** dosyalardır; elle düzenlenmez.

## Doğrulama durumu (son çalıştırma)

- Belge üretimi: **Denetim: TEMİZ** — her senaryo tek bir olayı sınıyor (Hafta 5, slayt 23), durum makinesi tablosu + Mermaid + kod aynı geçişleri içeriyor, her KK'nın testi var, her test bir KK'ya bağlı, 45 kuralın hepsi en az bir KK ile kapsanıyor, 35 belirsizliğin hepsi bir kurala/KK'ya bağlı, 106 Gherkin senaryosu resmî ayrıştırıcıdan geçiyor.
- Arayüz sözleşmesi: OpenAPI 3.0 şemasına uygun; 32 işlem uygulamadaki uç noktalarla birebir; uçtan uca akıştaki **gerçek yanıtlar** fazla alana izin vermeyen şemalarla doğrulanıyor (sözleşme testi).
- Doğrulama paketi: tüm testler geçiyor (performans testi dahil).
- Mutasyon testi: 57/57 bilinçli hata yakalandı.
- Kod kapsamı (kara kutu paketi → referans uygulama): %96,7; kalan satırların yorumu `04_Dogrulama_Paketi/KAPSAM_RAPORU.md`'de.
- Dört bağımsız inceleme yapıldı (kod–spesifikasyon, spesifikasyon–uygulama, hoca gözüyle ders kurallarına uygunluk, kabul kriteri–test uyumu); bilgisayarda düzeltilebilen bulguların hepsi düzeltildi (ör. KURAL-F2 açığı → ADR-015; çok olaylı kriterler tek olaylı senaryolara bölündü; senaryonun iddia edip testin denetlemediği 8 nokta teste eklendi; kapsam diyagramında aktörler sınırın dışına alındı). Grubun yapması gerekenler kontrol listesinin F bölümünde.
