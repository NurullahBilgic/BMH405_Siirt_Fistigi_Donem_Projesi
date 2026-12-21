# Kara Kutu Doğrulama Paketi

> Ara teslimin (Hafta 9) son parçası. Doğrulayıcı rolünün sahibi olduğu varlık. Notun **%20**'si hocanın hatalı sürümlerini yakalamaya, **%30**'u gizli kabul testlerine dayanır — bu paket ikisine de hazırlıktır.

## İlkeler

1. **Kara kutu:** Testler uygulamanın hiçbir modülünü içe aktarmaz; yalnızca HTTP arayüzü üzerinden konuşur (`yardimci.py`). TCKN/IBAN üreticileri bile uygulamadan bağımsız yeniden yazıldı. Böylece paket **başka bir uygulamaya** (hocanın hatalı sürümlerine) karşı aynen çalışır.
2. **Her test bir kabul kriterine bağlıdır:** test adı `test_KKnn_…` biçimindedir; `araclar/belge_uret.py` her KK'nın testi olduğunu ve her testin bir KK'ya bağlı olduğunu denetler.
3. **Belirlenimci:** Her testten önce `/_test/sifirla` çağrılır; zamanlar istekte `zaman` alanıyla verilir (saat dilimi dahil).
4. **Sınır değerler** (Hafta 10): eşiğin kendisi, hemen altı, hemen üstü — bkz. `02_Spesifikasyon/07_Sinirdaki_Ornekler.md`.
5. **Özellik tabanlı testler** (Hafta 11, hypothesis): para korunumu, ağırlık korunumu, stok ≥ 0, kalite monotonluğu rastgele girdilerle (KK-51a–d).
6. **Mutasyon testiyle ölçülmüş güç:** mutasyon testi 57/57 — 50 bilinçli hatanın hepsi yakalanıyor (`mutasyon/MUTASYON_RAPORU.md`).
7. **Kod kapsamıyla bulunan boşluklar:** `araclar/kapsam_olc.py` paketi coverage altında çalışan sunucuya yöneltir ve hiç çalışmayan satırları listeler (`KAPSAM_RAPORU.md`). Bu ölçüm IBAN güncellemesi, sorgu süzgeçleri ve TCKN 10. hane sağlamasının hiç denenmediğini gösterdi → `test_08` yazıldı. Kapsam bir hedef değil, bir **el feneri**dir: yakalama gücünü mutasyon testi ölçer.
8. **Sözleşme testi:** `araclar/openapi_uret.py` uçtan uca bir akışın her yanıtını `openapi.yaml`'daki *kesin* (fazla alana izin vermeyen) şemayla doğrular; kod ile sözleşme ayrışırsa üretim hattı durur.

## Dosyalar

| Dosya | Kapsam | Kabul kriterleri |
|---|---|---|
| `test_01_uretici_ve_yetki.py` | Üretici kaydı, TCKN/IBAN, yetki matrisi (8 işlem × 5 rol), eksik alan | KK-01..05, 42, 42b, 53 |
| `test_02_kantar_ve_kalite.py` | Tartım sınırları, aynı gün iki teslimat, sınıf ve red eşikleri, fire | KK-06..17, 08b |
| `test_03_fiyat_onay_stok.py` | Tartım anı fiyatı, FIYAT_BEKLIYOR, gün sınırı, dört göz, kapasite, stok, iptal | KK-18..27, 22b, 22c, 39..41, 40b |
| `test_04_avans_odeme.py` | Kesintiler, kuruş yuvarlama, FIFO avans, nakit sınırı, ödeme yaşam döngüsü, mükerrer ödeme, makbuz | KK-28..38, 28b, 45 |
| `test_05_rapor_denetim_parametre.py` | Uçtan uca günlük rapor, ekstre, denetim izi, parametre değişikliği | KK-43, 44, 46, 47, 48 |
| `test_06_durum_ozellik_performans.py` | Geçersiz durum geçişleri, özellik tabanlı testler, KS-01 performans, KS-10 eşzamanlılık | KK-49..52, 55 |
| `test_07_kalicilik.py` | KS-05: sunucuyu kapatıp açınca veri korunur | KK-54 |
| `test_08_girdi_ve_sorgu.py` | Kapsam ölçümünden doğan testler: IBAN/kooperatif güncellemesi ve izi, sorgu süzgeçleri, 21 hatalı girdi durumu (hiçbir şey değişmez), 404/405/bozuk gövde, ekstre avans bakiyeleri | KK-57..61 |
| `yardimci.py` | HTTP istemcisi, roller, TCKN/IBAN üretici, kısa yollar (`onayli_teslimat` vb.) | — |
| `conftest.py` | Sunucuyu ayrı süreçte başlatır ya da `FISTIK_URL`'deki sisteme bağlanır | — |
| `mutasyon/` | Mutasyon testi betiği ve raporu | — |
| `KAPSAM_RAPORU.md` | Kod kapsamı ölçümü ve çalışmayan satırların yorumu | — |

## Çalıştırma

```powershell
pip install -r ..\requirements.txt
cd 04_Dogrulama_Paketi
python -m pytest                       # tümü (~1 dk)
python -m pytest -m "not performans"   # performans testi hariç
python -m pytest -k KK18               # tek kabul kriteri
```

**Hocanın hatalı sürümüne karşı — bulgu raporu tek komutla** (proje kökünden):

```powershell
# sürüm zaten çalışıyor ve /_test/sifirla sunuyorsa:
python araclar\hatali_surum_raporu.py --ad surum3 --url http://127.0.0.1:5050
# sıfırlama uç noktası yoksa: paket sürümü kendisi başlatır ve her testten önce yeniden başlatır
python araclar\hatali_surum_raporu.py --ad surum3 --komut "python C:\hoca\surum3\app.py --port {port}"
```

Çıktı `bulgular/<ad>.md`: her başarısız test → kabul kriteri → kural (durumuyla) → belirsizlik, beklenen Gherkin ve gözlenen çıktı. Kuralı yalnızca grubun ÖNERİ'si olan bulgular "hata ya da yorum farkı" diye işaretlenir; sürüm müşterinin farklı verdiği bir kararı uyguluyor olabilir. Örnek: [`bulgular/ornek_hatali_surum.md`](bulgular/ornek_hatali_surum.md) (3 bilinçli hatanın 3'ü yakalandı).

Elle çalıştırmak için `FISTIK_URL` / `FISTIK_KOMUT` ortam değişkenleri (bkz. `conftest.py`):

```powershell
$env:FISTIK_URL = "http://127.0.0.1:5050"; python -m pytest -m "not performans" -q
```

> **Paketin bu sürümlerden beklediği iki şey:** (1) temiz başlangıç — `/_test/sifirla` ya da paketin sistemi yeniden başlatabilmesi (`FISTIK_KOMUT`, sıfırlamasız kip `calistir.py --bellek` ile denendi: 71/71); (2) belirlenimci zaman — isteklerdeki `zaman` alanı. Hocanın arayüz sözleşmesi zamanı başka yolla veriyorsa (ya da hiç vermiyorsa) yalnızca `yardimci.py` uyarlanır; zaman alanı yok sayılırsa fiyat/gün testleri yanlış alarm verir — bu bir **arayüz varsayımıdır**, bulgu sayılmadan önce kontrol edilmelidir.

Başarısız olan her test bir bulgudur: test adı hangi kabul kriterinin, KK de hangi iş kuralının ve belirsizlik kaydının çiğnendiğini söyler (`08_Rapor_ve_Tablolar/Izlenebilirlik_Matrisi.xlsx`). Bulgu raporu için şablon aşağıdadır.

> Hocanın sürümü farklı bir arayüz sözleşmesiyle gelirse yalnızca `yardimci.py` uyarlanır; test mantığı değişmez (ADR-001).

**Mutasyon testi:**

```powershell
python mutasyon\mutasyon_testi.py        # ~5-6 dk, 4 paralel; tek mutant: python mutasyon\mutasyon_testi.py M26
```

## Hatalı sürüm bulgu raporu şablonu

| Sürüm | Başarısız test | KK | Kural | Beklenen | Gözlenen | Tahmini hata |
|---|---|---|---|---|---|---|
| hatali_v1 | `test_KK13_red_esikleri[12.0-0-False-False]` | KK-13 | KURAL-Q2 | nem %12,0 kabul | REDDEDILDI | sınırda `>` yerine `>=` |
