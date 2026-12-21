# Kapsam Diyagramı (Sistem Sınırı)

> Hafta 5: *"Kapsam diyagramı, sistemi ortada tek bir kutu, dış dünyayı etrafındaki kutular, aralarındaki bilgi akışlarını üzerinde ne aktığı yazan oklar olarak gösteren çizimdir"* (DeMarco, 1978). Sistem sınırı, **neyi inşa edeceğimizi** ve **neyle yalnızca konuşacağımızı** ayırır. Ara teslimin ilk parçasıdır.

![Kapsam diyagramı](diyagramlar/kapsam_diyagrami.png)

(Vektörel sürüm: `diyagramlar/kapsam_diyagrami.svg` · üreten betik: `araclar/diyagram_ciz.py`)

## Bilgi akışları

| Dış varlık | Tür | Sisteme giren | Sistemden çıkan | Sınır kararı |
|---|---|---|---|---|
| Üretici | İnsan (dolaylı) | TCKN, ad-soyad, IBAN | fiş, kalite sonucu, makbuz, ekstre | İlk sürümde sistemi kendisi kullanmaz; bilgileri görevliler girer |
| Kantar görevlisi | İnsan (aktör) | plaka, brüt/dara, çuval, iptal gerekçesi | fiş no, net kg | İçeride |
| Kalite uzmanı | İnsan (aktör) | nem, yabancı madde, kapalı oran, aflatoksin | sınıf, fire, ödemeye esas kg | İçeride |
| Yönetici | İnsan (aktör) | fiyatlar, onaylar, parametreler | günlük rapor | İçeride |
| Muhasebe | İnsan (aktör) | avans, ödeme talimatı, banka sonucu | ödeme/kesinti dökümü, ekstre | İçeride |
| Depo sorumlusu | İnsan (aktör) | stok çıkışı | stok durumu | İçeride |
| Banka | Dış sistem | ödeme sonucu | havale talimatı | **Dışarıda**: sonucu muhasebe girer; banka API'si Could |
| GİB e-Müstahsil | Dış sistem | — | makbuz verisi (döküm) | **Dışarıda** (Won't) |
| Ticaret borsası | Dış sistem | referans fiyat (bilgi) | tescil dökümü | **Dışarıda** |
| Kantar cihazı | Dış donanım | ağırlık okuması | — | **Dışarıda**; elle giriş, otomatik okuma Could |
| SMS servisi | Dış sistem | — | bildirim | **Dışarıda** (Could) |

## Hafta 5 sorusunun cevabı: Bir agent kapsam diyagramını kendi başına doğru çizebilir mi?

Taslağı çizebilir; ama **hangi dış sistemlerin gerçekten var olduğunu ve hangi bilgiyi verebildiklerini bilemez.** Örneğin firmanın kantarının bilgisayara bağlanabilen bir modeli olup olmadığı, bankanın toplu ödeme dosyası kabul edip etmediği ya da muhasebenin GİB'e kendi yazılımıyla mı gönderdiği ancak paydaşa sorularak öğrenilir. Bu yüzden kesikli kutuların her biri müşteri saati sorusudur (B-22, B-30 ve `05_Musteri_Saati_Sorulari.md`). Her dış kutu aynı zamanda Brooks'un **uyum** zorluğunun haritasıdır: o kutunun kuralları bize dışarıdan dayatılır.

## Kaynak metin (Mermaid, araçsız düzenleme için)

```mermaid
flowchart LR
  U[Üretici] -- TCKN, IBAN --> S((Siirt Fıstığı Alım ve Ödeme Sistemi))
  S -- fiş, makbuz, ekstre --> U
  KG[Kantar görevlisi] -- brüt/dara, çuval --> S
  S -- fiş no, net --> KG
  KU[Kalite uzmanı] -- nem, ym, kapalı, aflatoksin --> S
  S -- sınıf, fire --> KU
  Y[Yönetici] -- fiyat, onay, parametre --> S
  S -- günlük rapor --> Y
  M[Muhasebe] -- avans, ödeme talimatı, banka sonucu --> S
  S -- ödeme dökümü --> M
  D[Depo sorumlusu] -- stok çıkışı --> S
  S -- stok durumu --> D
  S -. havale talimatı .-> B[Banka]
  B -. ödeme sonucu .-> S
  S -. makbuz verisi .-> G[GİB e-Müstahsil]
  S -. tescil dökümü .-> TB[Ticaret borsası]
  KC[Kantar cihazı] -. ağırlık .-> S
  S -. bildirim .-> SMS[SMS servisi]
```
