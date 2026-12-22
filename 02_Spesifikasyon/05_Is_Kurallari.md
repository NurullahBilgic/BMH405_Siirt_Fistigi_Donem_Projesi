# İş Kuralları ve Parametreler (Spesifikasyonun Çekirdeği)

> **BMH-405 Yazılım Mühendisliği · Dönem Projesi · Siirt Fıstığı Alım ve Üretici Ödeme Sistemi**
> Bu belge spesifikasyonun "tek doğruluk kaynağı"dır. Kabul kriterleri (`kabul_kriterleri/*.feature`), durum makineleri, arayüz sözleşmesi, doğrulama paketi ve referans uygulama bu belgeye **kural numarasıyla** bağlıdır (bkz. izlenebilirlik matrisi).
>
> **Durum etiketleri:**
> `KARAR` = müşteri saatinde paydaşça verilmiş karar (kaynak sütununda yazar) ·
> `ÖNERİ` = grubun önerisi; müşteri saatinde teyit edilecek, teyit edilene kadar uygulamada **parametre** olarak tutulur ·
> `AÇIK` = cevapsız belirsizlik; asla gizli varsayıma dönüştürülmez (Hafta 4, slayt 24).
>
> Müşteri saati cevapları ortak belgede paylaşıldıkça bu belgedeki `ÖNERİ` satırları `KARAR`a çevrilir ve ilgili karar kaydı (ADR) ile belirsizlik kaydı güncellenir (spesifikasyon güdümlü döngünün 5. adımı: *Kaydet*).

---

## 1. Parametreler (değiştirilebilir; koda gömülmez — bkz. ADR-004)

| Kod | Anlamı | Varsayılan | Birim | Durum | İlgili belirsizlik |
|---|---|---|---|---|---|
| `NEM_TOLERANS` | Kesinti uygulanmayan azami nem | 7,0 | % | ÖNERİ | B-09 |
| `NEM_RED_ESIGI` | Bu değerin **üstündeki** nem ile ürün alınmaz | 12,0 | % | ÖNERİ | B-10 |
| `YABANCI_MADDE_RED_ESIGI` | Bu değerin **üstündeki** yabancı madde ile ürün alınmaz | 10,0 | % | ÖNERİ | B-10 |
| `SINIF1_KAPALI_UST` | Sınıf 1 için azami kapalı (çıtlamamış) tane oranı | 10,0 | % | ÖNERİ | B-11 |
| `SINIF2_KAPALI_UST` | Sınıf 2 için azami kapalı tane oranı | 25,0 | % | ÖNERİ | B-11 |
| `SINIF3_KAPALI_UST` | Sınıf 3 için azami kapalı tane oranı (üstü RED) | 50,0 | % | ÖNERİ | B-11 |
| `CUVAL_DARA_KG` | Çuval başına düşülen ambalaj darası | 0,5 | kg | ÖNERİ | B-07 |
| `KANTAR_AZAMI_KG` | Kantarın ölçebildiği azami ağırlık | 60 000 | kg | ÖNERİ | B-06 |
| `ASGARI_NET_KG` | Kabul edilen en küçük net ağırlık | 1,0 | kg | ÖNERİ | B-06 |
| `STOPAJ_ORANI` | Gelir vergisi stopajı (müstahsil makbuzu) | 2,0 | % | AÇIK (mevzuat teyidi: muhasebe) | B-17 |
| `BORSA_TESCIL_ORANI` | Ticaret borsası tescil ücreti | 0,2 | % | AÇIK (mevzuat teyidi: muhasebe) | B-18 |
| `SGK_KESINTI_ORANI` | SGK (Bağ-Kur) prim kesintisi | 0,0 | % | AÇIK (uygulanıp uygulanmayacağı bilinmiyor) | B-19 |
| `NAKIT_ODEME_UST_LIMIT` | Nakit ödenebilecek azami tutar; üstü banka ile | 7 000,00 | TL | AÇIK (mevzuat teyidi) | B-22 |
| `DEPO_KAPASITE_KG` | Deponun toplam kapasitesi | 500 000 | kg | ÖNERİ | B-27 |

> Not: Mevzuata bağlı oranlar (stopaj, borsa tescil, SGK, nakit sınırı) yıllara ve ürüne göre değişir; kaynaklarda %1–%4 arası farklı stopaj oranları geçmektedir. **Bu sayıları mühendis uydurmaz** (Hafta 4, slayt 23): muhasebe/mali müşavir teyidi gerekir. Uygulama bu yüzden hepsini parametre olarak tutar.

---

## 2. Ortak kurallar

- **KURAL-G1 (Saat dilimi ve "gün")** Tüm zamanlar `Europe/Istanbul` saatine göredir. "Gün", takvim günüdür (00:00:00 – 23:59:59). — ÖNERİ (B-03)
- **KURAL-G2 (Yuvarlama)** Ağırlıklar 0,1 kg'a, para tutarları 0,01 TL'ye **yarım yukarı** (ROUND_HALF_UP) yuvarlanır. Her kesinti kalemi brüt tutar üzerinden ayrı ayrı hesaplanıp ayrı ayrı yuvarlanır; toplamlar yuvarlanmış kalemlerin toplamıdır. — ÖNERİ (B-16)
- **KURAL-G3 (Para birimi)** Tüm tutarlar Türk lirasıdır (TL). Kayan nokta sayısı kullanılmaz (bkz. ADR-003). — ÖNERİ
- **KURAL-G4 (Denetim izi)** Her durum değişikliği; kim (kullanıcı), hangi rol, ne zaman, önceki/sonraki durum ve gerekçe ile değiştirilemez biçimde kaydedilir. Kayıtlar silinmez; düzeltme ters kayıt ya da iptal ile yapılır. — ÖNERİ (B-25)
- **KURAL-G5 (Yetki)** Her işlem yalnızca belirli rollerce yapılabilir (bkz. §10). Yetkisiz istek reddedilir ve hiçbir veri değişmez. — ÖNERİ (B-24)
- **KURAL-G6 (Hata yanıtı)** Her hata `{"hata_kodu", "mesaj"}` biçiminde JSON gövdeyle döner; kayıt ya da yol yoksa 404 `BULUNAMADI`, desteklenmeyen HTTP yöntemi 405 `GECERSIZ_ISTEK`, JSON nesnesi olmayan gövde / eksik zorunlu alan / yanlış tip 400 `GECERSIZ_ISTEK` (alana özgü kod varsa o kod, ör. `GECERSIZ_TARTIM`). Hatalı istek hiçbir veriyi değiştirmez. — ÖNERİ (hocanın arayüz sözleşmesi gelince onun kodlarına uyulur)
- **KURAL-G7 (Kimlik doğrulama)** Kullanıcı sisteme kullanıcı adı ve şifreyle giriş yapar; rolü, istemcinin beyanından değil hesabından gelir. Şifreler düz metin saklanmaz. Hatalı girişte 401 `GIRIS_HATALI` döner ve hangi bilginin yanlış olduğu söylenmez; art arda 5 hatalı deneme hesabı 5 dakika kilitler (429 `GIRIS_KILITLI`). Oturum 8 saat sonra ya da çıkışla biter; geçersiz ya da süresi dolmuş anahtar 401 `KIMLIK_YOK` alır. Şifresiz başlıkla kimlik yalnızca otomatik test kiplerinde kabul edilir (ADR-016). — ÖNERİ

## 3. Üretici kaydı

- **KURAL-U1** Üretici; T.C. kimlik no (TCKN), ad, soyad ile kaydedilir. Telefon, köy/ilçe, IBAN, ÇKS no ve kooperatif ortaklığı isteğe bağlıdır; kooperatif ortaklığı JSON `true`/`false` olmalıdır (`"false"` metni kabul edilmez, `GECERSIZ_ISTEK`). Sonradan yapılan her alan değişikliği denetim izine yazılır. — ÖNERİ (B-01, B-31)
- **KURAL-U2** TCKN 11 haneli, ilk hanesi 0 olmayan ve resmî sağlama algoritmasını (10. ve 11. hane) geçen bir sayı olmalıdır; aksi hâlde kayıt reddedilir (`GECERSIZ_TCKN`). — ÖNERİ (resmî TCKN algoritması; B-01)
- **KURAL-U3** Aynı TCKN ile ikinci kayıt yapılamaz (`MUKERRER_URETICI`). — ÖNERİ (B-01: aynı kişinin birden fazla bahçesi/ortağı olabilir mi?)
- **KURAL-U4** IBAN verilmişse `TR` ile başlayan 26 karakterli ve ISO 13616 mod-97 doğrulamasını geçen bir değer olmalıdır (`GECERSIZ_IBAN`). — ÖNERİ (ISO 13616; B-22)
- **KURAL-U5** Üretici `AKTIF` ya da `PASIF` olabilir. PASIF üretici için yeni teslimat açılamaz (`URETICI_PASIF`); geçmiş kayıtları ve ödemeleri etkilenmez. — ÖNERİ (B-01)

## 4. Kantar tartımı (teslimat)

- **KURAL-K1 (Ayrı fiş)** Her araç girişi ayrı bir **teslimat** ve ayrı fiş numarasıdır (`T-YYYY-NNNNNN`). Aynı üretici aynı gün birden fazla teslimat yapabilir; her biri ayrı tartılır, ayrı fiyatlanır, ayrı fişlenir. Günlük birleştirme yalnızca raporlarda yapılır. — ÖNERİ (**B-02**, slayttaki örnek belirsizlik)
- **KURAL-K2 (İki tartım)** Önce dolu araç (**brüt**) sonra boş araç (**dara**) tartılır. `0 < dara < brüt ≤ KANTAR_AZAMI_KG` olmalıdır (`GECERSIZ_TARTIM`). Ağırlıklar **önce 0,1 kg'a yuvarlanır, sonra denetlenir** (0,04 kg → 0,0 kg → reddedilir). Çuval adedi tam sayıdır (1,5 ya da `true` reddedilir). — ÖNERİ (B-06)
- **KURAL-K3 (Net ağırlık)** `net = brüt − araç darası − (çuval adedi × CUVAL_DARA_KG)`. Net, `ASGARI_NET_KG` değerinden küçük olamaz (`GECERSIZ_TARTIM`). Çuval adedi negatif olamaz; dökme teslimatta 0'dır. — ÖNERİ (B-07)
- **KURAL-K4 (Tartım zamanı)** Brüt tartım zamanı teslimatın **fiyat zamanıdır** (KURAL-F2). Dara tartım zamanı brüt tartım zamanından önce olamaz. — ÖNERİ (B-03, B-04)
- **KURAL-K5** Brüt tartım ve dara tartım bir kez yapılır; hatalı tartım, teslimatın iptal edilip yenisinin açılmasıyla düzeltilir (KURAL-I1). — ÖNERİ (B-08)

## 5. Kalite sınıflandırması

- **KURAL-Q1 (Numune ölçümleri)** Her teslimat için numuneden: nem (%), yabancı madde (%), kapalı tane oranı (%) ve aflatoksin/küf şüphesi (evet/hayır) girilir; dördü de **zorunludur** (aflatoksin alanının gönderilmemesi "şüphe yok" sayılmaz, `GECERSIZ_ISTEK`). Oranlar 0–100 arasıdır. — ÖNERİ (B-12)
- **KURAL-Q2 (Red)** Aşağıdakilerden **biri** varsa sınıf `RED` olur ve teslimat `REDDEDILDI` durumuna geçer (ürün üreticiye iade edilir, ödeme ve stok oluşmaz):
  nem > `NEM_RED_ESIGI` · yabancı madde > `YABANCI_MADDE_RED_ESIGI` · kapalı oranı > `SINIF3_KAPALI_UST` · aflatoksin/küf şüphesi = evet.
  (Eşik değerlerin **kendisi** kabul edilir: nem tam %12,0 → red değil.) — ÖNERİ (B-10, B-14)
- **KURAL-Q3 (Sınıf)** Red değilse sınıf kapalı tane oranına göre belirlenir:
  kapalı ≤ `SINIF1_KAPALI_UST` → **1**; ≤ `SINIF2_KAPALI_UST` → **2**; ≤ `SINIF3_KAPALI_UST` → **3**. — ÖNERİ (B-11)
- **KURAL-Q4 (Fire kesintisi)** `kesinti oranı = yabancı madde + max(0, nem − NEM_TOLERANS)` (yüzde puanı). `fire kg = net × kesinti oranı / 100` (0,1 kg'a yuvarlanır). `ödemeye esas ağırlık = net − fire`. — ÖNERİ (B-09)
- **KURAL-Q5** Kalite sonucu, teslimat onaylanana kadar yeniden girilebilir (son giriş geçerlidir; öncekiler denetim izinde kalır). Onaydan sonra değiştirilemez (`DURUM_GECERSIZ`). — ÖNERİ (B-13: itiraz/ikinci numune hakkı)

## 6. Günlük fiyat

- **KURAL-F1** Yönetici her gün ve her sınıf için TL/kg fiyat girer. Fiyat > 0 olmalıdır. Aynı gün içinde fiyat birden fazla kez güncellenebilir; her güncelleme bir **geçerlilik başlangıç zamanı** taşır ve eskisini silmez. Başlangıç verilmezse günün ilk fiyatı 00:00'dan, sonraki sürümler **giriş anından** geçerlidir. Yeni sürümün başlangıcı o gün/sınıfın son sürümünden **kesin olarak sonra** olmalıdır; fiyat kendi gününde giriliyorsa başlangıç giriş anından önce olamaz (geriye dönük güncelleme yok, `FIYAT_SIRASI_GECERSIZ`). — ÖNERİ (B-15)
- **KURAL-F2 (Hangi fiyat geçerli?)** Bir teslimata, **brüt tartım zamanında** yürürlükte olan fiyat uygulanır: brüt tartım ile aynı takvim gününe ait, geçerlilik başlangıcı brüt tartım zamanından **küçük ya da eşit** olan en son fiyat. Tartımdan **sonra** girilen fiyat güncellemesi o teslimatı etkilemez. — ÖNERİ (**B-04**, slayttaki örnek belirsizlik)
- **KURAL-F3** Teslimat sınıflandırıldığında uygun fiyat yoksa teslimat `FIYAT_BEKLIYOR` durumuna geçer; o güne ait ilgili sınıf fiyatı girildiğinde (geçerlilik başlangıcı tartımdan sonra olsa bile **o günün ilk fiyatı** uygulanır) otomatik olarak `FIYATLANDI` olur. — ÖNERİ (B-05)
- **KURAL-F4 (Teslimat tutarı)** `brüt tutar = ödemeye esas ağırlık × sınıf fiyatı` (0,01 TL'ye yuvarlanır). — ÖNERİ (B-16)

## 7. Onay ve depo stoku

- **KURAL-O1** Yalnızca `FIYATLANDI` durumundaki teslimat onaylanabilir. Onaylayan kullanıcı, kaliteyi giren kullanıcı ile aynı olamaz (dört göz ilkesi). — ÖNERİ (B-24)
- **KURAL-S1 (Stok girişi)** Onay anında teslimatın **ödemeye esas ağırlığı**, sınıfına ait depo stokuna eklenir. — ÖNERİ (B-26: stok fiziksel net mi, temizlenmiş ağırlık mı?)
- **KURAL-S2 (Kapasite)** Onay sonrası toplam stok `DEPO_KAPASITE_KG` değerini aşacaksa onay reddedilir (`DEPO_KAPASITESI_ASILDI`); hiçbir şey değişmez. — ÖNERİ (B-27)
- **KURAL-S3 (Stok çıkışı)** Depo sorumlusu sınıf, kg ve gerekçe (SATIS / SEVK / FIRE) ile stok çıkışı yapar. **Değişmez:** hiçbir sınıfın stoku negatif olamaz (`YETERSIZ_STOK`). — ÖNERİ (B-28)

## 8. Avans, kesintiler ve ödeme

- **KURAL-A1 (Avans)** Muhasebe bir üreticiye pozitif tutarlı avans verir. Avans faizsizdir. — ÖNERİ (B-20: vade farkı?)
- **KURAL-A2 (Mahsup sırası)** Ödeme hazırlanırken açık avanslar **en eskiden başlayarak** (FIFO) mahsup edilir. Mahsup, net hak edişi aşamaz; kalan avans borcu sonraki ödemelere devreder. Ödenecek tutar **asla negatif olmaz**. — ÖNERİ (B-21)
- **KURAL-D1 (Yasal kesintiler)** `stopaj = brüt × STOPAJ_ORANI`, `borsa tescil = brüt × BORSA_TESCIL_ORANI`, `SGK = brüt × SGK_KESINTI_ORANI` (her biri ayrı yuvarlanır, KURAL-G2). `net hak ediş = brüt − (stopaj + borsa + SGK)`. — AÇIK — oranlar mevzuata bağlı (B-17, B-18, B-19)
- **KURAL-D2 (Para korunumu — değişmez)** Her ödeme için: `brüt toplam = yasal kesintiler + avans mahsubu + ödenecek tutar` (kuruşu kuruşuna). — ÖNERİ (değişmez; B-16)
- **KURAL-P1 (Ödeme hazırlama)** Bir ödeme, tek üreticiye ait, `ONAYLANDI` durumundaki ve başka bir etkin ödemeye bağlı olmayan teslimatları kapsar (liste verilmezse hepsini). En az bir teslimat olmalıdır (`ODENECEK_TESLIMAT_YOK`). Hazırlanan ödemedeki teslimatlar `ODEMEDE` olur; avans mahsupları bu ödemeye **ayrılır** (başka ödeme aynı avansı kullanamaz). — ÖNERİ (B-23)
- **KURAL-P2 (Yöntem)** `HAVALE` için üreticinin geçerli IBAN'ı olmalıdır (`IBAN_YOK`). `NAKIT` yalnızca ödenecek tutar ≤ `NAKIT_ODEME_UST_LIMIT` ise seçilebilir (`NAKIT_LIMIT_ASILDI`). Ödenecek tutar 0,00 TL ise (hak edişin tamamı avansa gitmişse) yöntem kendiliğinden `MAHSUP` olur; banka/nakit işlemi olmadığı için IBAN ve nakit sınırı denetlenmez. MAHSUP ödemesi de aynı yaşam döngüsünden geçer (KURAL-P3): dört göz onayı gerçek bir güvencedir; "gönder" ve "sonuç" adımları bu durumda muhasebenin kayıt kapatma işaretidir. (Doğrudan ONAYLANDI → TAMAMLANDI kısayolu müşteriye sorulacak: B-22.) — ÖNERİ (B-22)
- **KURAL-P3 (Ödeme yaşam döngüsü)** `HAZIRLANDI → ONAYLANDI → GONDERILDI → TAMAMLANDI | BASARISIZ`. `BASARISIZ → GONDERILDI` (yeniden deneme). `IPTAL`; HAZIRLANDI, ONAYLANDI ve BASARISIZ durumlarından yapılabilir. Onaylayan, hazırlayan ile aynı kullanıcı olamaz (`DORT_GOZ_IHLALI`). — ÖNERİ (B-24, B-35)
- **KURAL-P4 (Tamamlanma)** Ödeme `TAMAMLANDI` olunca teslimatları `ODENDI` olur ve avans mahsupları kesinleşir. Ödeme `IPTAL` olunca teslimatları tekrar `ONAYLANDI` olur ve ayrılmış avans mahsupları geri bırakılır. — ÖNERİ (B-35)
- **KURAL-P5 (Mükerrer ödeme yok — değişmez)** Bir teslimat en fazla bir IPTAL olmayan ödemede bulunabilir — bu ödeme ya **etkin** (HAZIRLANDI/ONAYLANDI/GONDERILDI/BASARISIZ) ya da TAMAMLANDI'dır; `ODENDI` teslimat yeniden ödenemez. — ÖNERİ (değişmez; B-23)
- **KURAL-P6 (Müstahsil makbuzu)** Tamamlanan her ödeme için üretici adı, TCKN, teslimat listesi (fiş no, sınıf, ödemeye esas kg, fiyat, tutar), kesinti kalemleri, avans mahsubu ve ödenen tutarı içeren bir makbuz/döküm üretilir. (GİB e-Müstahsil entegrasyonu sınırın dışındadır; bkz. kapsam diyagramı.) — ÖNERİ (B-17)

## 9. İptal

- **KURAL-I1** Teslimat; `ONAYLANDI` öncesindeki herhangi bir durumda gerekçe yazılarak iptal edilebilir. Gerekçe boş olamaz (`GEREKCE_ZORUNLU`). — ÖNERİ (B-08, B-32)
- **KURAL-I2** `ONAYLANDI` teslimat yalnızca yönetici tarafından, ödemeye bağlı değilse ve sınıfının stoku teslimat miktarını karşılıyorsa iptal edilebilir; stok ters kayıtla düşülür. `ODEMEDE`/`ODENDI`/`REDDEDILDI`/`IPTAL` teslimat iptal edilemez (`DURUM_GECERSIZ`). — ÖNERİ (B-32)

## 10. Roller ve yetkiler (KURAL-G5)

| İşlem | KANTAR | KALITE | YONETICI | MUHASEBE | DEPO |
|---|:-:|:-:|:-:|:-:|:-:|
| Üretici kaydı / durum değişikliği | ✓ | | ✓ | ✓ | |
| Teslimat açma, brüt/dara tartımı | ✓ | | | | |
| Kalite sonucu girme | | ✓ | | | |
| Günlük fiyat girme | | | ✓ | | |
| Teslimat onayı | | | ✓ | | |
| Teslimat iptali (onay öncesi) | ✓ | | ✓ | | |
| Teslimat iptali (onay sonrası) | | | ✓ | | |
| Avans verme | | | | ✓ | |
| Ödeme hazırlama / gönderme / sonuç | | | | ✓ | |
| Ödeme onayı | | | ✓ | | |
| Ödeme iptali | | | ✓ | ✓ | |
| Stok çıkışı | | | | | ✓ |
| Parametre değiştirme | | | ✓ | | |
| Raporlar ve sorgular | ✓ | ✓ | ✓ | ✓ | ✓ |

## 11. Raporlama

- **KURAL-R1 (Günlük alım raporu)** Bir tarih için: onaylanmış (ONAYLANDI/ODEMEDE/ODENDI) teslimat sayısı, toplam net kg, toplam ödemeye esas kg, sınıf bazında kg ve brüt tutar, reddedilen teslimat sayısı, iptal edilen teslimat sayısı. Teslimatın günü **brüt tartım zamanının** günüdür. — ÖNERİ (B-29)
- **KURAL-R2 (Üretici ekstresi)** Bir üretici için: teslimatlar (fiş, tarih, sınıf, kg, tutar, durum), verilen avanslar, kalan avans borcu (= açık avans bakiyesi + henüz tamamlanmamış ödemelere ayrılmış mahsup; ikisi ayrıca gösterilir), ödemeler, toplam hak ediş ve toplam ödenen. — ÖNERİ (B-29)
- **KURAL-R3 (Stok raporu)** Sınıf bazında güncel stok ve toplam doluluk oranı. — ÖNERİ (B-29)
- **KURAL-R4 (Sorgular)** Teslimat listesi üreticiye, duruma ve brüt tartım gününe göre süzülebilir; süzgeçler birlikte (VE) uygulanır. Henüz brüt tartımı yapılmamış teslimat hiçbir güne ait sayılmaz. Var olmayan kayıt numarası (sayı olmayan numara dahil) 404 `BULUNAMADI` döner. — ÖNERİ (B-29)

## 12. Bilerek dışarıda bırakılanlar (Won't — bu sürümde değil)

Fıstık satışı/ihracat faturası, kurutma/işleme hattı takibi, üreticinin mobil uygulaması, GİB e-Müstahsil'e doğrudan gönderim, banka API'sinin kendisi, kantarın donanım yazılımı. (Bunlar sınırın dışındadır; sistem yalnızca onlarla **konuşur** — Hafta 5, slayt 7.)
