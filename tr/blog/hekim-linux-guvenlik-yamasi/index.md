---
title: "Hekim: Her Linux Sunucusuna Günlük Vizite"
author: Mehmet Akcin
language: tr
published: 2026-12-10
updated: 2026-12-12
canonical: https://mehmet.akcin.net/tr/blog/hekim-linux-guvenlik-yamasi/
---

# Hekim: Her Linux Sunucusuna Günlük Vizite

Günde iki kez kritik CVE kaynaklarını okuyan, sunucularınızı yamalayan ya da sadece neyin beklediğini söyleyen ve bir insana ihtiyaç duyduğunda sesini yükselten küçük, açık kaynak bir araç. Varsayılan olarak post-kuantum.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-10

## Kısaca

- **Ne?** Hekim, Linux sunucuları kritik güvenlik açıklarına karşı güncel tutan küçük, açık kaynaklı bir program. Tek bir dosya, hiçbir bağımlılık yok, ücretsiz.

- **Ne yapıyor?** Günde iki kez kritik CVE kaynaklarını okuyor, dağıtımınızın güvenlik güncellemelerini kuruyor ve sonra kendi işini kontrol ediyor.

- **Her sunucu için seçim sizde.** İsterseniz yamayı kendisi yapar, isterseniz sadece neyin beklediğini söyler; siz de tek bir komutla kurarsınız. Kurulduğu haliyle sadece haber verir.

- **Bir insana ihtiyaç olduğunda** üç yoldan haberiniz olur: sunucuya girdiğinizde çıkan mesaj, e-posta ve izleme sisteminize giden bir SNMP trap’i.

- **Varsayılan olarak post-kuantum.** Kurduğu her bağlantı ML-KEM ya da güçlü simetrik şifreleme kullanıyor; daha zayıfını kabul etmiyor.

Saldırıların çoğu parlak yeni bir yönteme ihtiyaç duymaz. Haftalar önce düzeltilmiş bir hatayı, kimsenin güncellemeye fırsat bulamadığı bir sunucuda kullanır. Yama yapmak operasyonun en sıkıcı işi; ama yılınızın ne kadar kötü geçeceğine sessizce karar veren de o.

Bu sıkıcı kısmı kimse söylemeden her gün yapan, yapamadığında da açıkça söyleyen bir şey istedim. Önce aradım, çünkü yenisini yazmaktansa iyi bir aracı kullanmayı tercih ederim. Parçalar zaten var: unattended-upgrades ve dnf-automatic her biri tek bir dağıtım ailesinde güncelleme kuruyor, Vuls açıkları buluyor ama düzeltmiyor, Foreman ya da Uyuni ise ayrı bir sunucu ve veritabanı işletmeyi göze alırsanız bütün filoyu yamıyor. Bütün döngüyü her sunucuda tek başına yapan küçük bir program bulamadım. Ben de Hekim’i yazdım.

## Neden bu isim?

Osmanlı sarayında bir *hekimbaşı* bulunurdu. Görevi birinin hastalanmasını beklemek değil, sarayın sağlığına her gün bakmaktı. Buradaki iş de tam olarak bu. Hekim, aynı mantıkla adlandırdığım diğer küçük araçlarımın yanında duruyor: Ferman, Peyk, Zamantp ve Sancak.

## Her vizitede ne oluyor?

- **Haberleri okuyor.** Hekim kritik kayıtları, CVE Listesi, NVD, GitHub, OSV, CISA’nın istismar edilen açıklar kataloğu ve EPSS’i tek yerde toplayan [cve.now](https://cve.now)’dan alıyor. İkinci bir kaynak olarak CISA kataloğunu doğrudan da okuyor. Sonra bu kayıtlardan hangilerinin o sunucuda kurulu yazılımı etkilediğine bakıyor.

- **Ya tedavi ediyor ya da rapor veriyor.** Yamaya ayarlı bir sunucuda, dağıtımınızın yayımladığı güvenlik güncellemelerini o sunucuda zaten ne varsa onunla kuruyor: apt, dnf, yum, zypper, apk ya da pacman. Düzeltmeler yalnızca sizin kendi depolarınızdan geliyor. Bildirime ayarlı bir sunucuda hiçbir şey kurmuyor.

- **Kendi işini kontrol ediyor.** Hâlâ bekleyen her şey, dokunmamasını söylediğiniz her paket, dağıtımınızın henüz düzeltmediği her kritik hata ve gereken her yeniden başlatma açık bir madde oluyor.

- **Size söylüyor.** Açık maddeler giriş mesajında, e-postada (yalnızca liste değiştiğinde; günde iki kontrol spama dönüşmesin diye) ve izleme aracınızın alarm verebileceği bir trap’te görünüyor. Her şey düzelince mesaj kayboluyor ve tek bir “her şey yolunda” e-postası geliyor.

## Yamayı yap ya da sadece haber ver

Otomatik yama bir denge meselesi. Bir güncelleme, veritabanını tam yanlış anda yeniden başlatabilir. Bu yüzden seçim her sunucu için tek satır: `action = patch` ya da `action = notify`. Kurulum sırasında size soruluyor. Bildirime ayarlı bir sunucuda mesajı gören kişi `sudo hekim apply` yazıyor, iş bitiyor.

Benim kuralım şu: dakikalar içinde yeniden kurabileceğiniz makineleri bırakın kendisi yamasın; veri tutan ya da trafik taşıyan her şeyde döngüde bir insan olsun. Varsayılanlar da temkinli: sadece güvenlik güncellemelerini kuruyor, siz izin vermedikçe ve seçtiğiniz zaman aralığı dışında asla yeniden başlatmıyor, yapılandırma dosyalarınıza dokunmuyor.

## Güncelleme: varsayılan olarak güvenli (sürüm 1.3)

Bu yazıyı yayımladıktan birkaç saat sonra varsayılanları değiştirdim. **Hekim artık kurulduğu haliyle hiçbir şeyi değiştirmiyor.** Kaynakları okuyor ve bulduklarını size söylüyor. Otomatik yama, otomatik yeniden başlatma ve yeni gelen önlemler siz açana kadar kapalı; kurulum programı da kendi başına yama yapmadan önce sizden “yes” yazmanızı istiyor.

**Düzeltme gelene kadar geçen süre için önlemler.** Bir açık aktif olarak istismar ediliyorsa ve dağıtımınızda henüz düzeltmesi yoksa, Hekim bir ayarı değiştirebilir, bir portu kendi ağlarınız dışındaki herkese kapatabilir, bir servisi durdurabilir ya da sizin yazdığınız bir komutu çalıştırabilir. Sadece o sunucuda root yetkisiyle yazılmış kuralları kullanıyor; bir kaynağın söylediği hiçbir şeyi uygulamıyor. SSH’ı, veritabanlarını, DNS’i, yönlendirmeyi ya da web sunucularını asla durdurmuyor, 22. portu asla kapatmıyor ve kendi oluşturmadığı bir dosyanın üzerine asla yazmıyor. Dağıtım düzeltmeyi yayımladığında her değişiklik otomatik olarak geri alınıyor. Başlangıç için [örnek kurallar](https://github.com/mhmtkcn/hekim/tree/main/packaging/mitigations.d.example) var.

**Geliştiricinin yayımladığı ama dağıtımınıza henüz gelmemiş düzeltmeler.** Hekim üreticinin güvenlik bildirimini ya da yama bağlantısını ve CISA’nın önerdiği adımı gösteriyor; ama paket yöneticiniz dışından hâlâ hiçbir kod indirmiyor. Üreticinin kendi deposunu eklerseniz, Hekim onu da diğerleri gibi kullanıyor.

Hekim ücretsiz bir yazılım; olduğu gibi, hiçbir garanti verilmeden sunuluyor. Otomatik bir özelliği açarsanız riski size ait. Lütfen önce [sorumluluk reddi metnini](https://github.com/mhmtkcn/hekim/blob/main/DISCLAIMER.md) okuyun.

## Kuantum bilgisayarlara hazır mı?

Evet; Hekim’in kontrolündeki her şey için hazır ve bu varsayılan olarak açık. CVE kaynaklarıyla ve e-posta sunucunuzla yalnızca hibrit X25519 + ML-KEM-768 anahtar değişimli TLS 1.3 üzerinden konuşuyor; yani bugün kaydedilen trafik yarın çözülemiyor. Bir sunucu bunu desteklemiyorsa Hekim sessizce eski yönteme dönmek yerine bağlantıyı reddediyor ve size haber veriyor. Önce iki kaynağı da [PQ Ready](https://pq.akcin.net) ile kontrol ettim; ikisi de destekliyor. SNMP trap’leri SHA-512 ile imzalanıp AES-256 ile şifrelenen SNMPv3 olarak gidiyor. Bunlar simetrik algoritmalar ve kuantum bilgisayarlar onları kıramıyor.

Henüz olmayan iki şey var ve ikisi de Hekim’in elinde değil. Sertifika otoriteleri post-kuantum sertifika verene kadar sunucular kimliklerini klasik sertifikalarla kanıtlamaya devam ediyor. Dağıtımınız da paketlerini hâlâ klasik anahtarlarla imzalıyor.

## Deneyin

```
git clone https://github.com/mhmtkcn/hekim
cd hekim && make && sudo make install
sudo hekim -dry-run run
```

Son satır, hiçbir şeyi değiştirmeden yapacağı her şeyi gösteriyor. BSD lisanslı ve [github.com/mhmtkcn/hekim](https://github.com/mhmtkcn/hekim) adresinde. Ubuntu’da baştan sona test ettim. RHEL, SUSE, Alpine ya da Arch’ta çalıştırırsanız nasıl gittiğini gerçekten duymak isterim. Bir issue açın ya da bana [X](https://x.com/mhmdatx) veya [LinkedIn](https://www.linkedin.com/in/mehmet) üzerinden ulaşın.

## Kaynaklar

1. [Hekim on GitHub](https://github.com/mhmtkcn/hekim)
2. [cve.now, a merged feed of CVE, NVD, GitHub, OSV, CISA KEV and EPSS data](https://cve.now)
3. [PQ Ready, a post-quantum readiness checker](https://pq.akcin.net)
4. [CISA, Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
5. [Vuls, an agentless vulnerability scanner](https://github.com/future-architect/vuls)
