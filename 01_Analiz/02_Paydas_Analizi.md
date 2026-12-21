# Paydaş Analizi

> Hafta 4 Ders 1: paydaşlar ve katmanlı ("soğan") gösterim (Alexander, 2005). Slayt notu: *"Fıstık alım sistemi için de böyle bir soğan çizmelerini önerin."*

![Paydaş soğanı](../02_Spesifikasyon/diyagramlar/paydas_sogani.png)

## 1. Paydaş tablosu

| Katman | Paydaş | Sistemden ne bekler? | Neyi kaybetmekten korkar? | Hangi kural/kriter onun için? |
|---|---|---|---|---|
| İşleten | Kantar görevlisi | Kuyruğu hızlı eritmek, yanlış tartımı düzeltebilmek | Kuyrukta bekleyen öfkeli üretici, hatalı fiş | KURAL-K1..K5, KS-01, KK-06..11 |
| İşleten | Kalite uzmanı | Ölçümü bir kez girip sınıfı otomatik görmek | Sınıf kararının tartışılması | KURAL-Q1..Q5, KK-12..17 |
| İşleten | Yönetici | Günlük fiyatı kolay girmek, onay ve raporla kontrol | Yanlış fiyattan ödeme, kayıp ürün | KURAL-F1..F4, O1, R1, KK-18..26, 43 |
| İşleten | Muhasebe | Doğru kesinti, avans takibi, mükerrer ödeme olmaması | Vergi cezası, çift ödeme | KURAL-A*, D*, P*, KK-28..38, 45 |
| İşleten | Depo sorumlusu | Sınıf bazında doğru stok | Kayıtta olup depoda olmayan ürün | KURAL-S1..S3, KK-23, 26, 27 |
| Doğrudan etkilenen | **Üretici** | Adil tartım ve sınıf, tartım anındaki fiyat, hızlı ve şeffaf ödeme, avans dökümü | Haksız fire kesintisi, fiyat oyunları | B-02, B-04, B-09, KURAL-F2, R2, P6 |
| Doğrudan etkilenen | Kooperatif ortakları | Ortaklığın getirdiği hak (varsa) | Ortak olmayanla aynı muamele | **B-31 (AÇIK)** |
| Doğrudan etkilenen | Firma / kooperatif yönetimi | Kârlılık, kayıp-kaçak kontrolü | Denetimde açıklanamayan fark | KURAL-G4 (denetim izi), dört göz |
| Doğrudan etkilenen | **Nakliyeci / şoför** | Kantarda kısa bekleme | Saatlerce kuyruk | **KS-01** (kalite senaryosu) |
| Doğrudan etkilenen | Avans alan üretici | Borcunun doğru düşülmesi, kalanın görülmesi | Fazla kesinti | KURAL-A2, KK-29/30, KK-44 |
| Doğrudan etkilenen | Bilgi işlem | Kolay kurulum, yedek | Veri kaybı | ADR-005 (atomik yazma) |
| Doğrudan etkilenen | Mali müşavir | Müstahsil makbuzu, kesinti dökümü | Beyan hatası | KURAL-P6, B-17..19 |
| Geniş çevre | Gelir İdaresi (GİB) | Stopajın doğru kesilip beyan edilmesi | — | KURAL-D1 (AÇIK oran) |
| Geniş çevre | Siirt Ticaret Borsası | Tescil ücreti ve işlem bildirimi | — | B-18 |
| Geniş çevre | SGK / Bağ-Kur | (varsa) prim kesintisi | — | B-19 |
| Geniş çevre | Bankalar | Doğru IBAN, doğru tutar | — | KURAL-U4, P2 |
| Geniş çevre | Tarım ve Orman Müd. (ÇKS) | Kayıtlı üretici, destek ödemeleri | — | Kapsam dışı (Won't), ÇKS no alanı tutulur |
| Geniş çevre | Gıda denetimi | Aflatoksinli ürünün zincire girmemesi | — | KURAL-Q2 (aflatoksin → RED) |
| Geniş çevre | Alıcılar / ihracatçılar | Sınıfı doğru, temiz ürün | — | KURAL-Q3, S1 |

## 2. En kolay unutulan paydaşlar (Hafta 4 sorusu)

1. **Nakliyeci/şoför** — sistemi hiç kullanmaz ama kuyrukta bekler. Unutulursa performans gereksinimi hiç yazılmaz; hasatın ilk günü kantar kilitlenince fark edilir. → KS-01.
2. **Gıda denetimi** — aflatoksin şüphesi kuralı onun için vardır. Unutulursa sistem şüpheli ürünü "sınıf 3" diye alır. → KURAL-Q2, KK-13.
3. **Mali müşavir / GİB** — kesinti oranlarını mühendis uydurursa vergi cezası gelir. → oranlar parametre ve AÇIK.
4. **Kooperatif ortağı** — slayttaki "firma *ya da* kooperatif" ifadesindeki yapısal belirsizlik (B-31).

## 3. Etki / ilgi matrisi

| | Düşük ilgi | Yüksek ilgi |
|---|---|---|
| **Yüksek etki** | GİB, borsa, banka (*koşulları karşıla*) | Yönetici, muhasebe, firma yönetimi (*yakından yönet*) |
| **Düşük etki** | Alıcılar, yerel ekonomi (*izle*) | Üretici, kantar, kalite, depo, şoför (*bilgilendir, dinle*) |

## 4. Paydaş çatışmaları ve önerilen uzlaşma (RE adım 4)

| Çatışma | Taraflar | Önerilen uzlaşma | Durum |
|---|---|---|---|
| Fiyat hangi anın fiyatı? Fiyat artınca üretici "son fiyat", düşünce alıcı "son fiyat" ister | Üretici ↔ yönetici | **Brüt tartım anı** — tarafsız, önceden bilinen, kantar fişinde yazan an (KURAL-F2) | ÖNERİ (B-04) |
| Hız ↔ kontrol: kantar hızlı olsun ama dört göz onayı yavaşlatır | Kantar/şoför ↔ yönetim | Onay, tartım kuyruğunu durdurmaz: araç tartılıp ayrılır, onay sonradan toplu yapılabilir | ÖNERİ |
| Avans tahsili ↔ üreticinin elinde para kalması | Muhasebe ↔ üretici | FIFO tam mahsup; ödenecek asla negatif değil, kalan devreder (KURAL-A2). Kısmi mahsup oranı istenirse değişiklik talebi | ÖNERİ (B-21) |
| Nem kesintisinin oranı | Kalite ↔ üretici | Tolerans (%7) üstü kadar kesinti; şeffaf, hesaplanabilir (KURAL-Q4) | ÖNERİ (B-09) |
| Kalite itirazı | Üretici ↔ kalite | Onaya kadar yeniden ölçüm mümkün; resmî itiraz süreci müşteriye sorulacak | **AÇIK** (B-13) |
