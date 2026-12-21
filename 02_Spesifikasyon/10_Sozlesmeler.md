# Sözleşmeler: Ön Koşul, Son Koşul, Değişmez (Sözleşmeyle Tasarım)

> Hafta 6 konusu (Meyer, *Design by Contract*): Her işlem, çağıranın sağlaması gerekeni (**ön koşul**), işlemin garanti ettiğini (**son koşul**) ve hiçbir işlemin bozamayacağı **değişmezleri** açıkça yazar. Ön koşulu ihlal eden çağrı reddedilir ve **hiçbir şey değişmez** (atomiklik). Değişmezler kara kutudan özellik tabanlı testlerle (KK-51, hypothesis) rastgele girdilerle sınanır.

## 1. Sistem değişmezleri (her işlemden sonra doğru olmalı)

| No | Değişmez | Neden önemli | Nasıl sınanıyor |
|---|---|---|---|
| D-1 | Her sınıfın stoku ≥ 0 | Kayıtta olmayan ürün satılamaz | KK-27, KK-40b, KK-51c, KK-55 |
| D-2 | Toplam stok ≤ `DEPO_KAPASITE_KG` (onay anında) | Fiziksel sınır | KK-26 |
| D-3 | Her ödemede: brüt = stopaj + borsa + SGK + avans mahsubu + ödenecek | Para korunumu (kuruş kaybolmaz) | KK-28, KK-28b, KK-51b |
| D-4 | Ödenecek tutar ≥ 0 | Üreticiden para istenmez | KK-30, KK-51b |
| D-5 | Her avans için 0 ≤ kalan ≤ tutar | Fazla/eksi mahsup yok | KK-29, KK-35 |
| D-6 | Bir teslimat en çok bir etkin ödemededir; ODENDI teslimat yeniden ödenmez | Çift ödeme yok | KK-34, KK-41 |
| D-7 | Kabul edilen teslimatta: 0 ≤ fire ≤ net ve fire + esas = net | Ağırlık korunumu | KK-14, KK-51a |
| D-8 | Kalite kötüleşince (diğerleri sabit) ödemeye esas ağırlık artmaz | Monotonluk / adalet | KK-51d |
| D-9 | Denetim izi yalnızca büyür; kayıt silinmez/değişmez | Denetlenebilirlik | KK-46 |
| D-10 | TCKN tekildir | Mükerrer üretici yok | KK-03 |
| D-11 | Para Decimal'dir, 2 ondalık; ağırlık 1 ondalık | Kayan nokta hatası yok | KK-28b, KK-54 |

## 2. İşlem sözleşmeleri

### `net_agirlik(brüt, dara, çuval)` — `alan.py`
- **Ön:** `0 < dara < brüt ≤ KANTAR_AZAMI_KG`, `çuval ≥ 0`
- **Son:** `net = yuvarla₀,₁(brüt − dara − çuval × CUVAL_DARA_KG)` ve `net ≥ ASGARI_NET_KG`; aksi hâlde `GECERSIZ_TARTIM`.

### `siniflandir(net, nem, ym, kapalı, aflatoksin)` — `alan.py`
- **Ön:** her oran ∈ [0, 100] (aksi `GECERSIZ_KALITE`); `net > 0`
- **Son (red):** `sınıf = RED ⇔ nem > NEM_RED ∨ ym > YM_RED ∨ kapalı > SINIF3_UST ∨ aflatoksin`; fire = esas = 0.
- **Son (kabul):** sınıf kapalı orana göre 1/2/3; `oran = ym + max(0, nem − NEM_TOLERANS)`; `fire = yuvarla₀,₁(net × oran / 100)`; `esas = net − fire`.

### `uygulanacak_fiyat(fiyatlar, t, sınıf)` — `alan.py`
- **Ön:** `t` İstanbul saatinde.
- **Son:** `gün(t)` ve `sınıf` için fiyat yoksa `None`; varsa `geçerlilik ≤ t` olan en son sürüm; o da yoksa günün ilk sürümü. Fonksiyon saftır (aynı girdi → aynı sonuç).

### `fiyat_gir(tarih, sınıf, fiyat, geçerlilik?)` — `servis.py`
- **Ön:** rol YONETICI; sınıf ∈ {1,2,3}; fiyat > 0; geçerlilik aynı takvim gününde; geçerlilik **>** o gün/sınıfın en son sürümü ve (giriş o gündeyse) geçerlilik ≥ giriş anı (aksi `FIYAT_SIRASI_GECERSIZ`); başlangıç verilmezse ilk sürüm 00:00, sonrakiler giriş anı.
- **Son:** yeni sürüm eklenir (eskiler silinmez); o gün/sınıfta FIYAT_BEKLIYOR olan teslimatlar FIYATLANDI olur; **daha önce fiyatlanmış hiçbir teslimatın fiyatı değişmez.**

### `teslimat_onayla(id)` — `servis.py`
- **Ön:** rol YONETICI; durum FIYATLANDI; `kullanıcı ≠ kalite_giren`; `stok_toplam + esas ≤ kapasite`.
- **Son:** durum ONAYLANDI; `stok[sınıf]′ = stok[sınıf] + esas`; izde `onay` olayı. Ön koşul bozuksa hiçbir şey değişmez (KK-26 bunu doğrular).

### `odeme_hazirla(üretici, yöntem, teslimatlar?)` — `servis.py`
- **Ön:** rol MUHASEBE; teslimatlar aynı üreticinin, ONAYLANDI ve etkin ödemede değil; ≥ 1 teslimat; HAVALE ⇒ IBAN var; NAKIT ⇒ ödenecek ≤ limit.
- **Son:** D-3 ve D-4 sağlanır; mahsuplar açık avanslara **en eskiden** dağıtılır ve her avansın `kalan`ı o kadar azalır; teslimatlar ODEMEDE; ödenecek = 0 ise yöntem MAHSUP; ödeme o anki oranlarla **dondurulur** (sonra oran değişse de değişmez, B-34).

### `odeme_islem(id, olay)` — `servis.py`
- **Ön:** geçiş ödeme tablosunda var; `onay` için kullanıcı ≠ hazırlayan.
- **Son:** `basarili` ⇒ teslimatlar ODENDI; `iptal` ⇒ teslimatlar ONAYLANDI ve `kalan′ = kalan + mahsup` (D-5 korunur).

### `stok_cikis(sınıf, kg, gerekçe)` — `servis.py`
- **Ön:** rol DEPO; gerekçe ∈ {SATIS, SEVK, FIRE}; `kg > 0`; `kg ≤ stok[sınıf]`.
- **Son:** `stok[sınıf]′ = stok[sınıf] − kg ≥ 0`; hareket kaydı. Eşzamanlı isteklerde de D-1 korunur (kilit; KK-55).

## 3. Sözleşme ihlali nasıl görünür? (arayüzde)

Ön koşul ihlali → 4xx + makine okunur `hata_kodu` (bkz. `11_Arayuz_Sozlesmesi.md §3`). Son koşul/değişmez ihlali bir **yazılım hatasıdır**: kodda `assert` ile korunur (ör. `odeme_hesapla` içinde para korunumu) ve 500 döner; doğrulama paketi bunun hiç olmadığını rastgele girdilerle sınar.
