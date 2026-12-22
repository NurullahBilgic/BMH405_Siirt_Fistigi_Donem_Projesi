# Referans Uygulama

> Hafta 3: *"Ara teslimde kod yazmak gerekmiyor."* Bu uygulama yine de yazıldı, çünkü (1) doğrulama paketinin gerçekten çalıştığını ve hata yakaladığını (mutasyon testi) kanıtlamanın tek yolu buydu, (2) Hafta 10'dan sonraki geliştirme aşaması için hazır bir temel, (3) sözlü savunmada canlı değişiklik provası için gerekli.

## Çalıştırma

```powershell
pip install -r ..\requirements.txt
python ..\araclar\hesap_yonet.py ornek  # örnek hesaplar (parolalar: ornek_hesaplar.json)
python calistir.py                 # http://127.0.0.1:5000 — giriş zorunlu, veriler veri.json'da kalıcı
python ..\araclar\ornek_veri_yukle.py   # (ayrı pencerede) demo verisi yükler
python calistir.py --test          # yalnızca otomatik testler: bellek içi, /_test/sifirla açık
```

Tarayıcıda **http://127.0.0.1:5000** → giriş ekranı. Kullanıcı adı ve şifreyle girilir; **rol hesaptan gelir**, seçilmez (ADR-016). Sekmeler: Üreticiler, Fiyatlar, Kantar, Kalite & Onay, Avans & Ödeme, Depo, Raporlar, Parametreler. Sağ üstte oturumdaki kullanıcı ve rol ile Çıkış düğmesi durur.

### Hesaplar

| Kullanıcı | Rol |
|---|---|
| mudur.hasan, mudur.yardimcisi.elif | YONETICI |
| kantar.ali | KANTAR |
| kalite.ayse | KALITE |
| muhasebe.zeynep | MUHASEBE |
| depo.mehmet | DEPO |

Parolalar `kullanicilar.json` dosyasında yalnızca tuzlu özet (PBKDF2) olarak durur. Örnek parolalar `ornek_hesaplar.json` dosyasında ve kök klasördeki `GIRIS_BILGILERI.md` belgesindedir. Parola değiştirmek: `python ..\araclar\hesap_yonet.py sifre <kullanici> <yeni_sifre>`, ardından sunucuyu yeniden başlatın.

## Mimari (ADR-002)

![Katmanlar](../02_Spesifikasyon/diyagramlar/mimari_katmanlar.png)

| Dosya | Sorumluluk | Neden ayrı? |
|---|---|---|
| `fistik/api.py` | HTTP ↔ sözlük çevirisi, kimlik (oturum anahtarı), hata → HTTP kodu | Arayüz sözleşmesi değişirse yalnızca burası değişir |
| `fistik/servis.py` | Durum makineleri, yetki, dört göz, kilit, kalıcılık, denetim izi | İş akışı tek yerde |
| `fistik/alan.py` | Saf hesaplar: net, sınıf, fire, fiyat seçimi, kesinti, FIFO | Yan etkisiz → özellik tabanlı test |
| `fistik/durumlar.py` | Geçiş tabloları | Diyagramlar buradan çizilir |
| `fistik/parametreler.py` | Varsayılan iş sabitleri | ADR-004 |
| `fistik/dogrulama.py` | TCKN, IBAN, sayı çözümleme | |
| `fistik/oturum.py` | Hesaplar, parola özeti, oturum anahtarı, hatalı giriş kilidi | ADR-016 |
| `fistik/hatalar.py` | Hata kodu → HTTP durum kodu | Arayüz sözleşmesi §3 |
| `fistik/web/index.html` | Tek sayfalık arayüz (bağımlılıksız JS) | |

İş kuralı uygulayan bölümlerde ilgili `KURAL-xx` etiketi yorum olarak durur: koddan spesifikasyona, oradan teste geri gidilebilir.
