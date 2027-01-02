---
title: "piri: Infrapedia Geri Döndü, Bu Kez Tersinden Kurgulanarak"
author: Mehmet Akcin
language: tr
published: 2026-12-12
updated: 2027-01-01
canonical: https://mehmet.akcin.net/tr/blog/piri-internet-altyapisi-haritasi/
---

# piri: Infrapedia Geri Döndü, Bu Kez Tersinden Kurgulanarak

Yıllar önce internetin fiziksel katmanını haritalamak için Infrapedia’yı kurmuştum. piri bu fikri hesap gerektirmeden, tamamen her hafta kendini yenileyen açık verilerle yeniden hayata geçiriyor.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-12

## Kısaca

- **Ne bu?** piri, internetin fiziksel katmanını gösteren ücretsiz ve açık bir harita: 715 denizaltı kablosu, 1.930 karaya çıkış istasyonu, Afrika genelinde 144 karasal fiber ağı, 5.305 veri merkezi ve 1.167 internet değişim noktası, hepsi içinde arama yapabileceğiniz tek bir haritada.

- **Neden var?** Yıllar önce dünyanın internet altyapısını haritalamak için Infrapedia’yı kurmuştum. piri bu fikri bambaşka bir yaklaşımla geri getiriyor.

- **Farkı ne?** Hesap açmanız gerekmiyor, memnun edilmesi gereken editörler yok. piri kendini sektörün zaten güncel tuttuğu açık kaynaklardan kuruyor ve sonucu düz dosyalar olarak yayımlıyor.

- **Nasıl güncel kalıyor?** Altyapı verisi her hafta, yeni depremler ve fırtınalar ise haritaya 30 dakikada bir ekleniyor; hepsi yayına girmeden önce kontrol ediliyor. Haritanın kendisi, kopyalayabileceğiniz, çatallayabileceğiniz ya da kendiniz barındırabileceğiniz birkaç statik dosyadan ibaret.

- **Kuantum sonrasına hazır.** Tarayıcınızın haritayı yüklemek için kurduğu her bağlantı kuantum sonrası anahtar değişimi kullanıyor.

[piri’yi aç](https://piri.akcin.net) Ücretsiz · üyelik yok · [kaynak kodu GitHub’da](https://github.com/mhmtkcn/piri)

Çoğu insana internetin nerede olduğunu sorsanız yukarıyı, “bulutu” gösterir. Oysa internet aşağıda: okyanus tabanında yatan kablolarda, otoyol kavşaklarının yanındaki sunucu dolu binalarda ve yüzlerce ağın trafik alışverişi için aynı switch’e bağlandığı odalarda. Bunların nerede durduğu; bir sayfanın ne kadar hızlı açılacağını, bant genişliğinin kaça mal olacağını ve bir gemi çapasını sürüklediğinde neyin bozulacağını belirliyor.

Kariyerimin büyük kısmını o binalarda ve o kabloların başında geçirdim. Hepsini bir arada gösteren tek bir harita hep istedim.

## Infrapedia nereden çıktı?

Infrapedia’yı bu isteğin peşinden kurdum. Amaç, dünyanın ağlarını ve veri merkezlerini gösteren bir atlastı; sektörün sürekli aradığı türden bir başvuru kaynağı. 2019’da ve ardından 2022’de São Paulo’daki IX Fórum’da bunu anlattım; aldığım tepkiler ihtiyacın gerçek olduğunu gösterdi.

Onu kurmak bana başka bir şey de öğretti: Kendi derleyip düzenlediğiniz bir altyapı atlası taşıması ağır bir yük. Birinin veriyi toplaması, kontrol etmesi, saklaması, giriş ve yetkileri çalışır durumda tutması ve geçen ay ağı değişen her operatörün peşine düşmesi gerekiyor. Harita işin kolay kısmı. Asıl iş, onu ayakta tutmak.

## Bambaşka bir yaklaşım

piri, aynı fikre tersinden kurgulanmış bir dönüş. Veriyi kendim toplayıp düzenlemek yerine, piri sektörün zaten güncel tuttuğu kaynaklara dayanıyor:

- Veri merkezleri ve internet değişim noktaları için **PeeringDB**. Ağlar kayıtlarını orada kendileri tutuyor, çünkü peering ilişkileri buna bağlı. Bu yüzden veri, dışarıdan bir ekibin tutabileceğinden çok daha taze kalıyor.

- Denizaltı kabloları ve karaya çıktıkları istasyonlar için **TeleGeography’nin Submarine Cable Map**’i.

- Afrika’daki karasal fiber için **AfTerFibre**. Steve Song bu topluluk haritasını 2011’den beri yaşatıyor ve açık bir lisansla paylaşıyor.

Kısa bir Python betiği üçünü de indiriyor, temizliyor ve birkaç harita dosyası yazıyor. GitHub’daki zamanlanmış bir görev bunu her hafta çalıştırıyor. Haritanın kendisi bu dosyaları okuyan tek bir sayfa; çalışması için veritabanı da hesap da gerekmiyor. Artık yanında iki küçük parça daha var: depremleri ve doğa olaylarını 30 dakikada bir getiren bir görev ve ileride hesap isteyecek özellikler için isteğe bağlı giriş. Yarın ortadan kaybolsam bile herkes depoyu çatallayıp kaldığı yerden devam edebilir.

İstediğim takas tam olarak buydu: Veri üzerinde daha az kontrol, çok daha az bakım ve ben olmadan da güncel kalan bir harita.

## Neler yapabilirsiniz?

- **Her şeyi arayın.** Bir kablo, değişim noktası, veri merkezi, operatör ya da şehir adı yazın; harita oraya uçsun.

- **Bir kabloyu takip edin.** Tıkladığınızda tüm güzergâhı parlıyor; uzunluğunu, hizmete girdiği yılı ve açıklanmışsa kime ait olduğunu görüyorsunuz. Şimdilik 40 kablonun sahibi belli.

- **Karadaki fiberi izleyin.** Afrika’da bir fiber güzergâhına tıklayın; kimin işlettiğini ve ne zaman devreye girdiğini görün. Planlanan ya da yapımı süren güzergâhlar kesikli çizgiyle gösteriliyor.

- **Nereye ne çıkıyor, görün.** Bir karaya çıkış istasyonuna tıklayın; oraya çıkan bütün kablolar parlasın.

- **Bir değişim noktasının içine bakın.** Bir internet değişim noktasına tıkladığınızda kaç ağın bağlı olduğunu görüyor, uzandığı her veri merkezine çizilen hatları izliyorsunuz. Örneğin DE-CIX Frankfurt, 26 binaya yayılmış 1.020 ağ gösteriyor.

- **Büyüklüğü bir bakışta anlayın.** Veri merkezleri ve değişim noktaları, barındırdıkları ağ sayısı arttıkça daha büyük çiziliyor; böylece gerçekten önemli yerler hemen göze çarpıyor.

- **Dünyayı çevirin.** piri bir küre olarak açılıyor. İsterseniz düz haritaya, eğik perspektife, NASA’nın Blue Marble görüntüsüne ya da araziye geçin; her birini gündüz ya da gece haritasıyla kullanabilirsiniz. 23 şehirde iyice yakınlaşıp binaları 3D görebilirsiniz.

- **Hangi kabloların arızalı olduğunu görün.** Bildirilen arızalar doğrudan kabloların üzerinde görünüyor; ne zamandır sürdükleri ve onarımın ne zaman beklendiği de yazıyor. [Yalnızca arızaları gösterdiğinizde](https://piri.akcin.net/?outages=1) haritanın geri kalanı soluklaşıyor. Yalnızca kamuya duyurulan arızalar yer aldığı için eksikler olabilir.

- **Doğada neler olup bittiğini görün.** Yer ve uzay katmanlarını açtığınızda son depremler, fırtınalar, orman yangınları, seller ve volkanlar, etkileyebilecekleri kablo ve binaların yanında beliriyor. Harita hızlı kalsın diye bu katmanlar varsayılan olarak kapalı.

- **Gökyüzüne bakın.** Uyduları açın, aktif kataloğun şu an nerede olduğunu görün; sonra Starlink, OneWeb, Amazon Kuiper ya da Iridium’a daraltın veya operatöre, donanım tipine ve fırlatma yılına göre süzün.

- **Bir ağı arayın.** AS13335 gibi bir AS numarası ya da Cloudflare gibi bir ad yazın; o ağın nerelerde olduğunu, yani bildirdiği veri merkezlerini ve değişim noktalarını haritada işaretli olarak görün. Bir değişim noktasını açıp oraya kimlerin bağlı olduğuna bakın ya da hızlı bir profil için bir ülke seçin.

## Varsayılan olarak kuantum sonrası

Yayımladığım diğer her şey gibi piri de kuantum sonrasına hazır. Site, TLS 1.3 üzerinden X25519 + ML-KEM-768 ile sunuluyor. Bu hibrit anahtar değişimi, bugün kaydedilen trafiğin ileride bir kuantum bilgisayarla çözülmesini engelliyor. Harita kütüphanesi bir CDN’den değil, doğrudan piri’nin kendisinden geliyor; temel harita ise aynı anahtar değişimini kullanan OpenFreeMap’ten. Sıkı bir güvenlik politikası sayfanın başka hiçbir yere bağlanmasına izin vermiyor; böylece yeni bir bağımlılık, kuantum sonrası olmayan bir bağlantıyı sessizce ekleyemiyor. Bunu [PQ Ready](https://pq.akcin.net/?d=piri.akcin.net) ile kendiniz kontrol edebilirsiniz. Blue Marble görüntüsü, arazi verisi ve deprem ile fırtına verileri de önceden piri’ye kopyalanıyor; bunları açmak yeni bir bağlantı eklemiyor.

Henüz kuantum sonrası olmayan tek şey sertifika imzası. O da herkese açık sertifika otoritelerinin kuantum sonrası sertifika vermeye başlamasını bekliyor.

## Neden “piri”?

Adını Osmanlı amirali ve haritacısı Piri Reis’ten alıyor. 1513 tarihli dünya haritası, bazıları o gün bile eski olan pek çok kaynağı bir araya getirip denizcilerin güvendiği kıyıları tek bir resimde topluyordu. piri de internetin kıyıları için benzer bir şey yapıyor.

## Henüz neler yapmıyor?

- **Afrika dışındaki karasal fiber.** Denizin altındaki kablolar iyi haritalanmış durumda. Yolların altındakiler ise, en azından açık veride, çoğunlukla haritalanmamış. AfTerFibre sayesinde Afrika bunun istisnası. Başka bölgeler için açık veri setleri çıktıkça onları da ekleyeceğim; yine de karadaki fiber her zaman denizaltı katmanından daha eksik kalacak.

- **Değişim noktalarının tam konumu.** PeeringDB, bir değişim noktasının ulaştığı binaları listeliyor; haritada tek bir nokta vermiyor. piri her değişim noktasını en merkezdeki binasına yerleştiriyor. Hiç bina listelemeyenler için şehirlerindeki en yoğun veri merkezini kullanıyor ve konumu “yaklaşık” diye işaretliyor.

- **Kablo verisinin ticari kullanımı.** TeleGeography kablo haritasını ticari olmayan bir lisansla paylaşıyor; piri’nin kablo katmanı da aynı koşullara tabi.

## Neler değişti?

Son üç sürüm aşağıda. Öncekilerin hepsi [GitHub’daki değişiklik günlüğünde](https://github.com/mhmtkcn/piri/blob/main/CHANGELOG.md) (İngilizce).

- **1.4.8, 2 Ocak 2027.** Geri düğmesi artık haritada kaldığınız yere dönüyor. Kopyalanan bağlantılar görünümü, doğal afetleri ve uyduları da içeriyor; filtreli bağlantılar doğrudan eşleşen sonuçlarla açılıyor. Arama, ülke adlarının farklı yazılışlarını tanıyor ve “aws” yazınca Amazon çıkıyor. Arazi görünümünde sıradağlar seçiliyor, arızalarda bildirilen uzaklık da yazıyor.

- **1.4.7, 2 Ocak 2027.** piri logosuna tıklayınca haritanın tamamına dönüyorsunuz, seçimler ve filtreler de temizleniyor.

- **1.4.6, 2 Ocak 2027.** Yalnızca bakım: piri’yi derleyip test eden araçlar güncellendi. Haritada değişen bir şey yok.

- **1.4.5, 2 Ocak 2027.** Arama artık ülkeleri “Turkey” ya da “Brasil” gibi farklı adlarıyla da buluyor. Filtreler neyi gösterdiğini açıkça yazıyor, filtreli bağlantılar haritayı doğru bölgede açıyor. Depremlerin ve diğer doğa olaylarının artık kendi simgeleri var, kablo arızalarıyla karışmıyor.

- **1.4.4, 2 Ocak 2027.** Filtreler artık sayfa yenilenince kaybolmuyor, paylaştığınız bağlantıda da yer alıyor. Tablette arıza görünümü doğrudan arızalara gidiyor, gündüz modunda seçili kablo çok daha rahat seçiliyor.

- **1.4.3, 2 Ocak 2027.** Menüye yeni bir bölüm eklendi: piri sürümlerini artık RSS okuyucunuzdan takip edebilirsiniz.

- **1.4.2, 2 Ocak 2027.** Kablo arızaları artık daha net: işaretin üzerine gelince doğru kablonun adı çıkıyor, kartta kaydın en son ne zaman güncellendiği yazıyor, konum yaklaşıksa işaretin kenarı kesik çizgili oluyor. Arızası olmayan kablolarda bu da belirtiliyor ve kırmızı artık yalnızca arıza demek. Klavyeyle ve büyük yazıyla kullanım da iyileşti.

- **1.4.1, 2 Ocak 2027.** Kablo arızaları da artık depremler ve fırtınalar gibi 30 dakikada bir güncelleniyor.

- **1.4.0, 2 Ocak 2027.** Denizaltı kablolarındaki arızalar artık haritada. Arızalı kablolar kırmızıya, onarım planlandığında ya da başladığında ise kesikli turuncuya dönüyor; arızanın yeri de ayrıca işaretleniyor. [Tek bir düğmeyle](https://piri.akcin.net/?outages=1) yalnızca arızaları görebilirsiniz. Kablonun kartında tarihler, beklenen onarım zamanı ve kaynaklar yer alıyor. Kayıtlar, her birini bir insanın kontrol ettiği [Submarine Cable Status](https://submarinecablestatus.com) sitesinden geliyor (CC BY 4.0).

- **1.3.1, 2 Ocak 2027.** 1.3.0 ile sıkışan istatistik tablosu düzeldi; Afrika dışındaki ülke profilleri yeniden rahat okunuyor. Bir pencerede Esc tuşuna basınca arkadaki kart artık kapanmıyor, seçilen internet değişim noktası da veri merkezlerinden net biçimde ayrılıyor. Telefonda ilk düğme "Ara ve keşfet" diyor, ağ bağlantıları da profili görünür tutuyor. Uydular gündüz modunda da görünüyor ve renk açıklaması eklendi; heyelanların da artık kendi rengi var.

- **1.3.0, 2 Ocak 2027.** Vurgulanan bir ülke ya da ağın dışında bir şey seçtiğinizde vurgu artık kalkıyor; seçtiğiniz şey soluklaşmıyor. Telefonda paylaşılan ağ bağlantıları doğrudan profili açıyor, menü çubuğunda da piri adı ve bir arama düğmesi var. "Equinix" gibi bir şirketi aradığınızda şirket listenin başına yakın çıkıyor. Bunlara ek olarak klavye kısayolları (? tuşuna basın), "Haritayı sıfırla" bağlantısı, daha sakin uydu ve karaya çıkış noktası işaretleri, bir kablo seçildiğinde diğerlerinin soluklaşması, gece moduna uyan harita düğmeleri ve daha yardımcı bir "sayfa bulunamadı" sayfası geldi.

- **1.2.1, 2 Ocak 2027.** Düğmelerin ve arama kutularının kenarları artık hem gündüz hem gece modunda net biçimde görünüyor. Yenile ve Giriş yap düğmeleri alt bilgiye taşındı: biri veri tarihinin yanında "Verileri yenile" oldu, diğeri haritanın hesap olmadan da çalıştığını söyleyen bir giriş bağlantısı. Ağ ve ülke profilleri hangi listenin açık olduğunu gösteriyor, kablo kartları kısaldı ve doğal afet seçenekleri sıralı duruyor.

- **1.2.0, 2 Ocak 2027.** Arama artık ülkeleri de buluyor: "Brezilya" ya da "BR" yazıp Enter'a basınca o ülkenin veri merkezleri, internet değişim noktaları ve kabloları açılıyor. Sonuçlar türlerine göre gruplanıyor; adı aynı olan satırlarda hangisinin hangisi olduğunu anlatan şehir ya da güzergâh görünüyor. İki arama kutusu yerine artık tek kutu var. Verilerde artık bulunmayan bir şeye giden paylaşılmış bağlantı, dünya haritasını sessizce açmak yerine durumu söylüyor. Telefonda bir şey seçince menü aşağı iniyor, böylece haritanın daha büyük kısmı görünüyor; üstteki tutamaçla yeniden yukarı çekilebiliyor.

- **1.1.7, 1 Ocak 2027.** piri'nin yeni sürümleri artık günde iki kez yapılan güncellemeyi beklemiyor; testlerden geçtikten birkaç dakika sonra yayına giriyor. Yeni sürüm sitede çalışmazsa önceki sürüm kendiliğinden geri geliyor.

- **1.1.6, 1 Ocak 2027.** Nüfus yoğunluğu açıkken harita görünümleri yeniden çalışıyor. Harita, kimsenin yaşamadığı yerler için nüfus verisi beklediğinden küre, perspektif, uydu görüntüsü, arazi ve 3B şehir düğmeleri tıklandığında tepki vermeyebiliyordu. Deprem, doğa olayları ve uydu katmanları da aynı nedenle takılabiliyordu; o da düzeldi.

- **1.1.5, 21 Aralık 2026.** piri, dayandığı bir şey bozulduğunda çalışmaya devam ediyor. Altlık harita yüklenemezse kablolar, tesisler ve arama düz bir arka planda bir notla görünür. WebGL yoksa menü haritanın neden başlamadığını söyler. Kullanılamayan bağlantı değerleri adresten çıkarılır.

## Veri kaynakları ve teşekkür

piri, başkalarının verilerini paylaşması sayesinde var. Veri merkezleri, internet değişim noktaları ve ağ aramaları, ağların kendilerinin güncel tuttuğu [PeeringDB](https://www.peeringdb.com/)’den, [kabul edilebilir kullanım politikası](https://www.peeringdb.com/aup) çerçevesinde geliyor. Denizaltı kabloları ve karaya çıkış istasyonları © [TeleGeography](https://www.submarinecablemap.com/); [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/) lisansıyla paylaşılıyor ve piri’nin ticari olmamasının nedeni de bu. Afrika’daki karasal fiber © [AfTerFibre](https://afterfibre.opentelecomdata.org/) katkıcıları, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Altlık harita [OpenFreeMap](https://openfreemap.org/)’ten; © OpenMapTiles ve © [OpenStreetMap katkıcıları](https://www.openstreetmap.org/copyright). Uydu görüntüsü NASA Earth Observatory ve NASA GIBS’ten gelen Blue Marble; arazi verisi [Mapterhorn ve veri katkıcılarından](https://mapterhorn.com/attribution/), depremler [USGS](https://earthquake.usgs.gov/)’ten, doğa olayları [NASA EONET](https://eonet.gsfc.nasa.gov/)’ten. 12 kablonun sahiplik bilgisi Google Cloud, Meta Engineering, Telxius, Seaborn Networks ve Global Cloud Xchange’in kamuya açık açıklamalarından geliyor. Kablo sahipliği bilgisi ayrıca [Wikidata](https://www.wikidata.org/) katkıcılarından (CC0) geliyor. Uydu konumları [CelesTrak](https://celestrak.org/) verisinden tahmin ediliyor; uydu operatörleri ve donanımları Jonathan McDowell’ın [GCAT](https://planet4589.org/space/gcat/) kataloğundan (CC BY 4.0) geliyor. Yalnızca açıldığında kullanılan kaynaklar dahil tam liste piri’nin [kaynaklar sayfasında](https://piri.akcin.net/web/credits.html). Hepsine teşekkürler.

Haritada yanlış bir şey görürseniz, en iyi düzeltme genellikle kaynakta yapılır. PeeringDB kaydını güncelleyin; piri değişikliği bir sonraki hafta alır.

## Kaynaklar

1. [piri, the live map](https://piri.akcin.net)
2. [piri source code on GitHub](https://github.com/mhmtkcn/piri)
3. [PeeringDB, the interconnection database](https://www.peeringdb.com)
4. [TeleGeography, Submarine Cable Map](https://www.submarinecablemap.com)
5. [AfTerFibre, African terrestrial fibre map](https://afterfibre.opentelecomdata.org)
6. [PQ Ready report for piri.akcin.net](https://pq.akcin.net/?d=piri.akcin.net)
7. [piri changelog](https://github.com/mhmtkcn/piri/blob/main/CHANGELOG.md)
8. [piri data credits](https://piri.akcin.net/web/credits.html)
9. [NASA GIBS, Blue Marble imagery](https://www.earthdata.nasa.gov/gibs)
10. [Mapterhorn terrain attribution](https://mapterhorn.com/attribution/)
11. [USGS earthquake feeds](https://earthquake.usgs.gov/)
12. [NASA EONET natural events](https://eonet.gsfc.nasa.gov/)
13. [OpenFreeMap base map](https://openfreemap.org/)
14. [IX Fórum 13 (2019), Infrapedia talk](https://forum.ix.br/2019/)
15. [IX Fórum 16 (2022), Infrapedia talk slides](https://forum.ix.br/files/apresentacao/arquivo/1545/18.pdf)
