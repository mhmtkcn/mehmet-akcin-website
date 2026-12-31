---
title: "Kuantum sonrası kriptografi takvimi öne çekildi. İnternet 2027'de ne yapmalı?"
author: Mehmet Akcin
language: tr
published: 2026-12-31
updated: 2026-12-31
canonical: https://mehmet.akcin.net/tr/blog/kuantum-sonrasi-kriptografi-2027-nist-takvimi/
---

# Kuantum sonrası kriptografi takvimi öne çekildi. İnternet 2027'de ne yapmalı?

NIST'in yeni takvimi, ağlara etkisi ve uygulanabilir 30 günlük geçiş planı.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-31

Dün, ABD'nin beş devlet kurumu internet güvenliği konusundaki tartışmanın yönünü değiştirdi. Bildiğimiz geçiş takvimi öne çekildi. Daha da önemlisi, uyarı artık yalnızca güçlü kuantum bilgisayarların ortaya çıkmasını beklemekle ilgili değil.

30 Aralık 2026'da ODNI, ONCD, NSA, CISA ve NIST, daha hızlı değiştirilmesi gereken klasik açık anahtar algoritmalarını belirleyen [ortak bir açıklama](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/) yayımladı. NIST aynı gün [yeni geçiş takvimini](https://csrc.nist.gov/projects/crypto-transitions/timelines) duyurdu. Ağ, bulut, finans ve kritik altyapı işletmecilerinin bu gelişmeyi yakından takip etmesi gerekiyor.

## Tam olarak ne değişti?

ABD hükümeti, ülkedeki ileri yapay zekâ laboratuvarlarından çıkan matematiksel bulguların bazı klasik açık anahtar algoritmaları için yeni riskler ortaya koyduğunu söylüyor. Açıklama, bu kriptanaliz sonuçlarının ayrıntılarını yayımlamıyor veya bugün her HTTPS bağlantısının çözülebildiğini kanıtlamıyor. Bildiğimiz gerçeklerle tahminleri birbirine karıştırmamalıyız.

- **Hemen:** DSA, kullanımı önerilmeyen Diffie–Hellman grupları (IKE 22, 23 ve 24 dahil) ve eşleme tabanlı kriptografi için önlem alınmalı. P-256 ve Ed25519 gibi küçük eliptik eğriler artık NIST tarafından önerilmiyor.
- **1 Ocak 2028:** bu eğrilerin yeni, bağımsız koruma amacıyla kullanımına NIST takvimine göre izin verilmeyecek. Eski imzaları doğrulama ve önceki anahtarları yeniden hesaplama gibi sınırlı istisnalar sürecek.
- **1 Ocak 2029:** RSA ve P-384/P-521 gibi kapsamdaki diğer klasik algoritmaların kullanımı artık önerilmeyecek.
- **1 Ocak 2033:** kapsamdaki kuantum saldırılarına açık klasik açık anahtar algoritmalarının genel olarak kullanım dışı bırakılması planlanıyor.

Bu tarihler, önceki NIST IR 8547 takviminin yerine geçiyor. Her özel şirket için otomatik olarak bağlayıcı yasal tarihler ya da kriptografinin ne zaman kırılacağına ilişkin tahminler değil. NIST'in belirlediği şartlar altında onaylı bir ML-KEM hibrit anahtar oluşturma yöntemi klasik bir bileşen içerebilir. Bunu tek başına klasik anahtar değişimiyle karıştırmamak gerekiyor.

## Tarayıcım, e-postam ve verilerim bundan nasıl etkilenir?

İki insanın gizli bir konuşma yapmak istediğini düşünün. Önce mesajlarını şifrelemek için ortak bir sır oluşturmaları, sonra karşılarındaki kişinin kim olduğunu doğrulamaları gerekir. Bunlar farklı kriptografik görevlerdir: anahtar oluşturma ve kimlik doğrulama. HTTPS bağlantısı kuantuma dayanıklı anahtar değişimi kullanırken sitenin sertifikası hâlâ RSA veya eliptik eğri imzalarına dayanabilir.

Klasik açık anahtar algoritmaları yeterince güçlü bir kuantum bilgisayara karşı savunmasızdır. Ayrıca bugün kaydedilen şifreli trafik yıllar sonra çözülebilir. Bu özellikle uzun süre gizli kalması gereken sağlık kayıtları, finansal veriler, devlet belgeleri ve fikrî mülkiyet için önemlidir. Ancak açıklama bu saldırıların bugün gerçekleştiğinin kanıtı değil. AES'in geçerliliğini yitirdiği anlamına da gelmiyor; NIST AES'i hâlâ kabul edilebilir olarak listeliyor.

## Yerine hangi teknolojileri kullanabiliriz?

NIST anahtar oluşturmak için ML-KEM (FIPS 203), dijital imzalar için ML-DSA (FIPS 204) ve SLH-DSA (FIPS 205) standartlarını yayımladı. Pek çok HTTPS hizmetinde ilk pratik adım, X25519MLKEM768 gibi uyumlu bir hibrit anahtar değişimiyle TLS 1.3 kullanmak olabilir. Kendi kriptografimizi icat etmek yerine standartlaştırılmış, bakımı sürdürülen uygulamaları kullanalım. Geçici olarak hâlâ onaylı bir klasik algoritmaya geçmek riskleri azaltabilir; kalıcı kuantum sonrası çözüm değildir.

## İnternet altyapısı işletenler neden ilgilenmeli?

Bu, internetin tamamını değiştirme değil, güven altyapısını dönüştürme meselesi. Yönetim amaçlı SSH, VPN, HTTPS API'leri, kurum içi PKI, e-posta ağ geçitleri, DNSSEC, yönlendirme güvenliği imzaları ve imzalı yazılım ile cihaz güncellemeleri incelenmeli. Operatörün sonlandırdığı veya doğruladığı bağlantılarla müşterinin kendi şifrelediği trafiği ayrı değerlendirmek gerekiyor.

Bazı sistemlerde geçiş, üreticilere, sertifika otoritelerine, karşı uçlara ve protokol standartlarına bağlı. Her şeyi aynı anda değiştirmek kesintilere yol açabilir. Gerçek istemcilerle test yapın; başarısız bağlantıları, işlemci kullanımını ve gecikmeyi izleyin, geri dönüş planı hazırlayın. Kuantum etiketiyle satılan donanımlara bütçe ayırmadan önce mevcut yazılım ve protokollerin neleri desteklediğini öğrenin.

## Kuantum laboratuvarı gerektirmeyen 30 günlük plan

- **Envanter:** hizmetleri, kütüphaneleri, sertifikaları, anahtarları, algoritmaları, sorumluları ve bağımlılıkları listeleyin; kurum içi sistemleri unutmayın. Verilerin kaç yıl gizli kalması gerektiğini belirleyin.
- **Öncelik:** en acil algoritmaları düzeltin; ardından önerilmeyen küçük eğrileri, güven köklerini ve internete açık kritik sistemleri inceleyin. Tespitleri gerçek yapılandırmalarla doğrulayın.
- **Tedarikçiler:** hangi sürümlerin PQC desteklediğini, sertifika uyumluluğunu, maliyeti ve geçiş tarihlerini sorun.
- **Pilot:** uyumlu hibrit anahtar değişimini deneyin, sertifika ve imza geçişini ayrı değerlendirin. Eski istemcileri, mobil cihazları, e-posta teslimini ve geri dönüşü test edin.
- **Ölçüm:** her bulguya bir sorumlu ve hedef tarih atayın. Kontrolleri tekrarlayın ve doğrulanamayan noktaları kaydedin.

## Ücretsiz bir başlangıç noktası: PQ Ready

Bu konuyu ölçülebilir hâle getirmek için açık kaynaklı [PQ Ready](https://pq.akcin.net/?lang=tr) projesini geliştirdim. Bir alan adı girerek web, DNS ve e-posta hizmetlerinin dışarıdan gözlemlenebilir durumunu kontrol edebilirsiniz; diğer hizmetler için isteğe bağlı testler de var. Anahtar değişimini, sertifika bulgularını, önerilen adımları ve kriptografik envanteri gösteriyor. [Kaynak kodu](https://github.com/mhmtkcn/pq) herkese açık.

Yeni takvim, aracın sonraki son tarih ve algoritma uyarısı güncellemesinin temelini oluşturuyor. İyi bir puan sertifikasyon değildir: araç kurum içi VPN ayarlarını, yük dengeleyicinin arkasındaki tüm sunucuları, olası tüm bağlantıları veya güven altyapınızın tamamını göremez. Başarısız bir test, her zaman güvenlik açığı değil, kanıt eksikliği anlamına da gelebilir.

## 2027 için mesajım

Kriptografik çeviklik ürün geliştirme ve satın alma süreçlerinde bir gereklilik olmalı. Donanım değiştirmeden, müşteri uygulamalarını bozmadan ve yıllar süren yeniden tasarımlara ihtiyaç duymadan algoritmaları değiştirebiliyor muyuz? Yöneticilere tavsiyem, kuantum sunumları değil, somut kanıt ve sorumlu kişiler istemeleri.

Bugün envanteri çıkarın, acil riskleri azaltın, uyumlu standartları deneyin ve adım adım ilerleyin. İnternet daha önce de temel teknolojilerini değiştirdi. Burada doğru yaklaşım panik değil, disiplinli mühendisliktir.

**Kendi alan adınızla başlayın:** [pq.akcin.net](https://pq.akcin.net/?lang=tr).

## Kaynaklar

1. [NSA · USG follow-up joint statement · 30 December 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/)
2. [NIST · Accelerating cryptographic algorithm transition timelines](https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition)
3. [NIST · Cryptographic algorithm transition schedule](https://csrc.nist.gov/projects/crypto-transitions/timelines)
4. [NIST · PQC standards](https://csrc.nist.gov/News/2024/postquantum-cryptography-fips-approved)
5. [PQ Ready · Open source](https://github.com/mhmtkcn/pq)
