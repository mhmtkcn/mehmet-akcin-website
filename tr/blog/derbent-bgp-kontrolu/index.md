---
title: "Derbent: Kanıtını Gösteren Bir BGP Check-up’ı"
author: Mehmet Akcin
language: tr
published: 2026-12-13
updated: 2026-12-13
canonical: https://mehmet.akcin.net/tr/blog/derbent-bgp-kontrolu/
---

# Derbent: Kanıtını Gösteren Bir BGP Check-up’ı

Bir ASN, IP adresi ya da prefix yazın; internetin onu nasıl yönlendirdiğini görün: kimin duyurduğunu, kime bağlandığını, ona hangi yollardan ulaşıldığını, kayıtların tutup tutmadığını ve RPKI’nin izin verip vermediğini. Her cevap kaynağıyla birlikte gelir.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-13

## Kısaca

- **Derbent ücretsiz bir BGP check-up aracı:** [bgp.akcin.net](https://bgp.akcin.net/). Bir ASN, IP adresi ya da prefix yazın; internetin onu nasıl yönlendirdiğini görün.

- **Puan değil, kanıt gösterir.** Her sayı RIPE NCC’nin Routing Information Service verisinden gelir ve yanında kaynağı ile alındığı zaman yazar. Bir kaynak cevap vermezse tahmin yürütmez, bunu açıkça söyler.

- **Kuantum sonrasına hazır.** Tarayıcınız onunla HTTP/2 ve HTTP/3 üzerinden, hibrit X25519 + ML-KEM-768 kullanan TLS 1.3 ile konuşur. Kendi aracım [PQ Ready](https://pq.akcin.net/) de onu “Hazır” olarak değerlendiriyor.

- **Her ağa aynı gözle bakar,** EdgeUno’nunki dahil. Kod, BSD lisansıyla açık kaynak.

Ağ işleten herkes her hafta aynı birkaç soruyu sorar. Yeni prefix’im her yerden görünüyor mu, yoksa sadece bazı yerlerden mi? Az önce oluşturduğum ROA duyuruyla gerçekten eşleşiyor mu? Bu ağın komşuları kimler? Yönlendirme kayıtları BGP’nin söylediğiyle aynı şeyi mi söylüyor? Bunların hepsini cevaplayacak veri herkese açık, ama birkaç farklı API’ye dağılmış durumda. Gece ikide ham JSON okumak da pek keyifli değil.

Derbent bu cevapları tek sayfada topluyor.

## Neden bu isim?

Osmanlı’da *derbent*, ana yollar üzerindeki korunan geçitlere verilen addı. Çevredeki köyler yolun güvenliğini sağlar, geçenleri gözler, karşılığında bazı vergilerden muaf tutulurdu. Her kervan mutlaka bir derbentten geçerdi. BGP rotaları da aynı türden bir yol: internetteki her şey onların üzerinden gider ve birinin, o yolu kimin kullandığına göz kulak olması gerekir.

## Neler gösteriyor?

- **Bir ağ (ASN) için:** sahibinin kim olduğu, dünyanın kaç IPv4 ve IPv6 prefix’ini gördüğü, RIPE’ın rota toplayıcılarından kaçının onu görebildiği, komşularından bir örneklemin grafiği ve duyurularının yönlendirme kayıtlarına (IRR) yazdıklarıyla tutup tutmadığı.

- **Bir IP adresi ya da prefix için:** duyurulup duyurulmadığı, hangi ağların onu kaynak olarak duyurduğu ve her kaynak için bir RPKI kontrolü: geçerli, geçersiz ya da bir ROA kapsamında değil.

- **Bir prefix için izlediği yollar:** Derbent, RIPE toplayıcılarının o prefix’e giderken gördüğü AS yollarından bir örneklem yükleyebilir; yolları gruplar ve her birinin kaç kez görüldüğüne göre sıralar. Böylece toplayıcılarla kaynak ağ arasında hangi ağların durduğunu görürsünüz. Sıralama BGP’nin duyurduğu sıradır; o ağlar arasındaki bir sözleşmeyi göstermez.

- **Hızlı kaynak kontrolü:** bir ASN ile bir prefix verin, RPKI’nin bu ikiliye izin verip vermediğini söylesin.

0.3 sürümü her raporu sekmelere ayırıyor: genel bakış, ilgili prefix’ler, yollar, yönlendirme güvenliği ve ham kanıtlar. Bir rapordaki herhangi bir ağa ya da prefix’e tıklayıp hemen onu sorgulayabilirsiniz. Son aramalarınız yalnızca kendi tarayıcınızda tutulur ve isterseniz silebilirsiniz. Sayfa Türkçe, İngilizce, İspanyolca ve Portekizce çalışıyor. Üzerindeki her şey JSON olarak da alınabiliyor, yani bir betikten de kullanabilirsiniz.

## Neyi iddia etmiyor?

Yönlendirme araçları tek bir “sağlık puanı” vermeyi sever. Derbent’in böyle bir puanı yok, çünkü dürüstçe hesaplamanın bir yolu yok. Onun yerine verinin ne anlama geldiği konusunda dikkatli davranıyor. RIS verisi canlı bir akış değil, bir anlık görüntü. İki ağın komşu olması kimin kime ödeme yaptığı hakkında bir şey söylemez. RPKI yolun tamamını değil, bir prefix’i kimin duyurmaya yetkili olduğunu kontrol eder. Bu yüzden Derbent hiçbir şeye “hijack” ya da “sızıntı” demez. Cevap vermeyen bir kaynak da asla sıfır olarak değil, “alınamadı” olarak gösterilir.

## Kuantum bilgisayarlara hazır mı?

Önemli olan yerde, evet. Tarayıcınızla Derbent arasındaki her şey, hem HTTP/2 hem HTTP/3’te, hibrit X25519 + ML-KEM-768 anahtar değişimi kullanan TLS 1.3 ile gidiyor. Eski TLS sürümleri kapalı. ML-KEM bilmeyen çok eski bir istemci yine de klasik X25519 ile bağlanabilir, ama güncel tarayıcıların hepsi hibrit olanı kullanır. PQ Ready ona 100 üzerinden 96 veriyor.

Henüz değil: elimde olmayan iki şey. Sertifika, her web sitesinde olduğu gibi hâlâ klasik bir algoritmayla imzalı, çünkü kamu sertifika otoriteleri tarayıcılar için henüz kuantum sonrası sertifika veremiyor. Derbent’ten RIPE sunucularına giden bağlantı da hâlâ klasik anahtar değişimi kullanıyor, çünkü RIPE henüz ML-KEM sunmuyor. Sundukları gün Derbent kendiliğinden ona geçecek. Zaten oradan aldığı her şey herkese açık yönlendirme verisi.

## Neler değişti?

- **Düzeltme, 13 Aralık 2026.** Çok büyük ağların raporu artık daha eksiksiz yükleniyor. Cloudflare gibi bir ağ için RIPEstat’e yapılan ilk sorgu 15 saniyeyi aşıp 5 MB’tan büyük bir cevap döndürebiliyor ve Derbent eskiden bu noktada vazgeçiyordu. Artık daha uzun bekliyor ve daha büyük cevapları kabul ediyor. RIPEstat yine de zamanında cevap vermezse rapor bunu açıkça söylüyor; bir dakika sonra yeniden denemek genellikle hızlı sonuç veriyor.

- **Site güncellemesi, 13 Aralık 2026.** Görünüm menüsü artık üst çubukta açıkça görünen bir gündüz/gece düğmesi: her tıklamada Otomatik, Gündüz ve Gece arasında geçiyor. Site artık arama motorlarına ve yapay zekâ asistanlarına ne olduğunu da anlatıyor: gerçek bir rapordan hazırlanmış paylaşım görseli, yapılandırılmış veri, [bgp.akcin.net/llms.txt](https://bgp.akcin.net/llms.txt) adresinde düz metin bir özet ve JavaScript çalışmayan tarayıcılar için kısa bir açıklama.

- **0.4, 13 Aralık 2026.** Daha hızlı. Sonuçlar artık en yavaş kaynağı beklemeden, her kaynak cevap verdikçe parça parça geliyor; bunu yeni akış uç noktası `/api/v1/diagnose-stream` sağlıyor. Aynı anda yapılan aynı sorgular RIPEstat’e tek bir istek olarak gidiyor, son cevaplar beş dakika önbellekte tutuluyor, sayfanın kendisi de daha küçük ve tarayıcınızda önbelleğe alınıyor. Çok büyük ağlarda ilk sorgu yine zaman alabilir, çünkü hızı RIPEstat’e bağlı.

- **0.3.1, 13 Aralık 2026.** Gündüz, gece ya da sistem görünümü; seçiminiz tarayıcınızda hatırlanır. Sayfa artık sürümünü, derlenme zamanını ve kod revizyonunu gösteriyor; aynı bilgi `/api/v1/version` adresinde de var. Geri bildirim formu, kendi e-posta uygulamanızda hazır bir e-posta açar; Derbent’in kendisi hiçbir şey göndermez ve saklamaz.

- **0.3, 12 Aralık 2026.** Raporlar sekmelere ayrıldı; herhangi bir ağa ya da prefix’e tıklayıp onu sorgulayabilirsiniz. Yeni `/api/v1/paths` ile bir prefix’in gözlemlenen AS yolları. İlgili prefix’ler, tek tek RPKI kontrolleri ve yalnızca tarayıcınızda tutulan son aramalar.

- **0.2, 12 Aralık 2026.** Yeni bir pano: öne çıkan sayılar, RIS görünürlük çubukları, kayıt tutarlılığı çubuğu, gözlemlenen komşuların grafiği ve filtrelenebilir prefix tablosu.

- **0.1, 12 Aralık 2026.** bgp.akcin.net’te ilk herkese açık sürüm: ağ, IP ve prefix raporları, RPKI kaynak kontrolü ve JSON API, dört dilde.

## Deneyin

[bgp.akcin.net](https://bgp.akcin.net/) adresini açıp kendi ASN’nizi yazın. Terminalden:

```
curl 'https://bgp.akcin.net/api/v1/diagnose?resource=AS13335'
curl 'https://bgp.akcin.net/api/v1/rpki?asn=AS13335&prefix=1.1.1.0/24'
curl 'https://bgp.akcin.net/api/v1/paths?resource=1.1.1.0/24'
curl 'https://bgp.akcin.net/api/v1/version'
```

Ya da kendi kopyanızı çalıştırın. Veritabanı gerektirmeyen, küçük tek bir Go programı:

```
git clone https://github.com/mhmtkcn/derbent
cd derbent && go run .
```

Derbent erken aşamada, ticari olmayan bir sürüm. Veriler RIPE NCC’ye ait ve onların kullanım koşullarına tabi. Kod [github.com/mhmtkcn/derbent](https://github.com/mhmtkcn/derbent) adresinde. Ağınız hakkında yanlış bir şey gösterirse ya da henüz olmayan bir kontrol isterseniz bir issue açın ya da bana [X](https://x.com/mhmdatx) veya [LinkedIn](https://www.linkedin.com/in/mehmet) üzerinden ulaşın.

## Veri kaynakları ve teşekkür

Derbent’teki her yönlendirme, kayıt ve RPKI sonucu RIPE NCC’nin işlettiği [RIPEstat](https://stat.ripe.net/)’ten gelir; arkasındaki rota toplayıcı verisi de RIPE NCC’nin [Routing Information Service](https://www.ripe.net/analyse/internet-measurements/routing-information-service-ris/) hizmetinden. Bu hizmet, dünyanın dört bir yanından yüzlerce ağın BGP akışlarını onunla paylaşması sayesinde var. Derbent bu veriyi [RIPEstat kullanım koşulları](https://www.ripe.net/about-us/legal/ripestat-service-terms-and-conditions/) çerçevesinde, ticari olmayan amaçla kullanıyor ve her rapor, her sayıyı kaynağına ve alındığı zamana bağlıyor. RIPE NCC’ye ve RIS ile eşleşen her ağa teşekkürler.

## Kaynaklar

1. [Derbent, live at bgp.akcin.net](https://bgp.akcin.net/)
2. [Derbent on GitHub](https://github.com/mhmtkcn/derbent)
3. [RIPEstat Data API, the source of Derbent’s routing data](https://stat.ripe.net/docs/data-api/ripestat-data-api)
4. [RIPE NCC Routing Information Service (RIS)](https://www.ripe.net/analyse/internet-measurements/routing-information-service-ris/)
5. [RIPEstat service terms and conditions](https://www.ripe.net/about-us/legal/ripestat-service-terms-and-conditions/)
6. [RFC 6811: BGP prefix origin validation with RPKI](https://www.rfc-editor.org/rfc/rfc6811)
7. [PQ Ready, a post-quantum readiness checker](https://pq.akcin.net)
