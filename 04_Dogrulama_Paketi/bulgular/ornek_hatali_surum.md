# Hatalı sürüm bulgu raporu — `ornek_hatali_surum`

Tarih: 2026-12-22 01:34 · Sınanan: referans uygulamanın M13 + M22 + M42 mutantları uygulanmış kopyası (`--uygulama`) — **araç gösterimi**; gerçek hatalı sürümler Hafta 13'te gelecek · Süre: 66 sn

**161 test durumundan 3 başarısız, 0 atlandı → 3 kabul kriteri çiğneniyor.**

Güven sütunu: kuralı paydaşça kesinleşmiş (KARAR) ya da değişmez olan bulgular *yüksek güven*dir. Yalnızca grubun ÖNERİ'sine dayanan bulgularda sürüm, müşterinin bizden farklı verdiği bir kararı uyguluyor olabilir: rapora yazmadan önce müşteri saati kayıtlarını kontrol edin (Hafta 4).

## Özet

| # | Kabul kriteri | Kural(lar) | Belirsizlik | Güven | Başarısız test | İlk hata satırı |
|---|---|---|---|---|---|---|
| 1 | KK-42b Yetki matrisi: her korumalı işlem × her rol | KURAL-G5 (ÖNERİ) | B-24 | HATA ya da yorum farkı | `test_01_uretici_ve_yetki.py::test_KK42b_yetki_matrisi[KANTAR-teslimat_onay]` | `AssertionError: <Yanit 200 {'id': 1, 'fis_no': 'T-2026-000001', 'uretici_id': 1, 'plaka': '56 AB 123', 'durum': 'ONAYLANDI', 'acilis_z...naylayan': 'kantar.ali', 'onay_zamani': '2026-12-22T01:33:25.340571+03:00', 'odeme_` |
| 2 | KK-19 Geçerlilik anı tartım anına eşitse yeni fiyat | KURAL-F2 (ÖNERİ) | B-04 | HATA ya da yorum farkı | `test_03_fiyat_onay_stok.py::test_KK19_gecerlilik_ani_tartim_anina_esitse_yeni_fiyat` | `AssertionError: assert Decimal('450.00') == Decimal('455.00')` |
| 3 | KK-32 Nakit ödeme üst sınırı | KURAL-P2 (ÖNERİ) | B-22 | HATA ya da yorum farkı | `test_04_avans_odeme.py::test_KK32_nakit_odeme_ust_siniri[1000.00-201]` | `AssertionError: <Yanit 409 {'hata_kodu': 'NAKIT_LIMIT_ASILDI', 'mesaj': 'Nakit ödeme üst sınırı 7000.00 TL'}>` |

## Ayrıntı (kabul kriteri ve gözlenen)

### KK-42b — Yetki matrisi: her korumalı işlem × her rol

- Başarısız testler: `test_01_uretici_ve_yetki.py::test_KK42b_yetki_matrisi[KANTAR-teslimat_onay]`
- Kurallar: KURAL-G5 · Belirsizlik: B-24

Beklenen (kabul kriteri):

```gherkin
Senaryo taslağı: Yetki matrisi (05_Is_Kurallari.md §10)
    Eğer ki <rol> rolü "<islem>" işlemini denerse
    O zaman yetkiliyse 200/201, değilse 403 "YETKISIZ" döner
    Örnekler:
      | islem              | yetkili  |
      | teslimat_onay      | YONETICI |
      | fiyat_gir          | YONETICI |
      | parametre_degistir | YONETICI |
      | avans_ver          | MUHASEBE |
      | odeme_hazirla      | MUHASEBE |
      | stok_cikis         | DEPO     |
      | kalite_gir         | KALITE   |
      | brut_tartim        | KANTAR   |
    # 8 işlem × 5 rol = 40 durum. Mutasyon testi (M22) sonrası eklendi.
```

Gözlenen (ilk başarısız testin çıktısı):

```
AssertionError: <Yanit 200 {'id': 1, 'fis_no': 'T-2026-000001', 'uretici_id': 1, 'plaka': '56 AB 123', 'durum': 'ONAYLANDI', 'acilis_z...naylayan': 'kantar.ali', 'onay_zamani': '2026-12-22T01:33:25.340571+03:00', 'odeme_id': None, 'iptal_gerekcesi': None}>
assert (200 == 403)
[+1 more line; full report in element text]
```

Tahmini hata: `____________` (ör. sınırda `>` yerine `>=`) · Tekrar üretme: `python -m pytest -k test_KK42b`

### KK-19 — Geçerlilik anı tartım anına eşitse yeni fiyat

- Başarısız testler: `test_03_fiyat_onay_stok.py::test_KK19_gecerlilik_ani_tartim_anina_esitse_yeni_fiyat`
- Kurallar: KURAL-F2 · Belirsizlik: B-04

Beklenen (kabul kriteri):

```gherkin
Senaryo: Sınırda fiyat
    Diyelim ki fiyat 08:00'den itibaren 450,00 TL, 09:00:00'dan itibaren 455,00 TL
    Eğer ki brüt tartım tam 09:00:00'da yapılırsa
    O zaman birim fiyat 455,00 TL olur
```

Gözlenen (ilk başarısız testin çıktısı):

```
AssertionError: assert Decimal('450.00') == Decimal('455.00')
 +  where Decimal('450.00') = D('450.00')
 +  and   Decimal('455.00') = D('455.00')
```

Tahmini hata: `____________` (ör. sınırda `>` yerine `>=`) · Tekrar üretme: `python -m pytest -k test_KK19`

### KK-32 — Nakit ödeme üst sınırı

- Başarısız testler: `test_04_avans_odeme.py::test_KK32_nakit_odeme_ust_siniri[1000.00-201]`
- Kurallar: KURAL-P2 · Belirsizlik: B-22

Beklenen (kabul kriteri):

```gherkin
Senaryo taslağı: Nakit sınırı (7 000,00 TL; kesinti oranları 0)
    Diyelim ki 8 000,00 TL'lik teslimat ve <avans> TL avans var
    Eğer ki NAKIT ödeme hazırlanırsa
    O zaman yanıt kodu <kod> olur
    Örnekler:
      | avans   | odenecek | kod                        |
      | 1000.00 | 7000.00  | 201                        |
      | 999.99  | 7000.01  | 409 NAKIT_LIMIT_ASILDI     |
```

Gözlenen (ilk başarısız testin çıktısı):

```
AssertionError: <Yanit 409 {'hata_kodu': 'NAKIT_LIMIT_ASILDI', 'mesaj': 'Nakit ödeme üst sınırı 7000.00 TL'}>
assert 409 == 201
 +  where 409 = <Yanit 409 {'hata_kodu': 'NAKIT_LIMIT_ASILDI', 'mesaj': 'Nakit ödeme üst sınırı 7000.00 TL'}>.kod
```

Tahmini hata: `____________` (ör. sınırda `>` yerine `>=`) · Tekrar üretme: `python -m pytest -k test_KK32`

---
Bu rapor `araclar/hatali_surum_raporu.py` ile üretildi. Notlandırmaya giden bulgu tablosu `04_Dogrulama_Paketi/README.md` içindeki şablona aktarılır.
