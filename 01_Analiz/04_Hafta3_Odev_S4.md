# Hafta 3 Ödevi · Soru 4 (Dönem projesi, 15 puan)

> **Soru:** Problem tanımı belgesinde en az 10 belirsizlik bulunuz. Her biri için bir LLM'in sessizce yapabileceği bir varsayım yazınız. (Hafta 4 müşteri saatinde kullanılacak.)
> **Puanlama (slayt notu):** her anlamlı belirsizlik 1 p, her belirsizlik için makul bir LLM varsayımı 0,5 p.

> ⚠️ Hocanın dağıttığı **problem tanımı belgesi** bu bilgisayarda bulunamadı. "Cümle" sütunu slayt 24'teki konu başlıklarından ve tipik müşteri anlatımından yazılmıştır. Belge elinize geçince her satırı belgedeki gerçek cümle (sayfa/satır) ile değiştirin; belgede olup burada olmayan cümleleri yeni satır olarak ekleyin.

Aşağıda en riskli **15** belirsizlik verilmiştir (Hafta 3 kapanış slaytı en az 15 belirsizlik listelemeyi ister; tam liste: `03_Belirsizlik_Kaydi.md`, 35 kayıt). Bulma yöntemi: (1) slayt 24'teki 8 konunun her cümlesine vurgu tekniği (Gause & Weinberg), (2) altı belirsizlik türü kontrol listesi, (3) aynı istemi bir LLM'e "bunu kodla" ve "önce bana sor" diye ayrı ayrı verip çıktıları karşılaştırma (Hafta 4 slayt 22).

## 1. B-02 · Kantar tartımı · *Sözcüksel*

**Cümle:** “Aynı üretici aynı gün iki kez teslimat yaparsa ne olur?” (slayt 24, örnek belirsizlik)

**Olası yorumlar:** (a) “Teslimat” = her araç girişi; her biri ayrı fiş, ayrı fiyat · (b) “Teslimat” = üreticinin günlük toplamı; gün sonunda tek fiş · (c) Aynı gün ikinci teslimat kabul edilmez

**Bir LLM'in sessizce yapacağı varsayım:** İkinci tartımı ilk kaydın üzerine yazar ya da iki tartımı toplayıp günün tek fiyatıyla çarpar.

**Müşteriye soracağımız soru:** Mehmet Bey sabah 09:00'da 2 ton, öğleden sonra 15:00'te 1 ton getirdi; arada sınıf 1 fiyatı 450'den 470 TL'ye çıktı. Tek fiş mi iki fiş mi kesilir, her biri hangi fiyatla ödenir?

## 2. B-04 · Günlük fiyat · *Eksiklik*

**Cümle:** “Tartımdan sonra fiyat değişirse hangi fiyat geçerli?” (slayt 24, örnek belirsizlik)

**Olası yorumlar:** (a) Brüt tartım anında geçerli fiyat · (b) Kalite sınıflandırma ya da onay anındaki fiyat · (c) Ödeme anındaki fiyat · (d) Günün kapanış (son) fiyatı

**Bir LLM'in sessizce yapacağı varsayım:** Ödeme hesaplanırken o anki güncel fiyatı kullanır; tartım ile ödeme arasındaki fiyat değişimi üreticiye yansır.

**Müşteriye soracağımız soru:** Fıstık 09:00'da tartıldı, o an sınıf 1 fiyatı 450 TL. 10:00'da fiyat 500 TL'ye çıktı, kalite 11:00'de girildi. Üretici 500 TL isterse ne diyeceğiz? Fiyat düşseydi ne olurdu? Bu kuralı neden böyle istersiniz?

## 3. B-09 · Kalite sınıflandırması · *Muğlaklık*

**Cümle:** “Nemli ürün için kesinti yapılır.”

**Olası yorumlar:** (a) Belirli bir tolerans (ör. %7) üstündeki her nem puanı kadar ağırlık kesilir · (b) Nem oranının tamamı kadar ağırlık kesilir · (c) Nem kesintisi yapılmaz, yalnızca sınıf düşer

**Bir LLM'in sessizce yapacağı varsayım:** Nem oranının tamamını keser (ör. %8,5 nem → %8,5 kesinti) ya da hiç kesmez.

**Müşteriye soracağımız soru:** %8,5 nemli ve %1,5 yabancı maddeli 1.000 kg fıstık için kaç kg'a ödeme yapılmalı? Nemin hangi düzeyine kadar kesinti yapılmaz? Tam o düzeyde ölçülen ürün kesintiye girer mi?

## 4. B-10 · Kalite sınıflandırması · *Muğlaklık*

**Cümle:** “Kalitesiz ürün alınmaz.”

**Olası yorumlar:** (a) Nem/yabancı madde eşiğinin üstü ve aflatoksin şüphesi reddedilir · (b) Red yoktur; fiyat düşürülür · (c) Eşik değerin kendisi reddedilir (≥) · (d) Eşik değerin kendisi kabul edilir (>)

**Bir LLM'in sessizce yapacağı varsayım:** Eşikleri kendisi seçer ve “≥” ile karşılaştırır; sınırdaki ürünü reddeder.

**Müşteriye soracağımız soru:** Hangi ölçüm sonuçlarında ürün hiç alınmaz (nem, yabancı madde, kapalı tane, küf/aflatoksin)? Ölçüm tam sınır değerinde çıkarsa ürün alınır mı? Aflatoksin şüphesi olan ürünle ne yapılır?

## 5. B-11 · Kalite sınıflandırması · *Sözcüksel*

**Cümle:** “Ürün kalitesine göre sınıflandırılır.”

**Olası yorumlar:** (a) Sınıf = kapalı (çıtlamamış) tane oranına göre · (b) Sınıf = tane iriliğine (boy) göre · (c) Sınıf = renk/iç dolgunluğuna göre · (d) Birkaç ölçütün birleşimi

**Bir LLM'in sessizce yapacağı varsayım:** A/B/C gibi keyfi üç sınıf ve keyfi eşikler uydurur.

**Müşteriye soracağımız soru:** Siirt fıstığında sınıf neye göre belirleniyor: çıtlak oranı mı, tane iriliği mi? Kaç sınıf var ve sınır değerleri neler? Kapalı oranı tam %10,0 olan ürün hangi sınıftır?

## 6. B-17 · Avans ve kesintiler · *Muğlaklık*

**Cümle:** “Ödemeden yasal kesintiler yapılır.”

**Olası yorumlar:** (a) Gelir vergisi stopajı %2 · (b) Stopaj %1 (ürün/teslim şekline göre) · (c) Kooperatif ortaklarına farklı oran

**Bir LLM'in sessizce yapacağı varsayım:** İnternetten gördüğü bir oranı (%2) koda gömer.

**Müşteriye soracağımız soru:** Müstahsil makbuzunda hangi kesintiler hangi oranlarla yapılıyor? Bu oranları kim takip ediyor ve yıl içinde değişirse ne olur?

## 7. B-21 · Avans ve kesintiler · *Eksiklik*

**Cümle:** “Avanslar ödemeden düşülür.”

**Olası yorumlar:** (a) En eski avanstan başlanır (FIFO) · (b) Tüm avanslar tek seferde düşülür, eksi bakiye oluşabilir · (c) Üretici hangi avansın düşüleceğini seçer · (d) Avans, yasal kesintilerden önce / sonra düşülür

**Bir LLM'in sessizce yapacağı varsayım:** Avansın tamamını düşer; hak ediş yetmezse ödenecek tutar eksi çıkar.

**Müşteriye soracağımız soru:** Mart'ta 1.000 TL, Mayıs'ta 10.000 TL avans alan üreticinin net hak edişi 9.780 TL çıktı. Hangi avanstan ne kadar düşülür, kalan 1.220 TL ne olur?

## 8. B-24 · Ödeme · *Eksiklik*

**Cümle:** “Yönetici onaylar.”

**Olası yorumlar:** (a) Herkes her işlemi yapabilir · (b) Rol bazlı yetki · (c) Rol bazlı yetki + dört göz (giren ile onaylayan farklı)

**Bir LLM'in sessizce yapacağı varsayım:** Tek bir “admin” rolü varsayar; giren ile onaylayan aynı kişi olabilir.

**Müşteriye soracağımız soru:** Kantar görevlisi aynı zamanda fiyat girebilir mi? Kaliteyi ölçen kişi teslimatı onaylayabilir mi? Ödemeyi hazırlayan kişi onaylayabilir mi?

## 9. B-31 · Üretici kaydı · *Yapısal*

**Cümle:** “Bir alım firması ya da kooperatif üreticilerden fıstık teslim alıyor.” (slayt 24)

**Olası yorumlar:** (a) Sistem tek bir işletme (firma ya da kooperatif) içindir · (b) Sistem birden çok firma/kooperatif tarafından kullanılır (çok kiracılı) · (c) Kooperatif ortağı olan ve olmayan üreticiye farklı kurallar uygulanır

**Bir LLM'in sessizce yapacağı varsayım:** Tek bir firma varsayar ve kooperatif ortaklığının etkisini yok sayar.

**Müşteriye soracağımız soru:** Sistemi kim kullanacak: tek bir firma mı, bir kooperatif mi, ikisi birden mi? Kooperatif ortağına ortak olmayana göre farklı fiyat, avans ya da kesinti uygulanıyor mu?

## 10. B-01 · Üretici kaydı · *Eksiklik*

**Cümle:** “Üreticiler sisteme kaydedilir.”

**Olası yorumlar:** (a) Üretici = gerçek kişi; TCKN tekildir · (b) Kayıt bahçe/parsel bazındadır; aynı kişinin birden çok kaydı olabilir · (c) Kooperatif ya da şirket (tüzel kişi) de üretici olabilir

**Bir LLM'in sessizce yapacağı varsayım:** Ad-soyad ile kayıt açar, TCKN'yi zorunlu tutmaz ve tekilliğini denetlemez; aynı kişi iki kez kaydedilebilir.

**Müşteriye soracağımız soru:** Ahmet Bey'in Kurtalan ve Baykan'da iki ayrı bahçesi var ve ürünü ayrı ayrı getiriyor. Ödeme tek kişiye mi, bahçe bazında mı yapılmalı? Aynı TCKN ile ikinci kayıt açılmak istenirse ne olmalı?

## 11. B-03 · Günlük fiyat · *Sözcüksel*

**Cümle:** “Fiyat günlük belirlenir.”

**Olası yorumlar:** (a) Gün = İstanbul saatiyle takvim günü (00:00–23:59) · (b) Gün = iş günü/vardiya (ör. 06:00–ertesi gün 06:00) · (c) Gün = sunucunun (UTC) günü

**Bir LLM'in sessizce yapacağı varsayım:** Sunucunun yerel saatini ya da UTC'yi kullanır; gece yarısı civarındaki teslimat yanlış güne düşer.

**Müşteriye soracağımız soru:** Hasatta kantar gece de çalışıyor. 23:50'de tartılan, 00:10'da kalitesi girilen teslimat hangi günün fiyatıyla ödenir ve hangi günün raporuna girer?

## 12. B-05 · Günlük fiyat · *Eksiklik*

**Cümle:** “Her gün fiyat girilir.”

**Olası yorumlar:** (a) Fiyat yoksa önceki günün fiyatı kullanılır · (b) Teslimat fiyat girilene kadar bekletilir · (c) Fiyat yoksa alım yapılmaz

**Bir LLM'in sessizce yapacağı varsayım:** Son bilinen fiyatı (dünkü) sessizce kullanır.

**Müşteriye soracağımız soru:** Yönetici sabah fiyatı girmeyi unuttu; 07:00–08:00 arasında 10 araç tartıldı. Bu teslimatlara hangi fiyat uygulanmalı? Fiyat 08:00'de girilirse 07:00'deki teslimat bu fiyatı mı alır?

## 13. B-07 · Kantar tartımı · *Eksiklik*

**Cümle:** “Net ağırlık brüt ile dara arasındaki farktır.”

**Olası yorumlar:** (a) Net = brüt − araç darası (çuvallar fıstık gibi ödenir) · (b) Net = brüt − araç darası − çuval darası (çuval başına sabit kg) · (c) Çuvallar ayrıca tartılır

**Bir LLM'in sessizce yapacağı varsayım:** Yalnızca araç darasını düşer; çuval ağırlığı fıstık parası olarak ödenir.

**Müşteriye soracağımız soru:** 60 çuvalla gelen bir kamyonda çuvalların ağırlığı fıstık parası olarak mı ödeniyor? Çuval başına kaç kg düşülmeli, dökme gelen araçta ne olur?

## 14. B-08 · Kantar tartımı · *Eksiklik*

**Cümle:** “Kantar görevlisi tartım bilgisini girer.”

**Olası yorumlar:** (a) Görevli hatalı değeri düzenleyebilir · (b) Hatalı fiş iptal edilir, yenisi açılır · (c) Düzeltme yalnızca yönetici onayıyla yapılır

**Bir LLM'in sessizce yapacağı varsayım:** Tartım kaydına PUT/UPDATE ile düzenleme izni verir; eski değer ve kimin değiştirdiği kaybolur.

**Müşteriye soracağımız soru:** Görevli 12.500 kg yerine 1.250 kg yazdı ve ertesi gün fark edildi. Kim, nasıl düzeltir? Eski değer görünür kalmalı mı?

## 15. B-12 · Kalite sınıflandırması · *Kapsam*

**Cümle:** “Kalite kontrol yapılır.”

**Olası yorumlar:** (a) Her teslimattan ayrı numune alınır · (b) Üreticinin günlük toplamından tek numune alınır · (c) Üretici beyanı esas alınır

**Bir LLM'in sessizce yapacağı varsayım:** Teslimata tek bir “kalite” alanı ekler; kimin ölçtüğünü ve neyin ölçüldüğünü belirlemez.

**Müşteriye soracağımız soru:** Kalite ölçümü her araç için mi yapılıyor? Ölçümü kim yapıyor, hangi değerler ölçülüyor, sonucu üretici görebiliyor mu?

---

Toplam: 15 belirsizlik × 1 p + 15 LLM varsayımı × 0,5 p (ödev 10 belirsizlik istiyor; fazlası müşteri saati hazırlığıdır).
