---
title: "NSA: Kuantum Sonrası Kriptografiye Geçişin Vakti Geldi. Ben Olsam İşe Buradan Başlardım."
author: Mehmet Akcin
language: tr
published: 2026-12-03
updated: 2026-12-12
canonical: https://mehmet.akcin.net/tr/blog/nsa-kuantum-sonrasi-kriptografi-ilk-adimlar/
---

# NSA: Kuantum Sonrası Kriptografiye Geçişin Vakti Geldi. Ben Olsam İşe Buradan Başlardım.

Altı acil adım sade bir dille, bu hafta gerçekte neyin değiştiği ve ağ, bulut ve güvenlik ekipleri için 30 günlük bir plan.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-03

## Yönetici özeti

- **Ne oldu.** 2 Aralık’ta NSA, ulusal güvenlik sistemlerinden sorumlu kurumlardan kuantum sonrası kriptografiye geçişi hızlandırmalarını istedi; dünyanın en büyük sekiz teknoloji şirketi de herkesin aynısını yapması gerektiğini söyledi.

- **Ne anlama geliyor.** Pratik bir kırılmaya dair kamuya açık bir kanıt yok. Risk, bugün kaydedilip ileride çözülecek veriler ve bugün satın alınıp güncellenemeyecek donanımlar.

- **Önerim.** Daha fazla ayrıntı beklemeyin. Bu ay başlayın: tek bir sorumlu belirleyin, internete açık olan her şeyin envanterini çıkarın, yazılımınızın zaten desteklediği her yerde TLS 1.3’ü hibrit anahtar değişimiyle açın ve her yeni satın alma siparişine kuantum sonrası gereksinimler koyun.

- **EdgeUno’da ne yapıyorum.** Bu hafta geçiş için bütçesi ve benim desteğimle tek bir sorumlu atıyorum. Bu ekip 30 gün içinde kendi hazırladığı, tarihli bir planı bana getirecek. Ocak ayından itibaren, tedarikçiden yazılı bir kuantum sonrası yol haritası almadan hiçbir ağ ya da güvenlik ekipmanı satın almıyoruz. Planımızı da isteyen müşterilerimizle paylaşacağız.

NSA *Immediate Actions to Push Toward Post-Quantum* belgesini yayımlayınca X’teki akışım ikiye bölündü. Yarısına göre şifreleme kırılmıştı. Diğer yarısına göre ortada yeni bir şey yoktu. İkisi de tam olarak doğru değil; asıl yapılması gereken iş ikisinin ortasında bir yerde.

## Bu konuya neden önem veriyorum

2006–2013 yılları arasında ICANN’de çalıştım. İnternetin 13 kök sunucusundan biri olan L-root’u işleten ekibin bir parçasıydım; L-root, Ocak 2010’da DNSSEC verisi sunan ilk kök sunucu oldu. DNS kök bölgesini imzalayan özgün tasarım ekibindeydim; kök anahtar imzalama anahtarının (KSK) sahibi ICANN’di. Aynı zamanda ICANN’in KSK operasyonlarındaki Tören Yöneticisiydim. Bu, anahtar törenini yöneten kişidir: kök anahtarla ilgili her adım, topluluğun Kripto Görevlileri ve denetçiler önünde, Tören Yöneticisinin yönlendirmesiyle atılır. ICANN, kökün imzalanmasını DNS’in son yirmi yıldaki en büyük yapısal iyileştirmesi olarak tanımladı. O proje bana unutmadığım bir ders verdi. İnternette kriptografiyi değiştirmek nadiren bir matematik sorunudur. Matematik bizden çok önce hazırdı. Yıllar süren kısım, eski kriptografinin yaşadığı her yeri bulmak, üreticilerin teslim etmesini sağlamak ve kimsenin güncelleyemediği cihazlarla uğraşmaktır. Kök anahtar değişimi bunu bir kez daha kanıtladı: Ekim 2017 için planlandı, ertelendi ve Ekim 2018’de tamamlandı.

Bu uyarı da tam olarak bununla ilgili. Kısa bir belge ve büyük kısmı envanter, tedarikçiler ve güncellenemeyen eski sistemler hakkında.

## Gerçekte ne oldu, abartısız

- **22 Haziran.** 14412 sayılı Başkanlık Kararnamesi, ABD federal sistemleri için tarihler belirledi: en hassas sistemlerde kuantum sonrası anahtar oluşturma 2030 sonuna, kuantum sonrası dijital imzalar 2031 sonuna kadar.

- **Ağustos.** IETF, TLS 1.3’te hibrit kuantum sonrası anahtar uzlaşması standardı olan RFC 10024’ü yayımladı.

- **30 Kasım.** Bir yapay zekâ araştırma ekibi, ML-KEM ve ML-DSA’nın altında yatan matematik olan kafes (lattice) kriptografisi üzerine dört araştırma makalesi yayımladı. Ana sonuç, belirli kafes problemleri için yeni bir kuantum algoritması. Şirket ve bağımsız kriptografi uzmanları, bunun bugünkü sistemler üzerinde pratik bir etkisi olmadığını söyledi. Bir uzman, saldırının galaksi büyüklüğünde bir bilgisayar gerektireceğini hesapladı. Her iki algoritma da önerilmeye devam ediyor.

- **2 Aralık.** NSA, ulusal güvenlik sistemlerinden sorumlu kurumlardan geçişi hızlandırmalarını istedi ve öncü yapay zekâ şirketlerinin, kullanımdaki bazı kriptografik sistemleri etkileyen son keşiflerine atıfta bulundu. Ayrıntıları yayımlamadı. Hükümetin ortak açıklaması, son gelişmelerin "acil ve yaygın bir tehdit oluşturmadığını" söyledi ve yapay zekâ ilerledikçe bunun değişebileceği uyarısında bulundu.

- **Yine 2 Aralık.** Amazon, Apple, Google, Microsoft ve Oracle bu yönlendirmeyi kamuoyu önünde destekledi.

Yani yeni bir algoritma yok, yeni bir son tarih yok ve pratik bir kırılmaya dair kamuya açık bir kanıt yok. Değişen şey ton. Mesaj "planlayın"dan "yapın"a döndü. O brifinglerin dışında kimse tam olarak neyin açıklandığını bilmiyor. Kriptografi mühendisi Filippo Valsorda’ya göre uyarı, yaygın 256 bit eliptik eğrilerin (P-256, X25519, Ed25519) sanıldığından çok daha zayıf olabileceğine, belki de bunun için kuantum bilgisayar bile gerekmediğine işaret ediyor. NSA bunu doğrulamadı ve başka kriptografi uzmanları buna karşı çıkıyor: NSA kendi sistemleri için yaklaşık on yıldır P-384 şartı arıyor, dolayısıyla 256 bit eğrilerin listede olmaması yeni bir şey değil. Tahmin yürütmeyeceğim. Harekete geçmek için bunu bilmenize gerek yok.

## Neden şimdi harekete geçmeli

- **Şimdi topla, sonra çöz.** Herhangi biri şifreli trafiğinizi bugün kaydedip bekleyebilir. Verilerinizin on yıl boyunca gizli kalması gerekiyorsa, saat çoktan işlemeye başladı.

- **Donanım uzun yaşar.** 2027’de aldığınız bir yönlendirici, güvenlik duvarı ya da HSM 2034’te hâlâ rafta olacak. Kuantum sonrası kriptografiyi desteklemiyorsa, bir sorun satın almışsınız demektir.

- **Yapay zekâ kriptanaliz araştırmalarını hızlandırıyor.** Bu haftaki kafes makaleleri yapay zekâ desteğiyle hazırlandı. Yeni saldırılar artık kimsenin öngördüğünden daha hızlı bulunabilir.

## Altı adım, sade bir dille

- **Kriptografiyi nerede kullandığınızın envanterini çıkarın.** TLS, IPsec, SSH, sertifikalar, kod imzalama, Wi-Fi, kimlik. Her sistem için ürünü, yama seviyesini, sorumluyu ve algoritmayı yazın. Listeleyemediğiniz şeyi düzeltemezsiniz.

- **TLS’i 1.3 sürümüne taşıyın.** Ürünün sunduğu yerlerde kuantum sonrası ayarları açın. Hibrite ihtiyacınız varsa RFC 10024’ü izleyin. Zayıf eğrileri ve eski Diffie-Hellman gruplarını kaldırın. Bir sunucu 1.3’ü desteklemiyorsa TLS 1.2’yi sıkılaştırın ve bunu kayda geçirin.

- **Kuantum sonrası sertifika otoriteleri ve güven kökleri edinin.** PKI’nizi başkası işletiyorsa, size bir tarih vermesini isteyin.

- **Sertifikaları yenileyin ve yazılımları yeniden imzalayın.** Kullanımdan kaldırılan algoritmalara bağlı olanları yeniden çıkarın, firmware ve güncelleme paketlerini yeniden imzalayın ve her sertifikanın hangi ekibe ait olduğunu yazın.

- **Yazılım ve firmware’i güncelleyin.** Kuantum sonrası desteğin önemli bir kısmı üreticilerin sürümlerinde zaten var, ama kapalı. Test edin, güncelleyin, sonra eski varsayılanları kaldırın. Güncelleme yoksa tedarikçiye yazılı olarak sorun.

- **Güncellenemeyenleri ayıklayın.** Onları yalıtın, segmentlere ayırın, zayıf kriptografi için canlı trafiği izleyin ve bir değiştirme tarihi koyun.

## Ben önce ne yapardım

**İmzalardan önce anahtar değişimi.** Kaydedilen trafik ileride çözülebilir. Bir imzayı ise geriye dönük olarak sahteleyemezsiniz. Bu yüzden önce internete açık her şeyde anahtar değişimini düzeltin, imzaları ve sertifikaları ikinci aşamaya planlayın. Federal tarihler de aynı sırayı izliyor. Bir istisna: şimdi satın aldığınız donanımda önce imzaları ve güven köklerini kontrol edin, çünkü ürün teslim edildikten sonra bunları düzeltemezsiniz.

**Mümkün olan her yerde hibrit kullanın.** Hibrit yöntem, klasik bir eliptik eğri değişimini ML-KEM ile birleştirir ve ikisinden biri dayandığı sürece güvenli kalır. Bu haftaki kafes araştırmasından sonra bu güvence bana mantıklı görünüyor. 256 bit eğrilerin zayıf çıkması durumunda daha da önemli hâle gelir: ML-KEM bağlantıyı korumaya devam eder. Yalnızca 256 bit bir eğriye dayanan anahtar değişiminden kaçının. RFC 10024 üç seçenek tanımlıyor ve en yaygın kullanılanı X25519MLKEM768. Bir uyarı: ABD ulusal güvenlik sistemleri, kendine özgü ve daha katı kuralları olan CNSA 2.0’ı izliyor. O pazara satış yapıyorsanız, seçim yapmadan önce NSA’nın sık sorulan sorularını okuyun.

**Satın alma siparişini düzeltin.** İmzalamadan önce her tedarikçiden yazılı bir kuantum sonrası yol haritası isteyin. Avustralya’nın ACSC’si, CISA ve NSA tedarikçilere sorulacak soruların bir listesini yayımladı. Onu kullanın.

**İnternetin tesisatı konusunda dürüst olalım.** RPKI hâlâ RSA imzalarına, DNSSEC ise RSA ve eliptik eğri imzalarına dayanıyor. Kuantum sonrası imzalar çok daha büyük; bu, DNS için gerçek bir sorun ve standart çalışmaları hâlâ sürüyor. Bugün kimse size "kuantuma dayanıklı yönlendirme" satmamalı. Takip edin. Bitmiş gibi davranmayın.

**Çeviklik için tasarlayın.** Bu hafta, önerilen algoritmaların yeniden değişebileceğini gösterdi. İyi tasarımda algoritma değiştirmek, ekipman yenilemek değil, bir yapılandırma ayarını değiştirmektir.

## Latin Amerika için ne anlama geliyor

Uyarı, ABD ulusal güvenlik sistemleri için yazıldı. São Paulo’da bir banka, Bogotá’da bir internet servis sağlayıcısı ya da Mexico City’de bir bulut platformu işletiyorsanız sizi bağlamıyor. Yine de kullanın. Elinizdeki en iyi ücretsiz kontrol listesi bu ve ABD’ye satış yapan müşterileriniz size anketler göndermeye başlayacak.

Büyük bulutlar ve CDN’ler önde. Bölgemizdeki asıl açık ara katmanda: siteden siteye VPN’ler, eski güvenlik duvarları, yük dengeleyiciler ve yıllardır kimsenin dokunmadığı yönetim arayüzleri. Ben ilk oraya bakardım.

## 30 günlük plan

- **1. hafta.** Geçiş için tek bir sorumlu belirleyin. Bir komite değil, tek bir kişi.

- **1. ve 2. haftalar.** İnternete açık her şeyin envanterini çıkarın. İç sistemler sonra gelir.

- **2. ve 3. haftalar.** Mevcut yazılımınızın zaten desteklediği her yerde TLS 1.3’ü ve hibrit anahtar değişimini açın.

- **3. hafta.** Tedarikçi sorularını ilk on tedarikçinize gönderin ve yeni satın alma siparişlerine kuantum sonrası maddeler ekleyin.

- **4. hafta.** Güncellenemeyen sistemlerin listesini, yalıtım adımları ve değiştirme tarihleriyle birlikte yayımlayın. Her ay yönetimle birlikte gözden geçirin.

## Sık sorulan sorular

**Kuantum sonrası kriptografi nedir?** Kuantum bilgisayarların saldırılarına dayanacak şekilde tasarlanmış şifreleme ve imza algoritmaları. NIST’in ana standartları, anahtar değişimi için ML-KEM ve imzalar için ML-DSA.

**CNSA 2.0 nedir?** NSA’nın ABD ulusal güvenlik sistemleri için onayladığı algoritmaların listesi. Bu sistemler için yapılan yeni alımların 2027’den itibaren bunu desteklemesi gerekiyor.

**Bu ABD dışında da geçerli mi?** Hukuken hayır. Pratikte aynı adımlar her kurumu korur ve Birleşik Krallık’ın NCSC’si, uyarının geçişi ölçülü bir hızla da olsa hızlandırma ihtiyacını pekiştirdiğini söyledi.

*Siz de bu geçişin içindeyseniz, sizi neyin yavaşlattığını bana anlatın. Gelen her yanıtı okuyorum.*

## Kaynaklar

1. [NSA, Immediate Actions to Push Toward Post-Quantum (PP-26-4956)](https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF)
2. [ONCD, NSA, CISA joint statement, December 2, 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/)
3. [NSA press release, December 2, 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)
4. [ICANN, DNSSEC deployment in the root zone begins, January 27, 2010](https://www.icann.org/en/announcements/details/dnssec-deployment-in-root-zone-of-dns-begins-at-icann-27-1-2010-en)
5. [VentureBeat, December 3, 2026 (Valsorda reading of the advisory)](https://venturebeat.com/security/nsa-cites-ai-discoveries-in-encryption-warning-as-a-cryptographer-says-the-threat-may-not-require-quantum-computers)
6. [CSO Online, December 3, 2026 (Valsorda on P-256, X25519, Ed25519)](https://www.csoonline.com/article/4256210/nsa-urges-immediate-post-quantum-shift-after-ai-labs-report-cryptography-breakthroughs.html)
7. [IETF RFC 10024, hybrid key agreement for TLS 1.3](https://www.rfc-editor.org/rfc/rfc10024)
8. [Executive Order 14412](https://www.presidency.ucsb.edu/documents/executive-order-14412-securing-the-nation-against-advanced-cryptographic-attacks)
9. [ASD ACSC, CISA, NSA: Post-quantum questions to ask your vendors](https://www.cyber.gov.au/publication/post-quantum-questions-to-ask-your-vendors)
