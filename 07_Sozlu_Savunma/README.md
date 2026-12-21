# Sözlü Savunma Hazırlığı (final haftası · notun %20'si)

> Hafta 2 (Naur, 1985): Teoriye sahip programcı üç şey yapabilir: **(1) dünyayla eşlemeyi açıklar** — programın hangi parçası gerçek dünyadaki hangi duruma karşılık geliyor; **(2) gerekçeyi açıklar** — her parça neden öyle; **(3) değişikliğe cevap verir** — bir isteğin nereyi etkileyeceğini bilir. Slayt: *"Final haftasındaki sözlü savunmada tam olarak bu üç yetenek sorulacak. Özellikle 3. madde 'canlı değişiklik' sorusunun kendisidir."*
> Hafta 3: *"AI kullanımı serbest. … 'O kısmı arkadaşım yaptı' cevabı geçerli değildir."* → **Her grup üyesi bu belgenin tamamına hâkim olmalıdır.**

## 1. Dünyayla eşleme (Naur yeteneği 1)

| Gerçek dünya | Spesifikasyon | Kod | Test |
|---|---|---|---|
| Aracın dolu tartılması | KURAL-K2, K4 (tartım anı = fiyat anı) | `servis.brut_tartim` (servis.py:229) | KK-06, 08 |
| Çuvalların ağırlığı | KURAL-K3, `CUVAL_DARA_KG` | `alan.net_agirlik` (alan.py:59) | KK-06, 07 |
| Çıtlak / kapalı fıstık | KURAL-Q3 kapalı oran → sınıf | `alan.siniflandir` (alan.py:89) | KK-12 |
| Yaş ürünün kuruyunca fire vermesi | KURAL-Q4 nem toleransı | `alan.siniflandir` | KK-14, 15 |
| Aflatoksin (gıda güvenliği) | KURAL-Q2 → RED | `alan.siniflandir` | KK-13, 17 |
| Sabah ilan edilen, öğlen değişen fiyat | KURAL-F1–F3, fiyat sürümleri | `alan.uygulanacak_fiyat` (alan.py:117), `servis.fiyat_gir` (servis.py:154) | KK-18–22b |
| Gübre/ilaç avansı | KURAL-A1, A2 (FIFO) | `alan.avans_mahsubu` (alan.py:144) | KK-29, 30 |
| Müstahsil makbuzu, stopaj, borsa tescili | KURAL-D1, P6 | `alan.yasal_kesintiler` (alan.py:136), `servis.makbuz` (servis.py:507) | KK-28, 45 |
| Müdürün imzası / iki imza | KURAL-O1, P3 (dört göz) | `servis.teslimat_onayla` (servis.py:300), `servis.odeme_islem` (servis.py:463) | KK-25, 33 |
| Depo, sevkiyat | KURAL-S1–S3 | `servis._stok_hareket`, `stok_cikis` (servis.py:357, 365) | KK-23, 26, 27 |

## 2. Gerekçeler (Naur yeteneği 2) — "Neden böyle?" sorularına hazır cevaplar

| Soru | Kısa cevap | Dayanak |
|---|---|---|
| Neden brüt tartım anının fiyatı? | Tarafsız, önceden bilinen, fişte yazan an. Ödeme anı haftalar sonra olabilir; kalite anı kalite uzmanının sırasına bağlı olur (manipülasyon). | ADR-007, B-04 |
| Aynı gün iki teslimatı neden birleştirmediniz? | Farklı sınıf ve farklı fiyat anı tek kayıtta temsil edilemez. | ADR-008, B-02 |
| Neden float değil Decimal? | 0,1+0,2 ≠ 0,3; para korunumu her ödemede kuruşu kuruşuna sağlanmalı (D-3). | ADR-003 |
| Kesintileri neden ayrı ayrı yuvarlıyorsunuz? | Makbuzda her kalem ayrı yazılır; toplamın yuvarlanması kalemlerle tutmayan makbuz üretir. | KURAL-G2, KK-28b |
| Oranları neden koda yazmadınız? | Mevzuat ve müşteri kararı belirsiz (AÇIK); değişince yazılımcı beklenmesin. | ADR-004, KS-07 |
| Neden tartım düzeltilemiyor? | Kantar hilesinin en kolay yolu; iptal + yeni kayıt izde iz bırakır. | ADR-011 |
| Neden mahsup net hak ediş üzerinden? | Yasal kesinti üreticinin avans borcuna eklenmiş olmasın; stopaj matrahı brüttür. | ADR-009 |
| Ödenecek neden asla negatif değil? | Sistem üreticiden para talep etmez; kalan avans devreder. | KURAL-A2, D-4 |
| Neden gönderilmiş ödeme iptal edilemez? | Para bankadadır; sonucu beklenmeden iptal çift ödemeye yol açar. | KURAL-P3, P5 |
| Neden JSON dosyası, veritabanı değil? | Ara teslim için sıfır kurulum; kalıcılık tek noktadan (`_kaydet/_yukle`), SQLite'a geçiş yerel. | ADR-005 |
| Testler neden HTTP üzerinden? | Hocanın hatalı sürümlerine karşı aynen çalışabilmesi için (kara kutu). | ADR-001 |
| Testlerinizin iyi olduğunu nereden biliyorsunuz? | Mutasyon raporundaki bütün bilinçli hataları yakalıyor; ilk ölçümde 24'ten 2'si kaçmıştı, yeni testler yazdık. Hayatta kalan bir mutantın eşdeğer olduğunu da gösterebiliyoruz (M26 notu). | ADR-013 |
| Neden sabit +03:00? | Türkiye 2016'dan beri yaz saati uygulamıyor; "gün" sınırı fiyatı belirler. | ADR-006, KK-21 |
| Fiyat yoksa neden kantar durmuyor? | Şoför kuyruğu (unutulan paydaş); fiyat gelince otomatik fiyatlanır. | ADR-014 |
| Testleriniz hep geçiyordu; yine de hata var mıydı? | Evet. İkinci bağımsız inceleme, tartımdan sonra girilen fiyatın teslimatı etkileyebildiğini buldu (KURAL-F2 ihlali). Testler hep açık başlangıç zamanı verdiği için görmüyordu. Düzelttik, KK-22c'yi ve onu koruyan mutantları ekledik. | ADR-015, KK-22c |
| Kod kapsamınız kaç, neden %100 değil? | %95'in üzerinde; kalan satırlar test modunda çalışmayan kalıcılık kodu (KK-54 ayrı süreçte sınar) ve savunma amaçlı yakalayıcılar. Kapsamı hedef değil el feneri olarak kullandık: IBAN güncellemesinin hiç denenmediğini o gösterdi. | `KAPSAM_RAPORU.md`, KK-57..61 |
| Eşdeğer mutant nedir, sizde var mıydı? | Kodu değiştirip davranışı değiştirmeyen mutant. İki tane bulduk (M26'nın ilk hâli, M55'in ilk hâli); hiçbir test onları yakalayamazdı, çünkü yakalanacak bir hata yoktu. "Hayatta kalan mutant = eksik test" her zaman doğru değil. | MUTASYON_RAPORU |
| OpenAPI dosyanız kodla tutarlı mı? | Üretici, uçtan uca akıştaki her yanıtı fazla alana izin vermeyen şemayla doğruluyor; sapma varsa üretim hattı duruyor. İlk çalıştırmada `sinif: null` sapmasını yakaladı. | `araclar/openapi_uret.py` |
| Neden her şey ÖNERİ? | Problem tanımı bilerek belirsiz; müşteri cevabı olmadan verilen her karar gizli varsayımdır. Biz onları görünür kıldık. | Hafta 4 |

## 3. Değişikliğe cevap (Naur yeteneği 3) — canlı değişiklik

**Yöntem (5 adım, sesli düşünerek):** (1) Talebi tekrar et, belirsizliği sor → (2) izlenebilirlik matrisinden kuralı ve KK'yı bul → (3) önce testi yaz/değiştir, kırmızıyı göster → (4) doğru katmanda değiştir → (5) tüm paketi çalıştır.

Prova edilmiş: **DT-2** (`06_Degisiklik_Talebi_Hazirligi/DT-2_prova.diff`). Diğer 11 olası talebin etki analizi aynı klasörde.

Canlı değişiklik sorusu gelirse bakılacak yerler:

| Talep türü | İlk bakılacak yer |
|---|---|
| Bir eşik/oran/sınır | `parametreler.py` → kod değişmez, `PUT /parametreler` |
| Bir hesap kuralı (sınıf, fire, kesinti, mahsup) | `alan.py` (saf fonksiyon) + ilgili KK testi |
| Yeni durum / geçiş | `durumlar.py` tablosu → `servis.py` → `diyagram_ciz.py` (diyagram kendiliğinden güncellenir) |
| Yeni rol yetkisi | `servis._yetki(...)` çağrısı + `test_KK42b` matrisi |
| Yeni alan / uç nokta | `api.py` (adaptör) + `openapi_uret.py` (sözleşme denetimi) |

## 4. 5 dakikalık kod turu (ekranda gösterilecek sıra)

1. `02_Spesifikasyon/diyagramlar/kapsam_diyagrami.png` — sınır (30 sn)
2. `02_Spesifikasyon/09_Durum_Makineleri.md` diyagram → `fistik/durumlar.py` tablosu: "diyagram buradan çiziliyor" (60 sn)
3. Bir isteğin yolculuğu: `POST /teslimatlar/{id}/kalite` → `api.py:171 t_kalite` → `servis.py:266 kalite_gir` → `alan.py:89 siniflandir` + `alan.py:117 uygulanacak_fiyat` → `_iz` + `_kaydet` (90 sn)
4. Aynı kuralın testi: `test_02_kantar_ve_kalite.py::test_KK12_sinif_sinirlari` ve `.feature` karşılığı (45 sn)
5. `python -m pytest -q` canlı çalıştır; ardından `MUTASYON_RAPORU.md` (45 sn)
6. Web arayüzünde bir teslimatı baştan sona: `python araclar/ornek_veri_yukle.py` ile hazır veri (30 sn)

## 5. Olası sorular (rol bazlı) — her üye hepsine cevap verebilmeli

**Belirtici'ye:** En zor belirsizlik hangisiydi, neden? (B-04 fiyat anı: iki paydaşın çıkarı ters) · LLM'in sessiz varsayımına bir örnek? (`04_Hafta3_Odev_S4.md`) · Hangi kararı müşteri değiştirirse en çok iş çıkar? (ADR-007 → DT-3, 🔴) · Kalite senaryosundaki 500 ms nereden geldi? (ÖNERİ, B-30; müşteri saatinde sorulacak — sayıyı mühendis uydurmaz, paydaş belirler).

**Doğrulayıcı'ya:** Bir sınır değer testini göster · Testler neden birbirinden bağımsız? (`/_test/sifirla`) · Özellik tabanlı test neyi buldu/ne sınıyor? · Hatalı sürümde bir test kırılırsa hatayı nasıl yerelleştirirsin? (test adı → KK → kural → matristeki modül).

**İzlenebilirlik sorumlusuna:** KURAL-A2 değişirse hangi testler kırmızı olur? (matristen: KK-29, 30) · Bir ADR'nin yerini nasıl alırsınız? · "Denetim: TEMİZ" neyi garanti eder, neyi etmez? (bağlantıların varlığını; doğruluğunu değil).

**Herkese:** Bu projede AI'yı nerede kullandınız, nerede kullanmadınız; AI çıktısını nasıl doğruladınız? (Cevap dürüst olmalı: üretilen her şey testten, mutasyon ölçümünden ve kod okumasından geçti; anlamadığımız satır yok.)

## 6. Savunmadan önce son kontrol

- [ ] Her üye `05_Uygulama` ve `04_Dogrulama_Paketi`'ni kendi bilgisayarında sıfırdan kurup çalıştırdı
- [ ] Her üye §2'deki 15 soruyu yüksek sesle cevapladı
- [ ] Her üye en az bir canlı değişikliği (§3 tablosundan) kendi başına yaptı
- [ ] Müşteri saatlerinde gelen cevaplar belirsizlik kaydına ve ADR'lere işlendi (AÇIK sayısı güncel)
- [ ] Hafta 13'te açılan gizli testlere göre yeni mutantlar eklendi
