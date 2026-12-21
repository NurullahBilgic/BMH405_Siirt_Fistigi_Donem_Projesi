# Kalite Senaryoları (İşlevsel Olmayan Gereksinimler)

> Hafta 5: "Hızlı", "güvenli", "kolay" test edilemez. Kalite senaryosu dört parçadır: **Ne zaman** (bağlam) · **Ne olunca** (uyarıcı) · **Sistem ne yapmalı** (tepki) · **Ne kadar iyi** (ölçü). *Sayıları mühendis uydurmaz, paydaşla birlikte belirler* — aşağıdaki sayılar ÖNERİ'dir, müşteri saatinde (B-30) teyit edilecektir.

| No | Nitelik | Ne zaman | Ne olunca | Sistem ne yapmalı | Ne kadar iyi | Doğrulama | Durum |
|---|---|---|---|---|---|---|---|
| **KS-01** | Performans | Hasat yoğunluğu (en yoğun saat) | Art arda 100 brüt tartım isteği gelir | Her tartımı kaydeder | İsteklerin %95'i < 500 ms | `test_KK52_KS01_kantar_yanit_suresi` (otomatik) | ÖNERİ (B-30) |
| KS-02 | Doğruluk (para) | Herhangi bir ödeme | Ödeme hazırlanır | Tutarları kuruşa kadar hesaplar | brüt = kesintiler + mahsup + ödenecek, **her** ödemede (0 sapma) | KK-28, KK-51b (özellik tabanlı, rastgele 40 örnek) | ÖNERİ |
| KS-03 | Güvenlik / yetki | Normal işletim | Yetkisiz rol korumalı bir işlem dener | Reddeder, veri değiştirmez | 8 korumalı işlem × 5 rol = 40 durumun **tamamı** doğru | KK-42, KK-42b | ÖNERİ (B-24) |
| KS-04 | Denetlenebilirlik | Bir teslimat hakkında itiraz | Denetçi geçmişi ister | Tüm olayları kim/rol/zaman/önce/sonra ile verir | Durum değiştiren olayların %100'ü izde; kayıt silinemez | KK-46 | ÖNERİ (B-25) |
| KS-05 | Dayanıklılık (veri) | Sunucu işlem sırasında kapanır | Yeniden başlatılır | Son tamamlanan işleme kadar veriyi yükler | Yarım yazılmış dosya yok (atomik yaz-değiştir); veri kaybı en çok 1 işlem | KK-54 `test_KK54_KS05_yeniden_baslatinca_veri_korunur` (sunucuyu kapatıp açar) + kod: geçici dosya + `os.replace` | ÖNERİ |
| KS-06 | Sağlamlık | Normal işletim | İstemci eksik/bozuk JSON gönderir | 400 ve açıklayıcı hata kodu döner, çökmez | 5 eksik alan senaryosunun tamamında 400, ardından `/saglik` 200 | KK-53 | ÖNERİ |
| KS-07 | Değiştirilebilirlik | Mevzuat değişir | Stopaj oranı değişir | Kod değişmeden yeni oranla hesaplar | Yönetici tek istekle (PUT /parametreler) < 1 dk | KK-47 | ÖNERİ |
| KS-08 | Değiştirilebilirlik | Hafta 11 değişiklik talebi | Yeni bir iş kuralı istenir | Değişiklik yerel kalır | Tipik talep ≤ 2 modül + ilgili testler (bkz. etki analizleri) | `06_Degisiklik_Talebi_Hazirligi` | ÖNERİ |
| KS-09 | Kullanılabilirlik | İlk kez kullanan kantar görevlisi | Bir teslimatı açıp tartmak ister | Arayüz yönlendirir | Yardımsız 2 dakikada tamamlar | Kullanıcı denemesi (elle; yapılacak) | AÇIK |
| KS-10 | Eşzamanlılık | İki görevli aynı anda işlem yapar | Aynı stok/avans üzerinde eşzamanlı istek | Tutarsızlık oluşmaz | Stok negatif olmaz, avans iki ödemeye ayrılmaz | KK-55 (20 eşzamanlı istek) + KK-51c; kod: servis kilidi (RLock) | ÖNERİ |
