---
title: "piri: Infrapedia Geri Döndü, Bu Kez Tersinden Kurgulanarak"
author: Mehmet Akcin
language: tr
published: 2026-12-12
updated: 2026-12-13
canonical: https://mehmet.akcin.net/tr/blog/piri-internet-altyapisi-haritasi/
---

# piri: Infrapedia Geri Döndü, Bu Kez Tersinden Kurgulanarak

Yıllar önce internetin fiziksel katmanını haritalamak için Infrapedia’yı kurmuştum. piri bu fikri veritabanı ve hesap gerektirmeden, tamamen her hafta kendini yenileyen açık verilerle yeniden hayata geçiriyor.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-12

## Kısaca

- **Ne bu?** piri, internetin fiziksel katmanını gösteren ücretsiz ve açık bir harita: 715 denizaltı kablosu, 1.930 karaya çıkış istasyonu, Afrika genelinde 144 karasal fiber ağı, 5.305 veri merkezi ve 1.167 internet değişim noktası, hepsi içinde arama yapabileceğiniz tek bir haritada.

- **Neden var?** Yıllar önce dünyanın internet altyapısını haritalamak için Infrapedia’yı kurmuştum. piri bu fikri bambaşka bir yaklaşımla geri getiriyor.

- **Farkı ne?** Veritabanı yok, hesap açmanız gerekmiyor, memnun edilmesi gereken editörler yok. piri kendini sektörün zaten güncel tuttuğu açık kaynaklardan kuruyor ve sonucu düz dosyalar olarak yayımlıyor.

- **Nasıl güncel kalıyor?** Altyapı verisi her hafta, yeni depremler ve fırtınalar ise haritaya günde iki kez ekleniyor; hepsi yayına girmeden önce kontrol ediliyor. Sitenin tamamı, kopyalayabileceğiniz, çatallayabileceğiniz ya da kendiniz barındırabileceğiniz birkaç statik dosyadan ibaret.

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

Kısa bir Python betiği üçünü de indiriyor, temizliyor ve birkaç harita dosyası yazıyor. GitHub’daki zamanlanmış bir görev bunu her hafta çalıştırıyor. Sitenin kendisi, arkasında hiçbir sunucu kodu olmayan tek bir sayfa. Giriş yapılacak bir yer, çökecek bir veritabanı yok. Yarın ortadan kaybolsam bile herkes depoyu çatallayıp kaldığı yerden devam edebilir.

İstediğim takas tam olarak buydu: Veri üzerinde daha az kontrol, çok daha az bakım ve ben olmadan da güncel kalan bir harita.

## Neler yapabilirsiniz?

- **Her şeyi arayın.** Bir kablo, değişim noktası, veri merkezi, operatör ya da şehir adı yazın; harita oraya uçsun.

- **Bir kabloyu takip edin.** Tıkladığınızda tüm güzergâhı parlıyor; uzunluğunu, hizmete girdiği yılı ve açıklanmışsa kime ait olduğunu görüyorsunuz. Şimdilik 40 kablonun sahibi belli.

- **Karadaki fiberi izleyin.** Afrika’da bir fiber güzergâhına tıklayın; kimin işlettiğini ve ne zaman devreye girdiğini görün. Planlanan ya da yapımı süren güzergâhlar kesikli çizgiyle gösteriliyor.

- **Nereye ne çıkıyor, görün.** Bir karaya çıkış istasyonuna tıklayın; oraya çıkan bütün kablolar parlasın.

- **Bir değişim noktasının içine bakın.** Bir internet değişim noktasına tıkladığınızda kaç ağın bağlı olduğunu görüyor, uzandığı her veri merkezine çizilen hatları izliyorsunuz. Örneğin DE-CIX Frankfurt, 26 binaya yayılmış 1.020 ağ gösteriyor.

- **Büyüklüğü bir bakışta anlayın.** Veri merkezleri ve değişim noktaları, barındırdıkları ağ sayısı arttıkça daha büyük çiziliyor; böylece gerçekten önemli yerler hemen göze çarpıyor.

- **Dünyayı çevirin.** piri bir küre olarak açılıyor. İsterseniz düz haritaya, eğik perspektife, NASA’nın Blue Marble görüntüsüne ya da araziye geçin; her birini gündüz ya da gece haritasıyla kullanabilirsiniz. 23 şehirde iyice yakınlaşıp binaları 3D görebilirsiniz.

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

- **1.1.5, 21 Aralık 2026.** piri, dayandığı bir şey bozulduğunda çalışmaya devam ediyor. Altlık harita yüklenemezse kablolar, tesisler ve arama düz bir arka planda bir notla görünür. WebGL yoksa menü haritanın neden başlamadığını söyler. Kullanılamayan bağlantı değerleri adresten çıkarılır.

- **1.1.4, 20 Aralık 2026.** piri artık Gündüz temasında ve düz haritada açılıyor; harita tüm dünya pencereye sığacak şekilde ayarlanıyor. Daha önce seçtiğiniz tema veya görünüm geçerli kalır.

- **1.1.3, 20 Aralık 2026.** piri'nin yeni bir logosu var: halkası bir kablo çekirdeği olan bir “p”. Seçili düğmeler (Gündüz ve Gece, harita görünümleri ve liste sekmeleri) artık aynı görünümü paylaşıyor. Telefonlarda küçültme düğmesi aşağıyı gösteriyor; onay kutuları ve metin imleci piri'nin turkuazını kullanıyor.

- **1.1.2, 19 Aralık 2026.** Artık kimse sizi hesabınızın dışında bırakamaz. Eskiden bir kullanıcı adı için herhangi bir yerden sekiz kez yanlış parola girilince o hesap 15 dakika kilitleniyordu. Şimdi daha önce giriş yaptığınız tarayıcının kendi sınırı var. Aynı anda çok fazla giriş denemesi gelirse fazlası bekletilmiyor, hemen "meşgul, yeniden deneyin" yanıtı alıyor.

- **1.1.1, 19 Aralık 2026.** Bir ağı açtığınızda, haritada görünenlerin listesi açık olsa bile ağın profili ekranda kalıyor. Sayfa açılır açılmaz düz haritayı seçerseniz açılıştaki küre görünümü artık bu seçimi geri almıyor.

- **1.1.0, 19 Aralık 2026.** Bir ağ ya da ülke açtığınızda daha önce seçtiğiniz yer artık kalkıyor, Temizle de bağlantıyı tertemiz bırakıyor. Harita doğrudan küre olarak açılıyor ve Gündüz ile Gece arasında geçince de küre kalıyor. Bir ağın panelinde, bildirdiği yerlerden kaçının haritada olduğu yazıyor; örneğin 287 yerden 274'ü. Nüfus katmanı bir şehre yaklaştıkça soluklaşıyor, ölçek çubuğu artık kesilmiyor ve South American Crossing'in sahibi olarak Cirion Technologies görünüyor.

- **1.0.16, 19 Aralık 2026.** Geri düğmesi yeniden çalışıyor: bir ağ, ülke ya da kablo açtığınızda tarayıcı geçmişine bir adım ekleniyor, böylece Geri sizi az önce baktığınız yere götürüyor. Ağ araması da artık eski sonuçlarla karışmıyor, başında sıfır olan AS numaralarını buluyor ve aksanlı harfleri ana aramayla aynı şekilde eşleştiriyor.

- **1.0.15, 18 Aralık 2026.** Arama, sayılar ve filtreler artık daha erken hazır. Eskiden verileri gelmiş olsa bile arka plan haritasının yüklenmesini bekliyorlardı. Yavaş bir bağlantıda bu birkaç saniye kazandırıyor.

- **1.0.14, 18 Aralık 2026.** Harita artık çok daha çabuk açılıyor. Kablolar, veri merkezleri ve internet değişim noktaları eskiden ancak arka plan haritası tamamen yüklendikten sonra çiziliyordu. Şimdi sayfa hazır olur olmaz ilk onlar çiziliyor: 10 Mbps’lik bir bağlantıyla yapılan testte 6 saniye yerine yaklaşık 1,5 saniyede göründüler. Aramayı ve filtreleri besleyen dosya da yaklaşık %40 küçüldü.

- **1.0.13, 18 Aralık 2026.** İki yenilik. “Map views” altındaki yeni “Population density” seçeneği, karaları kilometrekareye düşen insan sayısına göre renklendiriyor; veri, Avrupa Komisyonu’nun GHSL çalışmasının 2025 tahmini. Katman kabloların ve veri merkezlerinin altında durduğu için altyapının, insanların yaşadığı yerlere göre nerede olduğunu görebiliyorsunuz. piri’de artık isteğe bağlı oturum açma da var; ileride hesap gerektirecek özellikler için. Bugün haritadaki hiçbir şey hesap istemiyor. Hesaplar davet koduyla ya da onayla açılıyor; piri yalnızca kullanıcı adını ve parolanın özetini saklıyor, e-posta adresi tutmuyor.

- **1.0.12, 17 Aralık 2026.** Bir güvenlik güncellemesi. Harita kütüphanesi MapLibre GL JS, harita atıflarını temizleme biçimindeki yayımlanmış bir açığı kapatmak için 5.6.0’dan 5.24.2’ye yükseltildi. piri’de risk düşüktü, çünkü sitenin içerik güvenlik politikası bu saldırıyı zaten engelliyordu. Artık haftalık bir denetim, siteyle birlikte gelen kütüphaneleri kontrol ediyor.

- **1.0.11, 16 Aralık 2026.** “On the map now” sayıları artık harita açılır açılmaz doğru. Bazen sayım, düz harita küreye dönüşmeden hemen önce yapılıyor ve siz haritayı oynatana kadar yanlış kalıyordu.

- **1.0.10, 16 Aralık 2026.** Bir dizi hata düzeltmesi. “On the map now” listesi küre görünümünde pek çok kabloyu atlıyordu (Afrika’ya bakan bir görünümde 351 kablonun yalnızca 58’ini gösteriyordu); artık doğru sayıyor. Aramadan seçtiğiniz her şey, katmanı kapalı olsa bile haritada çiziliyor. Kablo filtreleri bir ülke için vurgulanan kablolara da uygulanıyor, ilgisiz bir filtreyi değiştirince açık kart kapanmıyor, uydu ve deprem pencereleri de noktaları kapattığınızda kayboluyor.

- **1.0.9, 16 Aralık 2026.** Depremler ve doğa olayları artık daha güncel. piri’nin kendi sunucusu verileri her 30 dakikada bir USGS ve NASA’dan alıyor; eskiden GitHub’da zamanlanmış bir görevi bekliyordu, o da çoğu gün yalnızca bir iki kez çalışıyordu.

- **1.0.8, 16 Aralık 2026.** Uydular geri döndü. Konum dosyası üç saatten eskiyse uydular gizleniyordu; meğer günün büyük bölümünde durum buymuş. Artık dosyada her uydunun yörüngesi var, nerede olduğunu da tarayıcınız hesaplıyor ve yaklaşık dakikada bir güncelliyor. Galileo ve GLONASS filtrede kendi adlarıyla yer alıyor, arama aksanlı harflere takılmıyor (“dusseldorf” yazınca Düsseldorf da çıkıyor), denizaltı kablolarını kapattığınızda ülke görünümünün vurguladığı kablolar da gizleniyor, 3B şehirden küreye dönünce harita yeniden uzaklaşıyor.

- **1.0.7, 14 Aralık 2026.** Menünün altında artık GitHub’daki sürüm notlarının tamamına giden bir bağlantı var.

- **1.0.6, 14 Aralık 2026.** Gündüz haritası daha net: kabloların etrafında ince koyu bir kontur var, böylece açık renkler karada da denizde de seçiliyor; seçili kablo da beyaz yerine koyu mürekkeple çiziliyor. Menüdeki simgeler artık her cihazda aynı görünen küçük çizim ikonlar, ayrıntı kartı önce adı gösteriyor ve yazılar tarayıcınızın yazı boyutuyla birlikte büyüyor.

- **1.0.5, 14 Aralık 2026.** Dokunmatik bir telefon emülasyonunda test edildi: bir şey seçtiğinizde kartı artık alt panelin en üstünde açılıyor ve harita onu panelin üstündeki alanda gösteriyor; menü başlığı paneli kaplamıyor, harita ölçeği ve kaynak bilgisi de yoldan çekiliyor. Gece modunda “aramaya atla” bağlantısı ve harita kaynak bilgisi artık rahatça okunuyor. Veri kaynakları ve “sayfa bulunamadı” sayfaları nihayet piri gibi görünüyor, açık ve koyu temada; harita, işaretler ve gösterge de tek bir renk setini paylaşıyor.

- **1.0.4, 14 Aralık 2026.** *On the map now* listesi artık yalnızca haritanın görünümünüzde gerçekten çizdiği kabloları ve fiber hatlarını sayıyor; Londra görünümünde sadece yakından geçen kablolar artık listelenmiyor, görünümde hiçbir şeyi olmayan türler de gizleniyor. Menü bölümleri artık başlık; ekran okuyucularla aralarında atlanabiliyor. Düğmelerdeki simgeler sesli okunmuyor, Tab tuşu da önce menüye, sonra harita kontrollerine gidiyor. Yanlış yazılan bir adres artık düzgün bir “sayfa bulunamadı” sayfası gösteriyor.

- **1.0.3, 14 Aralık 2026.** Haritanın artık bir metin hâli var: *On the map now* bölümü görünümdeki kabloları, iniş istasyonlarını, veri merkezlerini, değişim noktalarını ve fiber hatlarını listeliyor; açık katmanlarınızı ve filtrelerinizi takip ediyor. Paylaşılan ağ ve ülke bağlantıları vurgularını hemen çiziyor, vurgular da şekillerini koruyor; böylece ayırt etmek için yalnızca renge bakmak gerekmiyor. Arama, filtre sonuçları ve yeni “aramaya atla” bağlantısı ekran okuyucularla çalışıyor; telefonda arama kutusuna dokununca sayfa artık yakınlaşmıyor.

- **1.0.2, 14 Aralık 2026.** Bir cilalama sürümü. Hiçbir sonuç veremeyecek filtreler, veriler onları yanıtlayabilene kadar gizleniyor. Uzaktan bakınca üst üste binen veri merkezleri ve değişim noktaları geri çekiliyor; kablolar ve yer adları görünür kalıyor. Küçük yazılar artık daha rahat okunuyor, doğal afet filtrelerinde haritadaki renklerle aynı renk kutucukları var, katman satırlarına telefonda dokunmak daha kolay ve piri'yi ana ekranınıza ekleyebiliyorsunuz.

- **1.0.1, 14 Aralık 2026.** Bulduğunuz her şeyin artık paylaşılabilir bir bağlantısı var: bir kablo, bir veri merkezi, bir ağın izi ya da koca bir ülke. Ayrıntı kartları haritayı birbirine bağlıyor: bir kablo iniş istasyonlarını ülkelere göre sıralıyor, bir iniş istasyonu da yakınındaki veri merkezlerini ve değişim noktalarını gösteriyor. Dünya ölçeğinde harita daha sade, böylece kablolar öne çıkıyor.

- **1.0.0, 13 Aralık 2026.** İlk kararlı sürüm. Denizaltı kabloları, iniş istasyonları, veri merkezleri, internet değişim noktaları ve Afrika’daki fiber tek haritada; ağa, şirkete ya da ülkeye göre aranabiliyor. Uydu konumları ve ayrıntıları da var, canlı sitenin düzgün çalıştığını denetleyen otomatik kontroller de.

- **0.15.0, 13 Aralık 2026.** Ülkeler artık özenle eşleşiyor: her nokta, kaynağından alınan standart bir ülke kodu taşıyor; bir kablonun ülkeleri de gerçekten bağlandığı iniş istasyonlarından geliyor. Pasifik’te tarih çizgisini geçen kablolar artık bütün dünyayı değil, Pasifik’i gösterecek şekilde yakınlaşıyor.

- **0.14.0, 13 Aralık 2026.** Harita görünümleri (küre, düz, perspektif, uydu görüntüsü, arazi ve 3B şehirler) artık menünün en üstünde, açık olarak geliyor. Uydu verisi yenilenemezse harita son sağlam konumları kaybetmeden göstermeye devam ediyor.

- **0.13.0, 13 Aralık 2026.** Siteyi yeniden kurmadan daha taze veri. Depremler, doğal olaylar ve uydu konumları iki saatte bir, ağ kataloğu günde iki kez, altyapı verisi her gün güncelleme için kontrol ediliyor. Her dosya yayına girmeden önce denetleniyor ve eski veri hiçbir zaman yenisinin yerine geçemiyor.

- **0.12.0, 13 Aralık 2026.** Telefonda ve yavaş bağlantılarda daha hızlı. Bir ağı ararken artık bütün katalog değil, küçük bir isim dizini iniyor; harita aramasında yazarken takılma yok, telefonlar daha az bellek kullanıyor.

- **0.11.0, 13 Aralık 2026.** Her kablo, iniş istasyonu, veri merkezi ve değişim noktasının artık kalıcı bir kimliği var; adı ya da konumu değişse de aynı kalıyor. Her kayıt, bilgisinin nereden ve ne zaman geldiğini de saklıyor.

- **0.10.0, 13 Aralık 2026.** Daha güvenli güncellemeler: sitenin her yeni sürümü tek seferde devreye alınıp kontrol ediliyor, bir sorun çıkarsa eski sürüm kendiliğinden geri geliyor. Bir katman yüklenemezse diğerleri yine görünüyor; menünün altındaki kaynak listesi tek bir “Veri kaynakları” bağlantısına dönüştü.

- **0.9.0, 13 Aralık 2026.** Altyapıyı öne çıkaran, daha sade bir menü; en üstte bir Yenile düğmesi. İniş istasyonları artık turkuaz çapalarla gösteriliyor. Uçak ve gemi katmanları kaldırıldı; piri artık yalnızca internetin kendisine odaklanıyor.

- **0.8.1, 13 Aralık 2026.** Bir ağ ya da şirket seçince harita onun ayak izine yakınlaşıyor, bildirdiği tüm noktaları vurguluyor ve geri kalan her şeyi soluklaştırıyor.

- **0.8.0, 13 Aralık 2026.** Herhangi bir ağı AS numarası ya da şirket adıyla arayın, bulunduğunu bildirdiği tüm veri merkezlerini ve değişim noktalarını görün. Bir değişim noktasını açıp oraya kimlerin bağlı olduğuna bakın ya da bir ülke seçip veri merkezleri, değişim noktaları, kabloları ve ağlarından oluşan profilini görün.

- **0.7.1, 13 Aralık 2026.** Telefonda menü artık kapalı açılıyor, böylece önce haritayı görüyorsunuz. Perde arkasında her yayın, harita karolarının gerçekten sunulduğunu kontrol ediyor.

- **0.7.0, 13 Aralık 2026.** Uydu katmanı artık yalnızca Starlink’i değil, tüm aktif kataloğu kapsıyor; uyduların çoğunda operatör ve donanım bilgisi de görünüyor. Perde arkasında piri artık haritayı vektör karolar hâlinde parça parça yükleyebiliyor, böylece tarayıcı yalnızca baktığınız bölgeyi indiriyor. Bu mod aynı gün devreye alındı.

- **0.6.7, 13 Aralık 2026.** Haritaya daha fazla yer: menüyü gizleyince harita tüm ekranı kaplıyor, telefonda ise menü alttan açılan bir çekmeceye dönüşüyor. Kontroller katlanabilen bölümlere ayrıldı, arama en üstte, / tuşu doğrudan aramaya götürüyor ve harita daha hızlı çiziliyor.

- **0.6.6, 13 Aralık 2026.** Bir bakışta ayırt edilen işaretler: veri merkezleri için mavi kareler, değişim noktaları için mor baklavalar, depremler için sismik dalga simgesi. Takımyıldıza, operatöre, donanım tipine ve fırlatma yılına göre süzülebilen tek bir uydu katmanı; ayrıca geçmiş uçak ve gemi trafiği yoğunluğu.

- **0.6.5, 13 Aralık 2026.** Sahibi bilinen kablo sayısı 12’den 40’a çıktı: daha fazla operatör açıklaması ve açıklama olmayan yerlerde Wikidata’dan haftalık güncelleme. Starlink konum tahminleri artık otomatik toplanıyor, ama katmanı siz açmadıkça görünmüyor. Siteye dönen ziyaretçiler de her zaman en güncel veriyi görüyor.

- **0.6.4, 13 Aralık 2026.** Yer ve uzay katmanlarının her biri artık verisinin eksik, eski ya da hatalı olup olmadığını açıkça söylüyor; bir de Yeniden dene düğmesi var. Perde arkasında her derleme haritanın indirme bütçesini aşmadığını kontrol ediyor ve yalnızca açıkça listelenmiş dosyalar yayımlanıyor.

- **0.6.3, 13 Aralık 2026.** 23 şehre 3D olarak uçun; veri merkezlerinin çevresindeki binalar OpenStreetMap’teki gerçek yükseklikleriyle görünüyor. piri arama motorları ve yapay zekâ asistanları için de daha okunur hale geldi: kendi verisinden çizilen bir paylaşım görseli ve bir `llms.txt` eklendi.

- **0.6.2, 13 Aralık 2026.** Kablonun sahibi kim: Ayrıntılarda artık bildirilen sahipler, kanıtın türü ve tarihi görünüyor; açıklama kısmi ya da eskiyse bir not da ekleniyor. Şimdilik 12 kablonun sahiplik bilgisi, Google Cloud, Meta, Telxius, Seaborn Networks ve Global Cloud Xchange’in kamuya açık açıklamalarından derlendi.

- **0.6.1, 13 Aralık 2026.** Güvenilir haftalık anlık görüntüler: Boş, bozuk ya da geçen haftaya göre çok daha az kayıtla gelen bir kaynak reddediliyor ve son sağlam kopya yerinde kalıyor. Alt bilgi her kaynağın ne kadar güncel olduğunu gösteriyor. Küre artık ilk açılışta görünüyor; Blue Marble ve arazi görünümleri çalışıyor. Her kaynak artık haritanın üzerinde de anılıyor.

- **0.6, 13 Aralık 2026.** Önce altyapı: Yer olayları, uydular ve trafik katmanları siz açana kadar kapalı ve ancak o zaman yükleniyor. NASA görüntüleri ve arazi verisi piri’nin kendi sunucusuna kuruluyor.

- **0.5, 13 Aralık 2026.** Küre, düz ve perspektif görünümler. USGS’den depremler ve NASA’dan doğa olayları, 30 dakikada bir yenileniyor. İsteğe bağlı uydu konum tahminleri.

- **0.4, 13 Aralık 2026.** Gündüz ve gece haritaları, kabloları sahibine, tedarikçisine ve durumuna göre süzme, geri bildirim düğmesi ve alt bilgide sürüm ile derleme tarihi.

- **13 Aralık 2026.** AfTerFibre’dan Afrika genelinde karasal fiber, her internet değişim noktasından veri merkezlerine çizilen hatlar ve kuantum sonrası sağlamlaştırma.

- **12 Aralık 2026.** İlk herkese açık sürüm: denizaltı kabloları, karaya çıkış istasyonları, veri merkezleri ve internet değişim noktaları, aramayla birlikte.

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
