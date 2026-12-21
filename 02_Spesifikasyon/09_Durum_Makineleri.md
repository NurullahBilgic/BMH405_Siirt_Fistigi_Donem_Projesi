# Durum Makineleri

> Ara teslimin (Hafta 9) zorunlu parçası. Gösterim: `olay [koruma koşulu] / eylem`. **Tabloda olmayan her (durum, olay) çifti reddedilir: `409 DURUM_GECERSIZ`** — bu, kabul kriteri KK-49/KK-50 ile kara kutudan sınanır.
> **Kaynak bu belgedir:** tablolar ve Mermaid kaynakları spesifikasyon olarak önce yazıldı (Hafta 8); referans uygulamanın `durumlar.py` tabloları bunlardan uyarlandı. `araclar/belge_uret.py` her çalıştırmada üç yerdeki (kaynak → hedef) geçiş kümelerini — bu tablo, aşağıdaki Mermaid kaynağı ve kod — karşılaştırır; biri diğerinden saparsa denetim başarısız olur. PNG diyagramlar kodun tablolarından çizilir (`araclar/diyagram_ciz.py`), bu yüzden aynı denetimle korunur.
> Ad çakışmasına dikkat: **Teslimat.ONAYLANDI** (yönetici kabul etti) ile **Ödeme.ONAYLANDI** (ödeme dört göz onayı aldı), **Teslimat.IPTAL** ile **Ödeme.IPTAL** farklı makinelerin durumlarıdır; avansın "AÇIK" durumu (§3) belirsizlik kaydındaki "AÇIK" etiketiyle ilgili değildir.

## 1. Teslimat

![Teslimat durum makinesi](diyagramlar/durum_teslimat.png)

| Kaynak durum | Olay | Koruma koşulu | Hedef | Eylem / yan etki | Rol | Kural |
|---|---|---|---|---|---|---|
| (başlangıç) | teslimat aç | üretici AKTIF | ACIK | fiş no üret | KANTAR | K1, U5 |
| ACIK | brüt tartım | 0 < kg ≤ KANTAR_AZAMI | BRUT_TARTILDI | brüt ve **fiyat anı** kaydı | KANTAR | K2, K4 |
| BRUT_TARTILDI | dara tartım | 0 < dara < brüt; net ≥ ASGARI; çuval ≥ 0; zaman ≥ brüt zamanı | TARTILDI | net hesabı | KANTAR | K2, K3, K4 |
| TARTILDI, FIYAT_BEKLIYOR, FIYATLANDI | kalite | red koşulu var | REDDEDILDI | — (stok, ödeme yok) | KALITE | Q2 |
| ″ | kalite | kabul ∧ fiyat yok | FIYAT_BEKLIYOR | sınıf, fire, esas kg | KALITE | Q3, Q4, F3 |
| ″ | kalite | kabul ∧ fiyat var | FIYATLANDI | + birim fiyat, tutar | KALITE | F2, F4 |
| FIYAT_BEKLIYOR | fiyat girildi | o gün, o sınıf | FIYATLANDI | günün ilk fiyatı, tutar | YONETICI (dolaylı) | F3 |
| FIYATLANDI | onay | onaylayan ≠ kaliteyi giren; kapasite yeterli | ONAYLANDI | stok += esas kg | YONETICI | O1, S1, S2 |
| ONAYLANDI | ödeme hazırlandı | aynı üretici; başka etkin ödemede değil | ODEMEDE | avans payı ayrılır | MUHASEBE | P1, P5 |
| ODEMEDE | ödeme iptal | — | ONAYLANDI | avans payı geri | MUHASEBE/YONETICI | P4 |
| ODEMEDE | ödeme tamamlandı | — | ODENDI | mahsup kesinleşir | MUHASEBE | P4 |
| ACIK, BRUT_TARTILDI, TARTILDI, FIYAT_BEKLIYOR, FIYATLANDI | iptal | gerekçe dolu | IPTAL | — | KANTAR/YONETICI | I1 |
| ONAYLANDI | iptal | gerekçe dolu ∧ sınıf stoku ≥ esas kg | IPTAL | stok −= esas kg (ters kayıt) | YONETICI | I2 |

**Son durumlar:** REDDEDILDI, ODENDI, IPTAL — hiçbir olay kabul etmez.

**Durum değişmezleri**
- `TARTILDI` ve sonrasında: `net_kg ≥ ASGARI_NET_KG` ve `brut_kg > dara_kg > 0`.
- `FIYATLANDI`, `ONAYLANDI`, `ODEMEDE`, `ODENDI` ⇒ `tutar = yuvarla(odemeye_esas_kg × birim_fiyat)` ve `birim_fiyat`, brüt tartım anında geçerli fiyattır.
- `ONAYLANDI`, `ODEMEDE`, `ODENDI` ⇒ teslimatın esas kg'ı stoka girmiştir; `IPTAL` (onay sonrası) ⇒ ters kaydı yapılmıştır.
- `ODEMEDE` ⇔ teslimat tam olarak bir etkin (HAZIRLANDI/ONAYLANDI/GONDERILDI/BASARISIZ) ödemededir.

## 2. Ödeme

![Ödeme durum makinesi](diyagramlar/durum_odeme.png)

| Kaynak | Olay | Koruma | Hedef | Eylem | Rol |
|---|---|---|---|---|---|
| (başlangıç) | hazırla | ≥1 uygun teslimat; HAVALE ⇒ IBAN; NAKIT ⇒ ≤ limit | HAZIRLANDI | kesinti + FIFO mahsup hesabı, teslimatlar ODEMEDE | MUHASEBE |
| HAZIRLANDI | onay | onaylayan ≠ hazırlayan | ONAYLANDI | — | YONETICI |
| ONAYLANDI, BASARISIZ | gönder | — | GONDERILDI | — | MUHASEBE |
| GONDERILDI | sonuç (başarılı) | — | TAMAMLANDI | teslimatlar ODENDI, mahsup kesin | MUHASEBE |
| GONDERILDI | sonuç (başarısız) | — | BASARISIZ | açıklama kaydı | MUHASEBE |
| HAZIRLANDI, ONAYLANDI, BASARISIZ | iptal | — | IPTAL | teslimatlar ONAYLANDI, avans payları geri | MUHASEBE/YONETICI |

**Neden GONDERILDI'den iptal yok?** Para bankaya çıkmıştır; sonucu beklenmeden iptal edilirse aynı teslimat yeniden ödenip **çift ödeme** doğabilir (KURAL-P5). Önce sonuç girilir; başarısızsa iptal edilir.

## 3. Avans (türetilmiş durum)

Avansın ayrı bir durum alanı yoktur; durumu `kalan` tutarından türetilir:

| Durum | Koşul | Geçiş |
|---|---|---|
| AÇIK | kalan = tutar | ödeme hazırlanınca pay ayrılır → KISMEN / KAPANDI |
| KISMEN MAHSUP | 0 < kalan < tutar | |
| KAPANDI | kalan = 0 | ödeme iptal edilirse pay geri döner → KISMEN / AÇIK |

Değişmez: `0 ≤ kalan ≤ tutar`; her an `Σ tutar − Σ kalan = Σ (IPTAL olmayan — etkin ya da TAMAMLANDI — ödemelerin mahsupları)`. *Etkin ödeme* bu belgede her yerde HAZIRLANDI/ONAYLANDI/GONDERILDI/BASARISIZ demektir.

## 4. Mermaid kaynakları

```mermaid
stateDiagram-v2
  [*] --> ACIK
  ACIK --> BRUT_TARTILDI: brüt tartım
  BRUT_TARTILDI --> TARTILDI: dara tartım
  TARTILDI --> REDDEDILDI: kalite [red]
  TARTILDI --> FIYAT_BEKLIYOR: kalite [fiyat yok]
  TARTILDI --> FIYATLANDI: kalite [fiyat var]
  FIYAT_BEKLIYOR --> FIYATLANDI: fiyat girildi / kalite yeniden [fiyat var]
  FIYAT_BEKLIYOR --> FIYAT_BEKLIYOR: kalite yeniden [fiyat yok]
  FIYAT_BEKLIYOR --> REDDEDILDI: kalite yeniden [red]
  FIYATLANDI --> FIYATLANDI: kalite yeniden [fiyat var]
  FIYATLANDI --> FIYAT_BEKLIYOR: kalite yeniden [yeni sınıfın fiyatı yok]
  FIYATLANDI --> REDDEDILDI: kalite yeniden [red]
  FIYATLANDI --> ONAYLANDI: onay [dört göz, kapasite]
  ONAYLANDI --> ODEMEDE: ödeme hazırlandı
  ODEMEDE --> ONAYLANDI: ödeme iptal
  ODEMEDE --> ODENDI: ödeme tamamlandı
  ACIK --> IPTAL
  BRUT_TARTILDI --> IPTAL
  TARTILDI --> IPTAL
  FIYAT_BEKLIYOR --> IPTAL
  FIYATLANDI --> IPTAL
  ONAYLANDI --> IPTAL: [YONETICI, stok yeterli]
  REDDEDILDI --> [*]
  ODENDI --> [*]
  IPTAL --> [*]
```

```mermaid
stateDiagram-v2
  [*] --> HAZIRLANDI
  HAZIRLANDI --> ONAYLANDI: onay [hazırlayan ≠ onaylayan]
  ONAYLANDI --> GONDERILDI: gönder
  BASARISIZ --> GONDERILDI: yeniden gönder
  GONDERILDI --> TAMAMLANDI: sonuç başarılı
  GONDERILDI --> BASARISIZ: sonuç başarısız
  HAZIRLANDI --> IPTAL
  ONAYLANDI --> IPTAL
  BASARISIZ --> IPTAL
  TAMAMLANDI --> [*]
  IPTAL --> [*]
```
