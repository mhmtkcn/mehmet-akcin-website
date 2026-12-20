---
title: "Bekchi’den DeviceHawk’a"
author: Mehmet Akcin
language: tr
published: 2026-12-11
updated: 2026-12-20
canonical: https://mehmet.akcin.net/tr/blog/bekchi-ev-agi-guvenligi/
---

# Bekchi’den DeviceHawk’a

Eski adı Bekchi. İlk Mac sürümü kullanımdan kaldırıldı. DeviceHawk, macOS 13 veya üstünü çalıştıran Apple çipli Mac’lerde sınırlı bir grupla test ediliyor.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-11

Listede tanımadığınız cihaz televizyonunuz mu, yazıcınız mı, yoksa bir telefon mu? DeviceHawk ev ağınızda yanıt veren cihazları gösterir. Cihaza kolayca hatırlayacağınız bir ad verip modelini ve yazılım sürümünü Mac’inize kaydedebilirsiniz.

[devicehawk.app sitesini ziyaret edin](https://devicehawk.app/)

[Etkileşimli demoyu deneyin](https://devicehawk.app/#demo). 24 cihazın bağlı olduğu örnek bir evi keşfedin ve hangi üç cihazın dikkat gerektirdiğini görün. Demo örnek veriler kullanır ve Wi-Fi ağınızı taramaz.

## Nasıl çalışır?

- **Cihazı seçin**. Listeden bir cihaz seçip modelini televizyonun ayarlarında yazan modelle karşılaştırın.
- **Ad verin**. Emin olduğunuzda Identify device düğmesine basın. “Salondaki televizyon” gibi bir ad seçin.
- **Sürümü kaydedin**. Televizyonun ayarlarında yazan sürümü olduğu gibi girin. İsterseniz üreticinin HTTPS bağlantısını da kaydedin.
- **Yeniden kontrol edin**. Scan Now ile yeni bir rapor oluşturun. Bir uyarı varsa güncellemeden önce model ve sürüm bilgilerini karşılaştırın.

Cihaz listeniz ve tarama geçmişiniz Mac’inizde kalır. Uygulama cihaz listesini göndermeden herkese açık güvenlik duyurularını indirir. Hesap açmanız gerekmez.

DeviceHawk, mevcut bilgileri NVD’nin yeni ve güncellenmiş kayıtlarıyla ve CISA’nın istismar edildiği bilinen güvenlik açıkları listesiyle karşılaştırır. Bazı cihazlar yeterli bilgi paylaşmaz. Raporda uyarı olmaması her şeyin güvenli olduğu anlamına gelmez.

Bekchi 0.25.0 arşivi (kullanımdan kaldırıldı)

## Kısaca

- **Ne işe yarar?** Bekchi, evinizdeki ağa bağlı her cihazı, televizyondan kameraya, akıllı prizden hoparlöre ve buzdolabına kadar kontrol eden ücretsiz bir Mac uygulaması. Neyin güvensiz olduğunu ve nasıl düzeltileceğini sade bir dille anlatıyor.

- **Neye bakar?** Saldırganların şu anda kullandığı açıklara, Telnet ya da Android hata ayıklama gibi açık kalmış kapılara, isterseniz fabrika şifrelerine, bekleyen yazılım güncellemelerine ve ne izlediğinizi raporlayan televizyonlara.

- **Nereden bilir?** Cihaz izin veriyorsa tam modelini ve yazılım sürümünü okuyor, sonra resmi açık kayıtlarına tam o sürüm için bakıyor. Böylece yanlış alarmlar azalıyor.

- **Sonuçlar Mac’inizde kalır.** Hesap yok, bulut yok, üyelik yok.

- **Ücretsiz ama açık kaynak değil.** Diğer araçlarımın aksine bu, App Store sürümü üzerinde çalışırken şimdilik kapalı kaynak.

Bugün sıradan bir evde Wi-Fi’a bağlı onlarca şey var. Çoğu bir kez kuruldu ve bir daha hiç güncellenmedi. Garajdaki kamera hâlâ kutudan çıktığı şifreyle çalışıyor, televizyon ne izlediğinizi sessizce bir reklam şirketine gönderiyor, modemde de belki saldırılarda kullanılan bir açık var. Hepsi dizüstü bilgisayarınızla ve çocukların iPad’leriyle aynı ağda. Ve hiçbirini göremiyorsunuz.

Her gün bakan ve bana, bir güvenlik mühendisinden duymak isteyeceğim şekilde haber veren bir şey istedim: hangi cihaz, sorun ne, ne kadar ciddi ve tam olarak hangi ayar değişmeli. Önce piyasaya baktım. Fing cihazları listelemekte iyi, birkaç yeni uygulama da güvenlik puanı ekliyor. Baktıklarımın hiçbiri cihazın gerçek yazılım sürümünü bu hafta istismar edilen açıklarla karşılaştırdığını söylemiyor, kuantum sonrası hazırlıktan da söz etmiyor. Ben de Bekchi’yi yazdım.

## Neden bu isim?

Osmanlı şehirlerinde, bugün de Türkiye’nin mahallelerinde, bekçi herkes uyusun diye gece sokakları dolaşır. Kapınızı tamir etmez, açık kaldığını söyler. Bu uygulamanın işi de bu.

## Neleri kontrol eder?

- **Ağınızda kimler var?** Ağı tarıyor, cihazların kendileri hakkında duyurduğu isimleri dinliyor ve her birinin üreticisini buluyor.

- **Her cihaz tam olarak ne?** Pek çok cihaz kibarca sorulduğunda modelini ve yazılım sürümünü söylüyor: aralarında Roku, Chromecast, Sonos, Philips Hue, Samsung ve Sony televizyonlar, Apple TV, Shelly ve Kasa prizler, ağ yazıcıları ve her eero cihazı var. Bekchi sadece okuyor; asla giriş yapmıyor, hiçbir şeyi değiştirmiyor.

- **Tam o sürümdeki bilinen açıklar.** NIST’in açık veritabanına, resmi CVE kayıtlarına, Avrupa Birliği’nin açık veritabanına, ABD ve AB’nin şu anda istismar edilen açıklar listelerine bakıyor. Bir açık sizin çalıştırdığınız yazılımdan önce kapatılmışsa, sizi korkutmak yerine onu gizliyor.

- **Açık kalmış kapılar.** Telnet, Android hata ayıklama, şifresiz kamera yayınları, düz HTTP üzerinden yönetim sayfaları, modeminizin size sormadan internete açtığı portlar.

- **Gizlilik.** İsterseniz her cihazın hangi şirketlerle konuştuğunu da gösteriyor; akıllı televizyonların ekranda ne olduğunu raporlamak için kullandığı servisler ve bunu kapatan ayar dahil.

Kontrol paneli tarayıcınızda açılıyor, dikkat isteyen şeyleri önem sırasına koyuyor ve her biri için çözümü gösteriyor. Yaptıklarınızı düzeltme listesinde işaretleyin; bir sonraki tarama her birinin gerçekten düzeldiğini doğruluyor. Tek tıkla yazdırabileceğiniz ya da PDF olarak kaydedebileceğiniz bir ev güvenliği raporu da alıyorsunuz. Wi-Fi ayarlarınıza ve Matter ile Thread akıllı ev cihazlarınıza da bakıyor.

## Neleri yapamaz?

Ağ taraması, bir cihazın ağa gösterdiği kadarını görür. Pek çok ev aleti hiç açık bilgisi yayımlamıyor; yani temiz bir sonuç “sorun yok” değil, “bilinen bir şey yok” demek. En iyi savunma hâlâ yazılım güncellemeleri. Bu aynı zamanda erken bir sürüm. Kendi ev ağımda test ettim ve daha çok evde çalıştıkça düzelteceğim şeyler çıkacağını biliyorum.

## Kuantum bilgisayarlara hazır mı?

Bekchi’nin kendi kurduğu bağlantılar için evet, hem de varsayılan olarak. Cihaz modellerinizi sorgularken sadece hibrit X25519 + ML-KEM-768 anahtar değişimli TLS 1.3 kabul ediyor; yani gönderdiği bilgi bugün kaydedilip yarın çözülemez. Bir veritabanı bunu desteklemiyorsa Bekchi bunu söylüyor, karar sizin. Ayrıca ağınızdaki her cihazı kontrol edip hangilerinin hâlâ klasik şifreleme kullandığını gösteriyor.

Güncellemeler kuantum sonrası imza standardı ML-DSA-65 (FIPS 204) ile imzalanıyor. Uygulama yalnızca Bekchi’nin kendi anahtarıyla imzalanmış bir sürümü kuruyor; bu sitedeki dosyayla biri oynarsa güncelleme reddediliyor. Henüz hazır olmayan tek şey: geliştirici hesabını kurana kadar uygulama Apple tarafından imzalı değil.

## Kurulum

Başka bir şey kurmanıza gerek yok; Bekchi kendi Python’unu içinde taşıyor.

- İndirdiğiniz dosyayı açın ve **Bekchi**’yi Uygulamalar klasörüne sürükleyin.

- İlk açtığınızda macOS, henüz imzalı olmadığı için uygulamayı engelleyecek. Sistem Ayarları › Gizlilik ve Güvenlik’e gidip **Yine de Aç**’a tıklayın. macOS ardından *python3.13* için sorarsa onu da aynı şekilde onaylayın; Bekchi’nin içindeki Python bu.

- macOS yerel ağınızdaki cihazları sorduğunda **İzin Ver**’e, ardından **Scan now**’a tıklayın.

Güncellemeler size gelir. Bekchi’yi her açtığınızda, her taramadan sonra ve oturum açtığınızda bu sitede yeni sürüm olup olmadığına bakar. Varsa kontrol panelinde **Update now** düğmesi çıkar: tek tıkla indirir, özetini doğrular, eskisinin yerine koyar ve uygulamayı yeniden açar. Siteye gitmek ya da dosya silmek yok. Güncellemeleri kendisinin kurmasını isterseniz `bekchi config --auto-update on` yazın.

## Yenilikler

**0.25.0** (12 Aralık 2026)

- **Terminal’e gerek yok.** Bir cihazın adını değiştirmek, onu kontrol edildi olarak işaretlemek ya da size uymayan bir açığı gizlemek artık cihaz panelinden tek tıkla yapılıyor.

- **Ayarlar uygulamanın içinde.** Günlük tarama, yeni cihaz uyarıları ve otomatik güncellemeyi bir işaretle açabiliyorsunuz.

- **Daha rahat bir ilk açılış.** İlk tarama ne yaptığını ve macOS’un yerel ağ iznini neden sorduğunu gösteriyor. Bir tarama yarıda kalırsa, açık bir cümle ve Yeniden tara düğmesi çıkıyor.

**0.24.0** (11 Aralık 2026)

- **Kuantum sonrası imzalı güncellemeler.** Her sürüm ML-DSA-65 (FIPS 204) ile imzalanıyor; Bekchi kendi anahtarıyla imzalanmamış hiçbir güncellemeyi kurmuyor.

- **Düzeltme listesi.** Düzelttiklerinizi işaretleyin; bir sonraki tarama her birini doğruluyor ya da hâlâ durduğunu söylüyor.

- **Ev güvenliği raporu.** Tek tıkla yazdırabileceğiniz ya da PDF olarak kaydedebileceğiniz temiz bir rapor.

- **Sürümünü söyleyen daha çok cihaz.** Kasa prizler, Sony televizyonlar ve ağ yazıcıları artık tam modelini ve yazılım sürümünü bildiriyor. Bekchi, eero’nun her cihaz için bekleyen bir güncellemesi olduğunda da gösteriyor.

**0.23.1**

- Kodun geliştirici kopyası da bulunan Mac’lerde `bekchi update` komutunun çökmesi düzeltildi.

Bekchi, sahibi olduğunuz ya da test etmeye yetkili olduğunuz ağlarda ücretsiz kullanılabilir. Olduğu gibi, herhangi bir garanti olmadan sunuluyor; tüm koşullar [lisansta](https://mehmet.akcin.net/bekchi/License.txt). Ağınızda ne bulduğunu ve neyi yanlış yaptığını duymayı çok isterim. Bana [X](https://x.com/mhmdatx) ya da [LinkedIn](https://www.linkedin.com/in/mehmet) üzerinden ulaşabilirsiniz.

## Kaynaklar

1. [CISA, Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
2. [NIST, National Vulnerability Database](https://nvd.nist.gov)
3. [CVE Program, official CVE records](https://www.cve.org)
4. [ENISA, European Vulnerability Database](https://euvd.enisa.europa.eu)
5. [FIRST, Exploit Prediction Scoring System (EPSS)](https://www.first.org/epss/)
6. [PQ Ready, a post-quantum readiness checker](https://pq.akcin.net)
