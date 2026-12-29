---
title: "DNS kök anahtarını ürettiğimiz gün"
author: Mehmet Akcin
language: tr
published: 2026-12-12
updated: 2026-12-29
canonical: https://mehmet.akcin.net/tr/blog/dns-kok-anahtarini-urettigimiz-gun/
---

# DNS kök anahtarını ürettiğimiz gün

Kayıtlarda sekiz saniye, elimizde 35 sayfalık bir yönerge. İlk kök anahtarı töreninde ne yaptım, bugün mühendis ve CEO olarak o günden ne öğrendim?

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-12

16 Haziran 2010’dan kalan [işlem kaydında](https://data.iana.org/ksk-ceremony/1/kskgen-20100616-211906.log) iki satıra bakmanızı istiyorum. Makine saat `21:19:16 UTC`’de anahtar çiftini üretmeye başladı. `21:19:24`’te işlemin tamamlandığını bildirdi.

Sekiz saniye. O gün adım adım izlediğimiz [tören metni](https://data.iana.org/ksk-ceremony/1/ceremony1-script.pdf) ise 35 sayfa.

O gün Virginia eyaletinin Culpeper kentindeydim. İlk sayfada adımın yanında iki harf göreceksiniz. **CA**, yani Ceremony Administrator. ICANN’in DNS kök bölgesinde kullanılacak ilk anahtar imzalama anahtarını (KSK) ürettiğimiz töreni ben yönettim.

Culpeper, Virginia, 16 Haziran 2010. Ön masada, kırmızı gömlek ve siyah kravatlı olan benim.

## O odaya nasıl geldim?

2006’da ICANN’e katıldığımda internetin 13 kök DNS sunucusundan biri olan L-root tek bir noktadan hizmet veriyordu. L-root’u ilk kez anycast’e geçiren ekipteydim. [Los Angeles ve Miami](https://archive.icann.org/en/meetings/losangeles2007/files/losangeles/presentation-ccnso-iana-updates-davies-30oct07.pdf#page=13) ile başladık. Aynı IP adresine gelen sorguları iki farklı şehirden yanıtlayabiliyorduk. Biri devre dışı kalırsa trafik diğerine yönlenebiliyordu.

Mart 2013’te [Joe Abley 143 noktada 273 düğüm olduğunu yazdı](https://datatracker.ietf.org/doc/html/draft-jabley-dnsop-anycast-mapping-00#section-3). O yıl ICANN’den ayrıldım.

Anycast yanıtın size ulaşmasını kolaylaştırdı. DNSSEC ise başka bir soruya çözüm arıyordu. Aldığınız yanıtın gerçekten yetkili kaynaktan geldiğini nasıl doğrulayacaktınız?

## Culpeper’daki görevim

[Kök DNSSEC sistemini tasarlayan ilk ekipte](https://archive.icann.org/en/meetings/nairobi2010/bitcache/Signing%20the%20Root%20-%20Kim%20Davies%2C%20IANA-vid%3D9503%26disposition%3Dattachment%26op%3Ddownload.pdf#page=49) yer aldım. ICANN ile VeriSign, ABD Ticaret Bakanlığına bağlı NTIA’nın desteğiyle tasarım üzerinde birlikte çalıştı. 16 Haziran’da tören yöneticisi olarak ilk KSK’yı üreten işlemleri ben yürüttüm. Anahtarın muhafazasından ICANN sorumluydu. Kripto görevlileri, tanıklar ve denetçiler yapılan işlemleri izliyordu.

KSK, kök bölgenin açık anahtar kümesini imzalar. Bölgedeki verileri başka anahtarlar imzalar. DNS çözümleyicisi, güvendiği kök anahtarından başlayarak imzaları ve yetki devri kayıtlarını takip eder. Böylece imzalı bir alan adına kadar uzanan zinciri doğrulayabilir.

İlk sayfadaki diğer isimler bu yüzden önemli. Kimin hangi görevi üstlendiğini görebilir, [töreni üç ayrı kameradan izleyebilir](https://www.iana.org/dnssec/ceremonies/1) ve her adımı metinle karşılaştırabilirsiniz. Aradan 16 yıl geçti. Yaptığım işi hâlâ denetleyebilirsiniz.

Üç gün sonra [Webrazzi’ye Türkçe bir röportaj verdim](https://webrazzi.com/2010/06/19/icann-turk-muhendis-ile-dnssec-ve-web-guvenligi-hakkinda-konustuk/). 12 Temmuz’da Kaliforniya’nın [El Segundo kentindeki ikinci töreni](https://www.iana.org/dnssec/ceremonies/2) yönettim. 15 Temmuz’da [kök güven çıpası yayımlandı](https://www.iana.org/archive/root-dnssec-launch/launch-status-updates).

## DNS’ten içerik dağıtımına

Microsoft’ta DNS ekibinin sunucuyu IETF standartlarına daha uyumlu hale getirmesine yardımcı oldum. Sonra DNS’in adresi verdiği andan sonrasını merak ettim. Büyük bir dosyayı binlerce kilometre ötedeki birine nasıl ulaştırırsınız? Bu soru beni içerik dağıtım ağlarına, daha sonra da Yahoo’nun küresel ağına götürdü.

## Neden hâlâ kod yazıyorum?

Bugün EdgeUno’nun CEO’suyum. Buraya mühendislikten geldim. Akşamları ve hafta sonları hâlâ kod yazıyorum.

Örneğin, sunucumda yeni DNSSEC anahtarını görebiliyorum. Ama sizin çözümleyicinizin önbelleğinde hâlâ eski anahtar kümesi olabilir. Yalnızca yeni anahtarla imza atmaya başlarsam ne olur?

[Ferman için geliştirdiğim kontrol aracı](https://github.com/mhmtkcn/ferman-dns#automated-rollover-checks) bu soruyu değişiklik yayımlanmadan önce ele alıyor. Yeni bölge dosyasını mevcut dosya ve üst bölgenin DS kayıtlarıyla karşılaştırıyor. Operatörden [eski anahtarların önbellekte kalabileceği süreyi](https://www.rfc-editor.org/rfc/rfc7583.html) hesaplamak için gereken bilgileri istiyor. Anahtarı kaldırma kararı insana ait.

Şimdi ilk kayda dönüp `19036` sayısını arayın. Bu, o anahtarın etiketiydi. Culpeper’daki sekiz saniyeden birkaç hafta sonra dünyanın dört bir yanındaki DNS operatörleri anahtarımızı bu numaradan tanıyabiliyordu.

## Kaynaklar

1. [IANA · Root KSK Ceremony 1 · Recordings](https://www.iana.org/dnssec/ceremonies/1)
2. [ICANN · Ceremony 1 · PDF](https://data.iana.org/ksk-ceremony/1/ceremony1-script.pdf)
3. [IANA · kskgen · 2010-06-16](https://data.iana.org/ksk-ceremony/1/kskgen-20100616-211906.log)
4. [IANA · Root DNSSEC Launch Status Updates](https://www.iana.org/archive/root-dnssec-launch/launch-status-updates)
5. [IANA · Root KSK Ceremony 2](https://www.iana.org/dnssec/ceremonies/2)
6. [Webrazzi · Mehmet Akcin · 19.06.2010](https://webrazzi.com/2010/06/19/icann-turk-muhendis-ile-dnssec-ve-web-guvenligi-hakkinda-konustuk/)
7. [ICANN · Update on IANA · 2007, p. 13](https://archive.icann.org/en/meetings/losangeles2007/files/losangeles/presentation-ccnso-iana-updates-davies-30oct07.pdf#page=13)
8. [J. Abley · L-Root Anycast Node Identification · March 2013](https://datatracker.ietf.org/doc/html/draft-jabley-dnsop-anycast-mapping-00#section-3)
9. [Ferman · DNSSEC](https://github.com/mhmtkcn/ferman-dns#automated-rollover-checks)
10. [IETF · RFC 7583 · DNSSEC Key Rollover Timing Considerations](https://www.rfc-editor.org/rfc/rfc7583.html)
11. [ICANN 37 · Root DNSSEC Design Team · Nairobi, 2010, p. 49](https://archive.icann.org/en/meetings/nairobi2010/bitcache/Signing%20the%20Root%20-%20Kim%20Davies%2C%20IANA-vid%3D9503%26disposition%3Dattachment%26op%3Ddownload.pdf#page=49)
12. [RFC 7108 · L-Root Anycast Nodes](https://www.rfc-editor.org/rfc/rfc7108.html)
