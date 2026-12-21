"""Kabul kriterlerinin TEK kaynağı (Hafta 5: Given-When-Then, somut değerler, sınır değerleri).

Her kriter: kimlik, özellik dosyası, başlık, MoSCoW önceliği, iş kuralları, belirsizlikler,
onu doğrulayan kara kutu testi (04_Dogrulama_Paketi içindeki fonksiyon adının parçası) ve
Türkçe Gherkin metni. belge_uret.py bu listeden .feature dosyalarını, 06_Kabul_Kriterleri.md'yi
ve izlenebilirlik matrisini üretir; ayrıca her kriterin gerçekten bir testi olduğunu denetler.

Ortak "Geçmiş" (Background): Parametreler 05_Is_Kurallari.md §1'deki varsayılan değerlerdedir;
tüm zamanlar Europe/Istanbul (+03:00); kullanıcılar: kantar.ali (KANTAR), kalite.ayse (KALITE),
mudur.hasan (YONETICI), muhasebe.zeynep (MUHASEBE), depo.mehmet (DEPO).
"""

OZELLIKLER = {
    "01_uretici_kaydi": "Üretici kaydı",
    "02_kantar_tartimi": "Kantar tartımı",
    "03_kalite_siniflandirmasi": "Kalite sınıflandırması",
    "04_gunluk_fiyat": "Günlük fiyat",
    "05_onay_stok_iptal": "Onay, depo stoku ve iptal",
    "06_avans_kesinti_odeme": "Avans, kesintiler ve ödeme",
    "07_rapor_denetim_yetki": "Raporlama, denetim izi, yetki ve parametreler",
    "08_durum_degismez_kalite": "Durum makineleri, değişmezler ve kalite senaryosu",
}

KK = [
    # ------------------------------------------------------------------ üretici
    dict(id="KK-01", oz="01_uretici_kaydi", baslik="Geçerli TCKN ile üretici kaydı", moscow="Must",
         kurallar=["KURAL-U1", "KURAL-U2"], b=["B-01", "B-31"], test="test_KK01_",
         g="""Senaryo: Geçerli TCKN ile kayıt
    Diyelim ki "10000000146" TCKN'li kayıtlı bir üretici yok
    Eğer ki kantar görevlisi TCKN "10000000146", ad "Ali", soyad "Demir" ile üretici kaydederse
    O zaman yanıt kodu 201 olur
    Ve üreticinin durumu "AKTIF" olur
    Ve üretici sorgulandığında TCKN "10000000146" görünür"""),
    dict(id="KK-02", oz="01_uretici_kaydi", baslik="Geçersiz TCKN reddedilir", moscow="Must",
         kurallar=["KURAL-U2"], b=["B-01"], test="test_KK02_",
         g="""Senaryo taslağı: Geçersiz TCKN
    Eğer ki kantar görevlisi TCKN "<tckn>" ile üretici kaydetmek isterse
    O zaman yanıt kodu 400 ve hata kodu "GECERSIZ_TCKN" olur
    Ve üretici listesi boş kalır
    Örnekler:
      | tckn        | neden                     |
      | 10000000147 | 11. hane sağlaması bozuk  |
      | 01234567890 | ilk hane 0                |
      | 1234567890  | 10 hane                   |
      | 1234567890a | rakam olmayan karakter    |"""),
    dict(id="KK-03", oz="01_uretici_kaydi", baslik="Aynı TCKN ile ikinci kayıt yapılamaz", moscow="Must",
         kurallar=["KURAL-U3"], b=["B-01"], test="test_KK03_",
         g="""Senaryo: Mükerrer üretici
    Diyelim ki "10000000146" TCKN'li üretici kayıtlı
    Eğer ki muhasebe aynı TCKN ile farklı ad-soyadla kayıt yapmak isterse
    O zaman yanıt kodu 409 ve hata kodu "MUKERRER_URETICI" olur
    Ve kayıtlı üretici sayısı 1 kalır"""),
    dict(id="KK-04", oz="01_uretici_kaydi", baslik="IBAN doğrulaması (TR, 26 karakter, mod-97)", moscow="Must",
         kurallar=["KURAL-U4"], b=["B-22"], test="test_KK04_",
         g="""Senaryo taslağı: IBAN doğrulaması
    Eğer ki üretici IBAN "<iban>" ile kaydedilirse
    O zaman yanıt kodu <kod> olur
    Örnekler:
      | iban                       | kod | açıklama                  |
      | (mod-97 sağlaması doğru)   | 201 | geçerli TR IBAN           |
      | (son hanesi değiştirilmiş) | 400 | GECERSIZ_IBAN             |
      | DE89370400440532013000     | 400 | yabancı IBAN              |
      | TR12                       | 400 | eksik uzunluk             |"""),
    dict(id="KK-04b", oz="01_uretici_kaydi", baslik="Geçersiz güncelleme hiçbir alanı değiştirmez (atomiklik)", moscow="Must",
         kurallar=["KURAL-U4", "KURAL-U5", "KURAL-G5"], b=["B-01"], test="test_KK04b_",
         g="""Senaryo: Geçerli durum ile geçersiz IBAN aynı istekte
    Diyelim ki AKTIF bir üretici var
    Eğer ki yönetici aynı istekte durumu "PASIF", IBAN'ı "TR00" yapmaya çalışırsa
    O zaman istek "GECERSIZ_IBAN" ile reddedilir
    Ve üretici hâlâ "AKTIF" ve IBAN'ı değişmemiştir
    Ve üretici için yeni teslimat açılabilir"""),
    dict(id="KK-05", oz="01_uretici_kaydi", baslik="PASİF üretici için teslimat açılamaz", moscow="Should",
         kurallar=["KURAL-U5"], b=["B-01"], test="test_KK05_",
         g="""Senaryo: Pasif üretici
    Diyelim ki üretici yönetici tarafından "PASIF" yapılmış
    Eğer ki kantar görevlisi bu üretici için teslimat açmak isterse
    O zaman yanıt kodu 409 ve hata kodu "URETICI_PASIF" olur
    Ve üretici yeniden "AKTIF" yapılınca teslimat açılabilir"""),
    # ------------------------------------------------------------------ kantar
    dict(id="KK-06", oz="02_kantar_tartimi", baslik="Net ağırlık çuval darası düşülerek hesaplanır", moscow="Must",
         kurallar=["KURAL-K3"], b=["B-07"], test="test_KK06_",
         g="""Senaryo: Çuvallı teslimat
    Diyelim ki brüt tartım 12 500 kg
    Eğer ki dara 8 000 kg ve çuval adedi 60 olarak girilirse
    O zaman net ağırlık 4 470,0 kg olur        # 12 500 − 8 000 − 60 × 0,5
    Ve teslimat durumu "TARTILDI" olur"""),
    dict(id="KK-07", oz="02_kantar_tartimi", baslik="Tartım sınır değerleri", moscow="Must",
         kurallar=["KURAL-K2", "KURAL-K3"], b=["B-06"], test="test_KK07_",
         g="""Senaryo taslağı: Dara tartımı sınırları (brüt 10 000 kg)
    Eğer ki dara <dara> kg ve çuval adedi <cuval> girilirse
    O zaman sonuç <sonuc> olur
    Ve reddedilirse hata kodu "GECERSIZ_TARTIM" olur ve teslimat "BRUT_TARTILDI" durumunda kalır
    Örnekler:
      | dara   | cuval | sonuc  | açıklama                  |
      | 9999   | 0     | kabul  | net 1,0 kg = asgari       |
      | 9999.1 | 0     | red    | net 0,9 kg                |
      | 10000  | 0     | red    | dara = brüt               |
      | 10001  | 0     | red    | dara > brüt               |
      | 0      | 0     | red    | dara 0                    |
      | 9000   | 2000  | red    | çuval darası neti eksiltir|
      | 9000   | -1    | red    | negatif çuval             |"""),
    dict(id="KK-08", oz="02_kantar_tartimi", baslik="Kantar kapasitesi (brüt)", moscow="Must",
         kurallar=["KURAL-K2"], b=["B-06"], test="test_KK08_",
         g="""Senaryo taslağı: Brüt tartım sınırı
    Eğer ki brüt <brut> kg girilirse
    O zaman yanıt kodu <kod> olur
    Örnekler:
      | brut    | kod |
      | 60000   | 200 |
      | 60000.1 | 400 |
      | 0       | 400 |
      | -5      | 400 |"""),
    dict(id="KK-08b", oz="02_kantar_tartimi", baslik="Tam kapasitedeki tartımın neti hesaplanır", moscow="Must",
         kurallar=["KURAL-K2"], b=["B-06"], test="test_KK08b_",
         g="""Senaryo: Azami brütle dara tartımı
    Diyelim ki brüt tartım 60 000 kg
    Eğer ki dara 20 000 kg girilirse
    O zaman teslimat "TARTILDI" olur ve net 40 000,0 kg hesaplanır
    # Mutasyon testi (M07) bu kriterin eksikliğini ortaya çıkardı; sonradan eklendi."""),
    dict(id="KK-09", oz="02_kantar_tartimi", baslik="Aynı gün iki teslimat: ayrı fiş, ayrı fiyat", moscow="Must",
         kurallar=["KURAL-K1", "KURAL-F2"], b=["B-02", "B-04"], test="test_KK09_",
         g="""Senaryo: Aynı üretici aynı gün iki kez gelir (slayt 24 örneği)
    Diyelim ki 15.09.2026 için sınıf 1 fiyatı 08:00'den itibaren 450,00 TL, 13:00'ten itibaren 470,00 TL
    Ve üretici 09:00'da ve 14:00'te net 1 000,0 kg'lık iki teslimat yapmış
    Eğer ki her iki teslimata da sınıf 1 kalite sonucu girilirse
    O zaman iki teslimatın fiş numaraları farklıdır
    Ve birinci teslimatın birim fiyatı 450,00 TL, tutarı 450 000,00 TL olur
    Ve ikinci teslimatın birim fiyatı 470,00 TL, tutarı 470 000,00 TL olur"""),
    dict(id="KK-10", oz="02_kantar_tartimi", baslik="Dara zamanı brüt zamanından önce olamaz", moscow="Should",
         kurallar=["KURAL-K4"], b=["B-03"], test="test_KK10_",
         g="""Senaryo: Saat geri gitmiş dara
    Diyelim ki brüt tartım 09:00:00'da yapılmış
    Eğer ki dara tartımı 08:59:59 zamanıyla gönderilirse
    O zaman yanıt kodu 400 ve hata kodu "GECERSIZ_TARTIM" olur"""),
    dict(id="KK-11", oz="02_kantar_tartimi", baslik="Tartım sırası ve tek seferlik brüt", moscow="Must",
         kurallar=["KURAL-K2", "KURAL-K5"], b=["B-08"], test="test_KK11_",
         g="""Senaryo: Sırasız ve tekrar eden tartım
    Diyelim ki açık bir teslimat var
    Eğer ki brütten önce dara tartımı gönderilirse
    O zaman hata kodu "DURUM_GECERSIZ" (409) olur
    Eğer ki brüt 5 000 kg girildikten sonra brüt 6 000 kg yeniden gönderilirse
    O zaman hata kodu "DURUM_GECERSIZ" olur ve brüt 5 000 kg kalır"""),
    # ------------------------------------------------------------------ kalite
    dict(id="KK-12", oz="03_kalite_siniflandirmasi", baslik="Sınıf sınırları (kapalı tane oranı)", moscow="Must",
         kurallar=["KURAL-Q3", "KURAL-Q2"], b=["B-11", "B-12"], test="test_KK12_",
         g="""Senaryo taslağı: Sınıf sınırları
    Diyelim ki net 1 000,0 kg'lık tartılmış bir teslimat var
    Eğer ki kapalı oranı %<kapali> (nem %6, yabancı madde %0) girilirse
    O zaman sınıf "<sinif>" olur
    Örnekler:
      | kapali | sinif |
      | 0      | 1     |
      | 10.0   | 1     |
      | 10.1   | 2     |
      | 25.0   | 2     |
      | 25.1   | 3     |
      | 50.0   | 3     |
      | 50.1   | RED   |"""),
    dict(id="KK-13", oz="03_kalite_siniflandirmasi", baslik="Red eşikleri (eşiğin kendisi kabul)", moscow="Must",
         kurallar=["KURAL-Q2"], b=["B-10"], test="test_KK13_",
         g="""Senaryo taslağı: Red eşikleri
    Eğer ki nem %<nem>, yabancı madde %<ym>, aflatoksin şüphesi <afl> girilirse
    O zaman teslimat <sonuc> olur
    Örnekler:
      | nem  | ym   | afl   | sonuc       |
      | 12.0 | 0    | hayır | kabul       |
      | 12.1 | 0    | hayır | REDDEDILDI  |
      | 6    | 10.0 | hayır | kabul       |
      | 6    | 10.1 | hayır | REDDEDILDI  |
      | 6    | 0    | evet  | REDDEDILDI  |"""),
    dict(id="KK-14", oz="03_kalite_siniflandirmasi", baslik="Fire kesintisi hesabı", moscow="Must",
         kurallar=["KURAL-Q4"], b=["B-09"], test="test_KK14_",
         g="""Senaryo: Nem ve yabancı madde kesintisi
    Diyelim ki net 1 000,0 kg
    Eğer ki nem %8,5, yabancı madde %1,5, kapalı %5 girilirse
    O zaman kesinti oranı %3,0 olur          # 1,5 + (8,5 − 7,0)
    Ve fire 30,0 kg, ödemeye esas ağırlık 970,0 kg olur"""),
    dict(id="KK-15", oz="03_kalite_siniflandirmasi", baslik="Nem toleransı sınırı", moscow="Must",
         kurallar=["KURAL-Q4"], b=["B-09"], test="test_KK15_",
         g="""Senaryo taslağı: Nem toleransı (%7,0)
    Diyelim ki net 1 000,0 kg ve yabancı madde %0
    Eğer ki nem %<nem> girilirse
    O zaman ödemeye esas ağırlık <esas> kg olur
    Örnekler:
      | nem | esas   |
      | 6.9 | 1000.0 |
      | 7.0 | 1000.0 |
      | 7.1 | 999.0  |"""),
    dict(id="KK-16", oz="03_kalite_siniflandirmasi", baslik="Geçersiz kalite değerleri reddedilir", moscow="Must",
         kurallar=["KURAL-Q1"], b=["B-12"], test="test_KK16_",
         g="""Senaryo taslağı: Aralık dışı ölçüm
    Eğer ki <alan> değeri "<deger>" girilirse
    O zaman yanıt kodu 400 ve hata kodu "GECERSIZ_KALITE" olur
    Ve teslimat "TARTILDI" durumunda kalır
    Örnekler:
      | alan          | deger |
      | nem           | 100.1 |
      | yabanci_madde | -1    |
      | kapali_oran   | abc   |"""),
    dict(id="KK-17", oz="03_kalite_siniflandirmasi", baslik="Reddedilen teslimat onaylanamaz, stok/ödeme oluşmaz", moscow="Must",
         kurallar=["KURAL-Q2", "KURAL-O1"], b=["B-10", "B-14"], test="test_KK17_",
         g="""Senaryo: Aflatoksin şüphesi
    Diyelim ki teslimat aflatoksin şüphesiyle "REDDEDILDI" olmuş
    Eğer ki yönetici teslimatı onaylamak isterse
    O zaman hata kodu "DURUM_GECERSIZ" olur
    Ve depo stoku 0 kalır
    Ve bu üretici için ödeme hazırlanmak istenirse hata kodu "ODENECEK_TESLIMAT_YOK" olur
    Ve teslimata yeniden kalite girilemez"""),
    # ------------------------------------------------------------------ fiyat
    dict(id="KK-18", oz="04_gunluk_fiyat", baslik="Tartımdan sonraki fiyat değişikliği etkilemez", moscow="Must",
         kurallar=["KURAL-F2"], b=["B-04"], test="test_KK18_",
         g="""Senaryo: Tartımdan sonra fiyat artar (slayt 24 örneği)
    Diyelim ki sınıf 1 fiyatı 08:00'den itibaren 450,00 TL
    Ve teslimatın brüt tartımı 09:00'da yapılmış
    Ve 10:00'dan itibaren geçerli 500,00 TL'lik yeni fiyat girilmiş
    Eğer ki kalite sonucu 11:00'de sınıf 1 olarak girilirse
    O zaman teslimatın birim fiyatı 450,00 TL olur
    Ve 10:30'da tartılan yeni teslimatın birim fiyatı 500,00 TL olur"""),
    dict(id="KK-19", oz="04_gunluk_fiyat", baslik="Geçerlilik anı tartım anına eşitse yeni fiyat", moscow="Must",
         kurallar=["KURAL-F2"], b=["B-04"], test="test_KK19_",
         g="""Senaryo: Sınırda fiyat
    Diyelim ki fiyat 08:00'den itibaren 450,00 TL, 09:00:00'dan itibaren 455,00 TL
    Eğer ki brüt tartım tam 09:00:00'da yapılırsa
    O zaman birim fiyat 455,00 TL olur"""),
    dict(id="KK-20", oz="04_gunluk_fiyat", baslik="Fiyat yoksa bekler, gelince günün ilk fiyatıyla fiyatlanır", moscow="Must",
         kurallar=["KURAL-F3"], b=["B-05"], test="test_KK20_",
         g="""Senaryo: Fiyat girilmeden yapılan tartım
    Diyelim ki 15.09.2026 için hiç fiyat yok
    Ve teslimat 07:00'de tartılıp sınıf 1 olarak sınıflandırılmış
    O zaman teslimat "FIYAT_BEKLIYOR" olur ve tutarı boştur
    Eğer ki yönetici 08:00'den geçerli 440,00 TL fiyat girerse
    O zaman teslimat kendiliğinden "FIYATLANDI" olur ve birim fiyatı 440,00 TL olur
    Ve 12:00'den geçerli 460,00 TL girilse de birim fiyat 440,00 TL kalır
    Ve sınıf 2'ye ait bekleyen teslimat sınıf 1 fiyatıyla fiyatlanmaz"""),
    dict(id="KK-21", oz="04_gunluk_fiyat", baslik="Gece yarısı ve saat dilimi sınırı", moscow="Must",
         kurallar=["KURAL-G1", "KURAL-F2"], b=["B-03"], test="test_KK21_",
         g="""Senaryo: Gün sınırı
    Diyelim ki yalnızca 16.09.2026 için 500,00 TL fiyat var
    Eğer ki teslimat 15.09.2026 23:59:59'da tartılırsa
    O zaman teslimat "FIYAT_BEKLIYOR" olur (16'sının fiyatını almaz)
    Ve 15.09 fiyatı 450,00 TL girilince 450,00 TL ile fiyatlanır
    Ve 16.09.2026 00:00:00'da tartılan teslimat 500,00 TL alır
    Ve "2026-09-15T21:00:00Z" (UTC) zamanında tartılan teslimat 16.09 sayılır ve 500,00 TL alır"""),
    dict(id="KK-22", oz="04_gunluk_fiyat", baslik="Fiyat girişi doğrulaması", moscow="Must",
         kurallar=["KURAL-F1"], b=["B-15"], test="test_KK22_",
         g="""Senaryo taslağı: Fiyat doğrulama
    Eğer ki yönetici sınıf "<sinif>" için "<fiyat>" fiyat girerse
    O zaman yanıt kodu <kod> olur
    Örnekler:
      | fiyat | sinif | kod |
      | 0     | 1     | 400 |
      | -1    | 1     | 400 |
      | 450   | 4     | 400 |
      | x     | 1     | 400 |
      | 0.01  | 3     | 201 |"""),
    dict(id="KK-22c", oz="04_gunluk_fiyat", baslik="Tartımdan sonra girilen güncelleme o teslimatı etkilemez", moscow="Must",
         kurallar=["KURAL-F1", "KURAL-F2", "KURAL-Q5"], b=["B-04", "B-15"], test="test_KK22c_",
         g="""Senaryo: Başlangıç zamanı verilmeden gün içinde fiyat güncellemesi
    Diyelim ki 15.09 07:00'de 1. sınıf için 450,00 TL girilmiş (günün ilk fiyatı, 00:00'dan geçerli)
    Ve teslimat 09:00'da brüt tartılmış
    Eğer ki yönetici 15:00'te başlangıç vermeden 500,00 TL girerse
    O zaman yeni fiyat 15:00'ten geçerli olur ve 16:00'da girilen kaliteyle teslimat 450,00 TL ile fiyatlanır
    Ve 15:30'da "00:00'dan geçerli" ya da "10:00'dan geçerli" diye girilen fiyat "FIYAT_SIRASI_GECERSIZ" ile reddedilir
    Ve 17:00'de "16:00'dan geçerli" diye girilen fiyat da (son sürümden sonra olsa bile giriş anından önce) reddedilir
    Ve kalite yeniden girilse bile teslimatın fiyatı 450,00 TL kalır"""),
    dict(id="KK-22b", oz="04_gunluk_fiyat", baslik="Geriye dönük fiyat sürümü girilemez", moscow="Should",
         kurallar=["KURAL-F1"], b=["B-15", "B-04"], test="test_KK22b_",
         g="""Senaryo: Geçmişe fiyat yazmak
    Diyelim ki 15.09 için 10:00'dan geçerli fiyat var
    Eğer ki 09:00'dan geçerli yeni fiyat girilmek istenirse
    O zaman yanıt kodu 409 ve hata kodu "FIYAT_SIRASI_GECERSIZ" olur
    Ve geçerlilik başlangıcı başka güne düşen fiyat 400 ile reddedilir
    Ve son sürümle aynı başlangıç zamanını taşıyan fiyat da "FIYAT_SIRASI_GECERSIZ" ile reddedilir"""),
    # ------------------------------------------------------------------ onay, stok, iptal
    dict(id="KK-23", oz="05_onay_stok_iptal", baslik="Onay, ödemeye esas ağırlığı sınıf stokuna ekler", moscow="Must",
         kurallar=["KURAL-O1", "KURAL-S1"], b=["B-26", "B-33"], test="test_KK23_",
         g="""Senaryo: Stok girişi
    Diyelim ki sınıf 1 (fire sonrası 970,0 kg) ve sınıf 2 (1 000,0 kg) iki teslimat fiyatlanmış
    Eğer ki yönetici ikisini de onaylarsa
    O zaman sınıf 1 stoku 970,0 kg, sınıf 2 stoku 1 000,0 kg, toplam 1 970,0 kg olur"""),
    dict(id="KK-24", oz="05_onay_stok_iptal", baslik="FIYAT_BEKLIYOR teslimat onaylanamaz", moscow="Must",
         kurallar=["KURAL-O1", "KURAL-F3"], b=["B-05"], test="test_KK20_KK24_",
         g="""Senaryo: Fiyatsız onay
    Diyelim ki teslimat "FIYAT_BEKLIYOR" durumunda
    Eğer ki yönetici onaylamak isterse
    O zaman hata kodu "DURUM_GECERSIZ" olur"""),
    dict(id="KK-25", oz="05_onay_stok_iptal", baslik="Dört göz: kaliteyi giren onaylayamaz", moscow="Must",
         kurallar=["KURAL-O1"], b=["B-24", "B-33"], test="test_KK25_",
         g="""Senaryo: Aynı kişi
    Diyelim ki kalite sonucunu "hasan" kullanıcısı girmiş
    Eğer ki "hasan" YONETICI rolüyle teslimatı onaylamak isterse
    O zaman yanıt kodu 403 ve hata kodu "DORT_GOZ_IHLALI" olur
    Ve başka bir yönetici onaylayabilir (200)"""),
    dict(id="KK-26", oz="05_onay_stok_iptal", baslik="Depo kapasitesi sınırı", moscow="Should",
         kurallar=["KURAL-S2", "KURAL-R3"], b=["B-27"], test="test_KK26_",
         g="""Senaryo: Kapasite tam dolar, sonra aşılır
    Diyelim ki depo kapasitesi 1 001 kg ve stokta 1 000,0 kg var
    Eğer ki 1,0 kg'lık teslimat onaylanırsa
    O zaman onay başarılı olur (toplam tam 1 001,0 kg)
    Eğer ki bir 1,0 kg'lık teslimat daha onaylanmak istenirse
    O zaman hata kodu "DEPO_KAPASITESI_ASILDI" olur, teslimat "FIYATLANDI" kalır, stok 1 001,0 kg kalır
    Ve stok raporunda kapasite 1 001 kg ve doluluk %100,00 görünür"""),
    dict(id="KK-27", oz="05_onay_stok_iptal", baslik="Stok çıkışı negatife düşemez", moscow="Must",
         kurallar=["KURAL-S3"], b=["B-28"], test="test_KK27_",
         g="""Senaryo: Stok çıkışı
    Diyelim ki sınıf 1 stoku 1 000,0 kg
    Eğer ki depo sorumlusu 1 000,1 kg SATIS çıkışı yapmak isterse
    O zaman hata kodu "YETERSIZ_STOK" olur
    Eğer ki 1 000,0 kg SEVK çıkışı yaparsa
    O zaman sınıf 1 stoku 0 olur
    Ve muhasebe stok çıkışı yapamaz (403); "HEDIYE" gerekçesi reddedilir (400)"""),
    dict(id="KK-39", oz="05_onay_stok_iptal", baslik="İptal gerekçesi zorunlu", moscow="Must",
         kurallar=["KURAL-I1"], b=["B-08", "B-32"], test="test_KK39_",
         g="""Senaryo: Gerekçesiz iptal
    Diyelim ki "TARTILDI" bir teslimat var
    Eğer ki gerekçe boş ya da yalnızca boşluk gönderilirse
    O zaman hata kodu "GEREKCE_ZORUNLU" olur
    Eğer ki gerekçe "Yanlış üretici seçildi" ile iptal edilirse
    O zaman teslimat "IPTAL" olur ve ikinci iptal 409 ile reddedilir"""),
    dict(id="KK-40", oz="05_onay_stok_iptal", baslik="Onaylı teslimatı yalnızca yönetici iptal eder, stok düşer", moscow="Should",
         kurallar=["KURAL-I2"], b=["B-32"], test="test_KK40_",
         g="""Senaryo: Onay sonrası iptal
    Diyelim ki 1 000,0 kg'lık teslimat onaylanmış
    Eğer ki kantar görevlisi iptal etmek isterse
    O zaman yanıt kodu 403 olur
    Eğer ki yönetici "Kantar arızası" gerekçesiyle iptal ederse
    O zaman teslimat "IPTAL" olur ve toplam stok 0 olur"""),
    dict(id="KK-40b", oz="05_onay_stok_iptal", baslik="Stok çıkmışsa onaylı iptal reddedilir", moscow="Should",
         kurallar=["KURAL-I2", "KURAL-S3"], b=["B-32"], test="test_KK40b_",
         g="""Senaryo: Satılmış ürünün iptali
    Diyelim ki 1 000,0 kg'lık onaylı teslimatın 500 kg'ı satılmış
    Eğer ki yönetici teslimatı iptal etmek isterse
    O zaman hata kodu "YETERSIZ_STOK" olur ve teslimat "ONAYLANDI" kalır"""),
    dict(id="KK-41", oz="05_onay_stok_iptal", baslik="Ödemedeki teslimat iptal edilemez", moscow="Must",
         kurallar=["KURAL-I2", "KURAL-P5"], b=["B-32"], test="test_KK41_",
         g="""Senaryo: Ödemeye bağlı teslimat
    Diyelim ki teslimat hazırlanmış bir ödemede ("ODEMEDE")
    Eğer ki yönetici iptal etmek isterse
    O zaman hata kodu "DURUM_GECERSIZ" olur"""),
    # ------------------------------------------------------------------ ödeme
    dict(id="KK-28", oz="06_avans_kesinti_odeme", baslik="Ödeme hesabı ve para korunumu", moscow="Must",
         kurallar=["KURAL-F4", "KURAL-D1", "KURAL-D2"], b=["B-17", "B-18", "B-19"], test="test_KK28_",
         g="""Senaryo: Avanssız ödeme
    Diyelim ki üreticinin 970,0 kg sınıf 1 (450,00 TL) onaylı teslimatı var
    Eğer ki muhasebe HAVALE ödemesi hazırlarsa
    O zaman brüt tutar 436 500,00 TL olur
    Ve stopaj 8 730,00 TL (%2), borsa tescil 873,00 TL (%0,2) olur
    Ve net hak ediş ve ödenecek tutar 426 897,00 TL olur
    Ve kesintiler + avans mahsubu + ödenecek = brüt tutar (kuruşu kuruşuna)"""),
    dict(id="KK-28b", oz="06_avans_kesinti_odeme", baslik="Kuruş yuvarlama (yarım yukarı, kalem bazında)", moscow="Must",
         kurallar=["KURAL-G2", "KURAL-G3"], b=["B-16"], test="test_KK28b_",
         g="""Senaryo: Küsuratlı tutar
    Diyelim ki 1,7 kg × 10,33 TL = 17,561 TL'lik teslimat var
    Eğer ki ödeme hazırlanırsa
    O zaman brüt 17,56 TL, stopaj 0,35 TL (0,3512), borsa 0,04 TL (0,03512), ödenecek 17,17 TL olur
    Ve tüm tutarlar tam iki ondalıklı metin olarak döner (kayan nokta hatası yok)"""),
    dict(id="KK-29", oz="06_avans_kesinti_odeme", baslik="Avanslar en eskiden başlanarak (FIFO) mahsup edilir", moscow="Must",
         kurallar=["KURAL-A1", "KURAL-A2"], b=["B-20", "B-21"], test="test_KK29_",
         g="""Senaryo: İki avans, yetersiz hak ediş
    Diyelim ki üreticiye 01.03'te 1 000 TL, 01.05'te 10 000 TL avans verilmiş
    Ve 10 000,00 TL brüt (net hak ediş 9 780,00 TL) onaylı teslimatı var
    Eğer ki ödeme hazırlanırsa
    O zaman 1. avanstan 1 000,00 TL, 2. avanstan 8 780,00 TL mahsup edilir"""),
    dict(id="KK-30", oz="06_avans_kesinti_odeme", baslik="Ödenecek asla negatif olmaz; kalan avans devreder", moscow="Must",
         kurallar=["KURAL-A2", "KURAL-D2", "KURAL-P2"], b=["B-21"], test="test_KK29_KK30_",
         g="""Senaryo: Devreden avans borcu (KK-29'un devamı)
    O zaman ödenecek tutar 0,00 TL ve yöntem "MAHSUP" olur
    Ve ödeme tamamlanınca ekstrede kalan avans borcu 1 220,00 TL görünür
    Eğer ki yeni 10 000,00 TL'lik teslimat için ödeme hazırlanırsa
    O zaman 1 220,00 TL mahsup edilir ve ödenecek 8 560,00 TL olur"""),
    dict(id="KK-31", oz="06_avans_kesinti_odeme", baslik="Havale için IBAN gerekir", moscow="Must",
         kurallar=["KURAL-P2"], b=["B-22"], test="test_KK31_",
         g="""Senaryo: IBAN'sız üretici
    Diyelim ki üreticinin IBAN'ı yok ve onaylı teslimatı var
    Eğer ki HAVALE ödemesi hazırlanmak istenirse
    O zaman hata kodu "IBAN_YOK" olur ve teslimat "ONAYLANDI" kalır"""),
    dict(id="KK-32", oz="06_avans_kesinti_odeme", baslik="Nakit ödeme üst sınırı", moscow="Should",
         kurallar=["KURAL-P2"], b=["B-22"], test="test_KK32_",
         g="""Senaryo taslağı: Nakit sınırı (7 000,00 TL; kesinti oranları 0)
    Diyelim ki 8 000,00 TL'lik teslimat ve <avans> TL avans var
    Eğer ki NAKIT ödeme hazırlanırsa
    O zaman yanıt kodu <kod> olur
    Örnekler:
      | avans   | odenecek | kod                        |
      | 1000.00 | 7000.00  | 201                        |
      | 999.99  | 7000.01  | 409 NAKIT_LIMIT_ASILDI     |"""),
    dict(id="KK-33", oz="06_avans_kesinti_odeme", baslik="Ödemeyi hazırlayan onaylayamaz", moscow="Must",
         kurallar=["KURAL-P3"], b=["B-24"], test="test_KK33_",
         g="""Senaryo: Ödemede dört göz
    Diyelim ki ödemeyi "ayse" hazırlamış
    Eğer ki "ayse" YONETICI rolüyle onaylamak isterse
    O zaman hata kodu "DORT_GOZ_IHLALI" (403) olur
    Ve MUHASEBE rolü onaylayamaz (403); onaysız ödeme gönderilemez (409)"""),
    dict(id="KK-34", oz="06_avans_kesinti_odeme", baslik="Mükerrer ödeme yok", moscow="Must",
         kurallar=["KURAL-P1", "KURAL-P5"], b=["B-23"], test="test_KK34_",
         g="""Senaryo: Aynı teslimata ikinci ödeme
    Diyelim ki teslimat bir ödemede
    Eğer ki aynı teslimat için ikinci ödeme hazırlanmak istenirse
    O zaman 409 ile reddedilir
    Ve ödeme tamamlanınca teslimat "ODENDI" olur, yeniden ödenemez, tamamlanan ödeme iptal edilemez"""),
    dict(id="KK-35", oz="06_avans_kesinti_odeme", baslik="Ödeme iptali teslimatı ve avansı geri bırakır", moscow="Must",
         kurallar=["KURAL-P4"], b=["B-35", "B-21"], test="test_KK35_",
         g="""Senaryo: Hazırlanmış ödemenin iptali
    Diyelim ki 500 TL avans ödemeye ayrılmış
    Eğer ki muhasebe ödemeyi "IBAN yanlış" açıklamasıyla iptal ederse
    O zaman ödeme "IPTAL", teslimat "ONAYLANDI" olur
    Ve yeni ödeme aynı 500,00 TL avansı yeniden mahsup eder"""),
    dict(id="KK-36", oz="06_avans_kesinti_odeme", baslik="Başarısız banka gönderimi yeniden denenir", moscow="Should",
         kurallar=["KURAL-P3", "KURAL-P4"], b=["B-35"], test="test_KK36_",
         g="""Senaryo: Banka reddi
    Diyelim ki ödeme onaylanıp gönderilmiş
    Eğer ki banka sonucu başarısız dönerse
    O zaman ödeme "BASARISIZ", teslimat "ODEMEDE" kalır
    Eğer ki yeniden gönderilip başarılı dönerse
    O zaman ödeme "TAMAMLANDI", teslimat "ODENDI" olur"""),
    dict(id="KK-37", oz="06_avans_kesinti_odeme", baslik="Ödenecek teslimat yoksa ödeme hazırlanamaz", moscow="Must",
         kurallar=["KURAL-P1"], b=["B-23"], test="test_KK37_",
         g="""Senaryo: Boş ödeme
    Diyelim ki üreticinin onaylı teslimatı yok
    Eğer ki ödeme hazırlanmak istenirse
    O zaman hata kodu "ODENECEK_TESLIMAT_YOK" olur"""),
    dict(id="KK-38", oz="06_avans_kesinti_odeme", baslik="Başka üreticinin teslimatı ödenemez", moscow="Must",
         kurallar=["KURAL-P1"], b=["B-23"], test="test_KK37_KK38_",
         g="""Senaryo: Yanlış sahiplik
    Diyelim ki teslimat 2 numaralı üreticiye ait
    Eğer ki 1 numaralı üretici için bu teslimatla ödeme hazırlanmak istenirse
    O zaman hata kodu "TESLIMAT_BASKA_URETICININ" olur"""),
    dict(id="KK-45", oz="06_avans_kesinti_odeme", baslik="Müstahsil makbuzu yalnızca tamamlanan ödeme için", moscow="Should",
         kurallar=["KURAL-P6"], b=["B-17"], test="test_KK45_",
         g="""Senaryo: Makbuz
    Diyelim ki ödeme "HAZIRLANDI" durumunda
    Eğer ki makbuz istenirse
    O zaman 409 döner
    Eğer ki ödeme tamamlandıktan sonra makbuz istenirse
    O zaman makbuzda üreticinin TCKN'si, teslimatın fiş numarası ve ödenen tutar bulunur"""),
    # ------------------------------------------------------------------ rapor, denetim, yetki, parametre
    dict(id="KK-42", oz="07_rapor_denetim_yetki", baslik="Kimliksiz istek 401, yetkisiz rol 403 ve veri değişmez", moscow="Must",
         kurallar=["KURAL-G5"], b=["B-24"], test="test_KK42_",
         g="""Senaryo: Kimlik ve yetki
    Eğer ki kimlik başlıkları olmadan üretici kaydı gönderilirse
    O zaman yanıt kodu 401 ve hata kodu "KIMLIK_YOK" olur
    Eğer ki KALITE rolü fiyat girmek isterse
    O zaman 403 "YETKISIZ" döner ve fiyat listesi boş kalır
    Eğer ki DEPO rolü üretici kaydetmek isterse
    O zaman 403 döner ve üretici listesi boş kalır"""),
    dict(id="KK-42b", oz="07_rapor_denetim_yetki", baslik="Yetki matrisi: her korumalı işlem × her rol", moscow="Must",
         kurallar=["KURAL-G5"], b=["B-24"], test="test_KK42b_",
         g="""Senaryo taslağı: Yetki matrisi (05_Is_Kurallari.md §10)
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
    # 8 işlem × 5 rol = 40 durum. Mutasyon testi (M22) sonrası eklendi."""),
    dict(id="KK-43", oz="07_rapor_denetim_yetki", baslik="Günlük alım raporu", moscow="Should",
         kurallar=["KURAL-R1"], b=["B-29", "B-14"], test="test_KK43_",
         g="""Senaryo: 15.09.2026 raporu
    Diyelim ki 15.09'da 1 000,0 kg sınıf 1 (100 TL) ve 1 000,0 kg sınıf 2 (80 TL) onaylı teslimat var
    Ve 1 reddedilen, 1 iptal edilen, 1 onay bekleyen teslimat ve 16.09'da 1 onaylı teslimat var
    Eğer ki 15.09 raporu alınırsa
    O zaman onaylı teslimat sayısı 2, toplam net 2 000,0 kg, brüt tutar 180 000,00 TL olur
    Ve sınıf 1 brüt tutarı 100 000,00 TL, sınıf 2 ödemeye esas 1 000,0 kg olur
    Ve reddedilen 1, iptal 1 olur"""),
    dict(id="KK-44", oz="07_rapor_denetim_yetki", baslik="Üretici ekstresi", moscow="Should",
         kurallar=["KURAL-R2"], b=["B-29"], test="test_KK44_",
         g="""Senaryo: Ekstre
    Diyelim ki üreticiye 2 000 TL avans verilmiş ve 10 000,00 TL'lik teslimatının ödemesi tamamlanmış
    Eğer ki ekstre alınırsa
    O zaman toplam hak ediş 10 000,00, toplam avans 2 000,00, kalan avans borcu 0 olur
    Ve toplam ödenen 7 780,00 TL olur; 1 teslimat ve 1 ödeme listelenir"""),
    dict(id="KK-46", oz="07_rapor_denetim_yetki", baslik="Denetim izi", moscow="Must",
         kurallar=["KURAL-G4"], b=["B-25"], test="test_KK46_",
         g="""Senaryo: Teslimat geçmişi
    Diyelim ki bir teslimat açılmış, tartılmış, sınıflandırılmış, fiyatlanmış ve onaylanmış
    Eğer ki teslimat geçmişi istenirse
    O zaman "ac, brut_tartim, dara_tartim, kalite, fiyat, onay" olaylarının hepsi bulunur
    Ve onay olayında kullanıcı "mudur.hasan" ve önceki durum "FIYATLANDI" yazar"""),
    dict(id="KK-47", oz="07_rapor_denetim_yetki", baslik="Parametre değişikliği ve yetkisi", moscow="Should",
         kurallar=["KURAL-D1", "KURAL-G5"], b=["B-17", "B-34"], test="test_KK47_",
         g="""Senaryo: Stopaj oranı değişir
    Eğer ki MUHASEBE stopaj oranını değiştirmek isterse 403 döner
    Ve bilinmeyen parametre ya da sınıf eşiklerinin sırasını bozan değer 400 ile reddedilir
    Eğer ki YONETICI stopaj oranını %4 yaparsa
    O zaman 10 000,00 TL'lik yeni ödemenin stopajı 400,00 TL olur"""),
    dict(id="KK-48", oz="07_rapor_denetim_yetki", baslik="Uçtan uca hasat günü", moscow="Must",
         kurallar=["KURAL-K3", "KURAL-Q4", "KURAL-F2", "KURAL-D1", "KURAL-A2", "KURAL-P6", "KURAL-S3"],
         b=["B-02", "B-04", "B-07", "B-09", "B-21"], test="test_KK48_",
         g="""Senaryo: Fatma Yıldız'ın teslimatı
    Diyelim ki Fatma Yıldız'a 50 000 TL avans verilmiş, sınıf 1 fiyatı 07:00'den itibaren 450,00 TL
    Ve 100 çuvallık araç 08:10'da brüt 14 250 kg, 08:40'ta dara 9 100 kg tartılmış (net 5 100,0 kg)
    Eğer ki kalite nem %7,4, yabancı madde %0,8, kapalı %8 girilirse
    O zaman sınıf 1, fire 61,2 kg, ödemeye esas 5 038,8 kg, tutar 2 267 460,00 TL olur
    Eğer ki onaylanıp ödeme hazırlanırsa
    O zaman stopaj 45 349,20, borsa 4 534,92, avans mahsubu 50 000,00, ödenecek 2 167 575,88 TL olur
    Ve ödeme tamamlanınca makbuz alınır; 5 000 kg sevk sonrası sınıf 1 stoku 38,8 kg kalır"""),
    dict(id="KK-53", oz="07_rapor_denetim_yetki", baslik="Eksik alanlı istek 400 döner, sistem çökmez", moscow="Must",
         kurallar=["KURAL-G5"], b=[], test="test_KK53_",
         g="""Senaryo taslağı: Eksik alan
    Eğer ki "<yol>" isteği "<eksik>" alanı olmadan gönderilirse
    O zaman yanıt kodu 400 olur ve sistem çalışmaya devam eder
    Örnekler:
      | yol         | eksik      |
      | /ureticiler | ad, soyad  |
      | /fiyatlar   | fiyat      |
      | /teslimatlar| uretici_id |
      | /avanslar   | tutar      |
      | /stok/cikis | kg         |"""),
    # ------------------------------------------------------------------ durum makinesi, değişmez, kalite senaryosu
    dict(id="KK-49", oz="08_durum_degismez_kalite", baslik="Teslimat durum makinesinde geçersiz geçişler", moscow="Must",
         kurallar=["KURAL-K5", "KURAL-Q5", "KURAL-I1"], b=["B-08", "B-13"], test="test_KK49_",
         g="""Senaryo taslağı: Geçersiz geçiş (09_Durum_Makineleri.md)
    Diyelim ki teslimat "<durum>" durumunda
    Eğer ki "<olay>" olayı gönderilirse
    O zaman hata kodu "DURUM_GECERSIZ" olur
    Örnekler:
      | durum         | olay              |
      | ACIK          | dara_tartim       |
      | ACIK          | kalite            |
      | ACIK          | onay              |
      | BRUT_TARTILDI | brut_tartim       |
      | ONAYLANDI     | kalite            |
      | ONAYLANDI     | onay              |
      | REDDEDILDI    | onay              |
      | IPTAL         | iptal             |
      | IPTAL         | brut_tartim       |"""),
    dict(id="KK-50", oz="08_durum_degismez_kalite", baslik="Ödeme durum makinesinde geçersiz geçişler", moscow="Must",
         kurallar=["KURAL-P3", "KURAL-P4"], b=["B-35"], test="test_KK50_",
         g="""Senaryo taslağı: Ödeme geçersiz geçiş
    Diyelim ki ödeme "<durum>" durumunda
    Eğer ki "<olay>" yapılırsa
    O zaman <sonuc> döner
    Örnekler:
      | durum      | olay   | sonuc                 |
      | HAZIRLANDI | gonder | DURUM_GECERSIZ        |
      | HAZIRLANDI | sonuc  | DURUM_GECERSIZ        |
      | HAZIRLANDI | makbuz | 409                   |
      | GONDERILDI | iptal  | DURUM_GECERSIZ        |
      | TAMAMLANDI | onay   | DURUM_GECERSIZ        |"""),
    dict(id="KK-51", oz="08_durum_degismez_kalite", baslik="Değişmezler her rastgele girdide korunur (özellik tabanlı; alt durumlar KK-51a–d)", moscow="Must",
         kurallar=["KURAL-K3", "KURAL-Q4", "KURAL-F4", "KURAL-D2", "KURAL-A2", "KURAL-S3"], b=["B-16", "B-21", "B-26"], test="test_KK51",
         g="""Senaryo: Özellikler (hypothesis; her biri 40 rastgele örnek)
    O zaman her tartımda net = brüt − dara − çuval × 0,5 (0,1 kg'a yuvarlı)
    Ve kabul edilen her teslimatta fire ≥ 0 ve fire + ödemeye esas = net ve tutar = esas × fiyat
    Ve her ödemede brüt = kesintiler + mahsup + ödenecek, ödenecek ≥ 0, mahsup ≤ toplam avans
    Ve hiçbir giriş/çıkış dizisinde stok negatif olmaz
    Ve yabancı madde artarsa ödemeye esas ağırlık artmaz (monotonluk)"""),
    dict(id="KK-52", oz="08_durum_degismez_kalite", baslik="KS-01 Kantar yanıt süresi", moscow="Should",
         kurallar=["KS-01"], b=["B-30"], test="test_KK52_",
         g="""Senaryo: Hasat yoğunluğu (kalite senaryosu KS-01)
    Diyelim ki hasat döneminde art arda 100 araç tartılıyor
    Eğer ki her biri için brüt tartım gönderilirse
    O zaman isteklerin %95'i 500 ms'den kısa sürede yanıtlanır"""),
    dict(id="KK-54", oz="08_durum_degismez_kalite", baslik="KS-05 Yeniden başlatınca veri korunur", moscow="Must",
         kurallar=["KS-05", "KURAL-G4", "KURAL-G3"], b=["B-25"], test="test_KK54_",
         g="""Senaryo: Sunucu kapanıp açılır (kalite senaryosu KS-05)
    Diyelim ki sistem test modu kapalı ve bir veri dosyasıyla çalışıyor
    Ve bir üretici, 1 000 TL avans, 450,00 TL fiyat ve onaylı bir teslimat kaydedilmiş
    Eğer ki sistem kapatılıp aynı veri dosyasıyla yeniden başlatılırsa
    O zaman teslimat "ONAYLANDI" ve tutarı "436500.00" olarak görünür
    Ve stok ve denetim izi kapanıştan önceki ile aynıdır
    Ve yeni fiş numarası eskisiyle çakışmaz ve avans yeni ödemede mahsup edilir
    Ve diskte yarım kalmış geçici dosya bulunmaz"""),
    dict(id="KK-57", oz="01_uretici_kaydi", baslik="Geçerli IBAN güncellemesi kaydedilir ve izi tutulur", moscow="Should",
         kurallar=["KURAL-U4", "KURAL-G4"], b=["B-25"], test="test_KK57_",
         g="""Senaryo: Üreticinin IBAN'ı değişir
    Diyelim ki IBAN'ı kayıtlı AKTIF bir üretici var
    Eğer ki yönetici IBAN'ı boşluklu ve küçük harfli yazılmış geçerli yeni bir IBAN ile günceller
    O zaman üretici kaydında yeni IBAN boşluksuz ve büyük harfle görünür
    Ve sonraki havale ödemesi yeni IBAN'a hazırlanır
    Ve kooperatif ortaklığı ve telefon değişikliği kaydedilir ve denetim izine yazılır
    Ve IBAN null yapılınca havale "IBAN_YOK" ile reddedilir"""),
    dict(id="KK-58", oz="07_rapor_denetim_yetki", baslik="Teslimat sorgusu üretici, durum ve güne göre süzülür", moscow="Should",
         kurallar=["KURAL-R4"], b=["B-29"], test="test_KK58_",
         g="""Senaryo: Süzgeçlerin birlikte uygulanması
    Diyelim ki A üreticisinin 15 Eylül'de 1 onaylı ve 1 reddedilmiş, 16 Eylül'de 1 onaylı teslimatı var
    Ve B üreticisinin 15 Eylül'de 1 onaylı ve tartılmamış 1 açık teslimatı var
    Eğer ki "uretici_id=A&durum=ONAYLANDI&tarih=2026-09-15" ile sorgulanırsa
    O zaman yalnızca A'nın 15 Eylül'deki onaylı teslimatı döner
    Ve "tarih=2026-09-15" sorgusu açık (tartılmamış) teslimatı içermez
    Ve sayı olmayan bir teslimat numarası 404 "BULUNAMADI" döner"""),
    dict(id="KK-59", oz="07_rapor_denetim_yetki", baslik="Hatalı girdi doğru hata koduyla reddedilir ve hiçbir şey değişmez", moscow="Must",
         kurallar=["KURAL-G6", "KURAL-U1", "KURAL-U2", "KURAL-K2", "KURAL-Q1", "KURAL-A1", "KURAL-S3", "KURAL-P1"],
         b=["B-12"], test="test_KK59_",
         g="""Senaryo taslağı: Alan bazında geçersiz değerler
    Diyelim ki sistem çalışıyor ve geçerli bir üretici ile tartılmış bir teslimat var
    Eğer ki <işlem> isteği <geçersiz değer> ile gönderilirse
    O zaman yanıt kodu <http> ve hata kodu <hata_kodu> olur
    Ve stok, üretici ve teslimat kayıtları istekten önceki ile aynıdır

    Örnekler:
      | işlem              | geçersiz değer                | http | hata_kodu          |
      | üretici kaydı      | TCKN'nin 10. hanesi yanlış    | 400  | GECERSIZ_TCKN      |
      | dara tartımı       | cuval_adedi "iki"             | 400  | GECERSIZ_TARTIM    |
      | kalite             | aflatoksin_supheli "evet"     | 400  | GECERSIZ_KALITE    |
      | avans              | tutar 0                       | 400  | GECERSIZ_TUTAR     |
      | stok çıkışı        | sınıf 4                       | 400  | GECERSIZ_ISTEK     |
      | ödeme hazırlama    | yöntem "CEK"                  | 400  | GECERSIZ_ISTEK     |
      | parametre          | kesinti oranları toplamı 110  | 400  | GECERSIZ_PARAMETRE |
      | brüt tartımı       | kg 0,04 (yuvarlanınca 0,0)    | 400  | GECERSIZ_TARTIM    |
      | dara tartımı       | cuval_adedi 1,5               | 400  | GECERSIZ_TARTIM    |
      | kalite             | aflatoksin alanı hiç yok      | 400  | GECERSIZ_ISTEK     |
      | üretici kaydı      | kooperatif_ortagi "false"     | 400  | GECERSIZ_ISTEK     |
      | brüt tartımı       | kg "NaN"                      | 400  | GECERSIZ_TARTIM    |
      | brüt tartımı       | zaman "dün"                   | 400  | GECERSIZ_ISTEK     |"""),
    dict(id="KK-61", oz="07_rapor_denetim_yetki", baslik="Ekstrede avans bakiyeleri ödeme yaşam döngüsüyle tutarlı", moscow="Should",
         kurallar=["KURAL-R2", "KURAL-A2", "KURAL-P4"], b=["B-21", "B-29"], test="test_KK61_",
         g="""Senaryo: Avans borcu, ayrılan ve açık bakiye
    Diyelim ki üreticiye 1 000 TL avans verilmiş ve onaylı bir teslimatı var
    Eğer ki ödeme hazırlanırsa
    O zaman kalan avans borcu "1000.00", açık avans bakiyesi "0.00", ayrılmış mahsup "1000.00" olur
    Ve ödeme tamamlanınca üçü de "0.00" olur"""),
    dict(id="KK-60", oz="07_rapor_denetim_yetki", baslik="Bilinmeyen yol, yanlış yöntem ve bozuk gövde JSON hata döner", moscow="Should",
         kurallar=["KURAL-G6"], b=[], test="test_KK60_",
         g="""Senaryo: Arayüz düzeyindeki hatalar
    Eğer ki var olmayan bir adres istenirse
    O zaman yanıt 404 ve hata kodu "BULUNAMADI" olur
    Ve "DELETE /teslimatlar" isteği 405 ve "GECERSIZ_ISTEK" döner
    Ve gövdesi JSON dizi olan "POST /ureticiler" isteği 400 "GECERSIZ_ISTEK" döner
    Ve "tarih" verilmeyen günlük rapor isteği 400 "GECERSIZ_ISTEK" döner
    Ve her hata yanıtının gövdesinde "hata_kodu" ve "mesaj" alanları vardır"""),
    dict(id="KK-55", oz="08_durum_degismez_kalite", baslik="KS-10 Eşzamanlı stok çıkışı tutarlı kalır", moscow="Should",
         kurallar=["KS-10", "KURAL-S3"], b=["B-26"], test="test_KK55_",
         g="""Senaryo: Aynı anda 20 çıkış isteği (kalite senaryosu KS-10)
    Diyelim ki sınıf 1 stoku 1 000,0 kg
    Eğer ki 20 istek aynı anda 100'er kg çıkış yapmaya çalışırsa
    O zaman tam 10 istek 200, 10 istek 409 "YETERSIZ_STOK" alır
    Ve sınıf 1 stoku 0 olur, hiçbir an negatif olmaz"""),
]
