---
title: "Bir mühendis ve CEO olarak en sevdiğim Claude becerileri"
author: Mehmet Akcin
language: tr
published: 2026-12-20
updated: 2026-12-20
canonical: https://mehmet.akcin.net/tr/blog/favori-claude-skillerim/
---

# Bir mühendis ve CEO olarak en sevdiğim Claude becerileri

GPU kümesi için şehir seçerken de bir siteyi yayına hazırlarken de Claude’da kullanmak isteyeceğim beş beceri var.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-20

Birçoğunuz gibi ben de Claude, ChatGPT, Gemini ve Grok arasında gidip geliyorum. Bazen aynı gün içinde birkaç kez. Dördünü de severek kullanıyorum. Birkaç haftada bir öyle bir yenilik geliyor ki çalışma şeklimi tekrar düşünüyorum.

Hangisi en iyi diye düşünmeyi bıraktım. Artık her birinden nasıl daha iyi yararlanabileceğimi merak ediyorum.

Bu ayın başında [Her Hafta Kullandığım 5 Yapay Zekâ Skill’i](https://mehmet.akcin.net/tr/blog/kullandigim-yapay-zeka-skilleri/) hakkında yazdım. Şimdi de her platform için favorilerimi paylaşmak istiyorum. Claude ile başlayayım.

## 1. Skill Creator

Tek bir beceri yükleyecekseniz buradan başlayın.

Bir yapay zekâ asistanına aynı şeyi üçüncü kez anlatırken kendime soruyorum. Bunu bir kez yazıp saklasam? Bir iş teklifini nasıl değerlendiririm, kod incelemesinde nelere bakılmasını isterim, hatta e-postalarımı nasıl yazarım?

[Skill Creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator) bu talimatları tekrar kullanabileceğim bir hale getiriyor. Yirmi yılı aşkın mühendislik hayatımdan sonra kendi beynimin dokümantasyonunu yazıyor olmak biraz komiğime gidiyor.

## 2. Kendi danışma kurulum

Bunu kendim için hazırladım. Şirket yönetirken insan bazen yalnız kalıyor. Çevrenizdekilerin farklı düşünmek için çok iyi nedenleri olabilir. Karar vermeden önce hepsini duyma fırsatı her zaman olmuyor.

Bu yüzden altı sanal danışmana ayrı görevler verdim.

- Benjamin Graham finansal varsayımlarımı sorguluyor.

- Mimar Sinan mühendislik sınırlarını inceliyor.

- San Martín büyüme fırsatlarını arıyor.

- Inca Garcilaso müşterinin gözünden bakıyor.

- Juscelino Kubitschek bunu nasıl hayata geçireceğimizi soruyor.

- Santander insanları, kültürü ve güveni düşünüyor.

Farklı dönemlerden, disiplinlerden ve coğrafyalardan isimleri bilerek seçtim. Kendi aralarında anlaşamıyorlar. Bazen de hepsi birden bana karşı çıkıyor. Genellikle en ilginç sohbetler bunlar oluyor.

## 3. İlk ilkelerden düşünmek

Ağlar, veri merkezleri ve son zamanlarda yapay zekâ çıkarımı üzerine çok düşünüyorum. Altyapı tartışmalarının hemen hepsinde yıllar önce birinin yaptığı, diğerlerinin de devraldığı varsayımlar var.

> Latin Amerika’daki bir sonraki GPU kümemizi nereye kuralım?

Şehirleri konuşmadan önce talebin nereden geldiğini, kaç milisaniyenin gerçekten fark yarattığını, ne kadar elektrik gücü bulunduğunu, bağlantı maliyetini ve kapasitenin parasını kimin ödeyeceğini bilmek istiyorum.

Bu beceri bildiklerimle inandıklarımı ayırmamı sağlıyor. En sevdiğim talimatlardan biri çok basit.

> Bir şeyin gerçekleştiğine dair kanıt bulamıyorsan bana kanıt bulamadığını söyle. Hiç gerçekleşmediği sonucuna varma.

Şirket yönetirken bu ayrım çok önemli.

## 4. Web App Testing

Yeniden yazılıma daha fazla zaman ayırıyorum. [Piri](https://piri.akcin.net/) ve [Menzil](https://miami.akcin.net/mtr/) gibi projeler üretmeyi ne kadar sevdiğimi hatırlattı. Benim bilgisayarımda kusursuz çalışan bir şeyin başkasında çalışmadığını öğrenmekten ne kadar hoşlanmadığımı da.

Web uygulaması geliştirenlere Anthropic’in [Web App Testing](https://github.com/anthropics/skills/tree/main/skills/webapp-testing) becerisini incelemelerini öneririm. Yerelde çalışan uygulamayı Playwright ile test ediyor. Yayından önce şunlara bakmasını isterdim.

- Küçük ekranda menüler çalışıyor mu?

- API yanıtı 15 saniye gecikirse ne oluyor?

- Uygulama faresiz kullanılabiliyor mu?

- Gösterilecek veri yoksa ekranda ne çıkıyor?

- Tarayıcının geri düğmesi beklendiği gibi çalışıyor mu?

Yapay zekâ yazılım geliştirmeyi epey hızlandırdı. Testleri de aynı ölçüde hızlandırmak istiyorum.

## 5. Website Security Check

Bunu ben geliştirdiğim için biraz taraflıyım.

İnsanların bir öğleden sonra içinde site yapıp yayına aldıklarını görüyorum. Harika bir şey. Aklınıza gelen fikri akşam yemeğinden önce çalışan bir ürüne dönüştürebiliyorsunuz. Peki yayından önce güvenliği kim kontrol ediyor?

Bu soru aklıma takılınca ücretsiz ve açık kaynaklı [Website Security Check](https://github.com/mhmtkcn/site-launch-check) becerisini geliştirdim. HTTP güvenlik başlıklarını, çerez ayarlarını, özel sayfaları ve dağıtım sürecini gözden geçirmeye yardımcı oluyor.

Sorunun nasıl giderileceğini, değişikliğin neyi bozabileceğini ve sonucunu nasıl doğrulayacağımızı anlatmasını istedim. Birine sorunu olduğunu söylemek işin kolay kısmı.

Hem Claude hem OpenAI için hazırladım. Başlıkları kontrol eden araç yerel olarak çalışıyor ve API anahtarı gerektirmiyor. [Claude için indir (ZIP)](https://github.com/mhmtkcn/site-launch-check/raw/main/website-security-check-claude.zip)

## Herkese bir önerim var

En az bir beceriyi kendiniz yazın.

İyi yapmayı öğrenmek için on, belki yirmi yıl harcadığınız bir işi düşünün. Bugün neredeyse hiç düşünmeden yaptığınız bir şeyi. Şimdi tam olarak nasıl yaptığınızı yazmayı deneyin.

Muhtemelen sandığınızdan çok daha fazlasını bildiğinizi ve bazı varsayımlarınıza tekrar bakmanız gerektiğini fark edeceksiniz.

Bir yapay zekâ asistanına nasıl düşündüğümü öğretmek için beceriler yazmaya başladım. Bu süreçte kendi düşünme şeklim hakkında epey şey öğrendim.

Sırada en sevdiğim ChatGPT becerileri var. Claude için yazdığınız ve gerçekten her gün kullandığınız bir beceri varsa [X](https://x.com/mhmdatx) veya [LinkedIn](https://www.linkedin.com/in/mehmet) üzerinden duymak isterim.

## Kaynaklar

1. [Skill Creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator)
2. [Web App Testing](https://github.com/anthropics/skills/tree/main/skills/webapp-testing)
3. [Website Security Check](https://github.com/mhmtkcn/site-launch-check)
