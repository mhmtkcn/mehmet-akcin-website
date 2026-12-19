---
title: "Yapay zekâ 10 kat hızlanırsa internete ne olur?"
author: Mehmet Akcin
language: tr
published: 2026-12-19
updated: 2026-12-19
canonical: https://mehmet.akcin.net/tr/blog/yapay-zeka-10-kat-hizlanirsa-internet/
---

# Yapay zekâ 10 kat hızlanırsa internete ne olur?

Bir sonraki müşteri bir yapay zekâ ajanı olursa ağlar ve veri merkezleri nasıl değişir? İnternet altyapısıyla geçen yirmi yılı aşkın sürenin ardından aklımdaki on soru.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-19

Bir veri merkezi projesinin haritasını önüme koyup iki ayrı fiber operatörü olduğunu söyleyin. Genellikle ilk sorum şu olur. “İkisi de aynı köprüden mi geçiyor?”

Elad Gil’in [AI 10X acceleration in 2027](https://x.com/eladgil/status/2133665154470683001) yazısını okurken aklıma o köprü geldi. Bir model birkaç haftada gelişebilir. İkinci bir fiber güzergâhı açmak yıllar sürebilir. Elad’ın tahmini gerçeğe biraz olsun yakınsa bu hız farkıyla ne sıklıkta karşılaşacağız?

Yirmi yılı aşkın süredir DNS, anycast, içerik dağıtımı ve küresel ağlarla uğraşıyorum. 2027’ye girerken aklımda on konu var.

## 1. Müşteriler hiç uyumazsa yoğun saatler ne olur?

Bir şehrin trafik grafiğine bakıp orada hayatın nasıl aktığını az çok anlayabiliyorduk. İnsanlar eve gelir, maç izler, oyun oynar, sonra uyurdu.

Şimdi gece boyunca araştırma yapan, kod yazan, API çağıran ve birbirinin işini kontrol eden milyonlarca ajan düşünün. Bazı işler kapasitenin ucuz olduğu saatlere kayabilir. Bazıları da biri varsayılan saati gece yarısı seçtiği için aynı anda başlayabilir.

En çok merak ettiğim, trafiğin zirve yaptığı saatin nasıl değişeceği. Çünkü ağın kapasitesini o saate göre planlıyoruz.

## 2. Çıkarım nerede yapılmalı?

Bir modeli kullanıcılarından binlerce kilometre ötede eğitebilirsiniz. Ama her cümleden sonra biraz fazla bekleyen bir sesli asistanla konuşmayı deneyin. İşlemin nerede yapıldığı bir anda önem kazanıyor.

İçerik dağıtımında benzer bir sorunla karşılaştık. Popüler içeriği kullanıcıya yaklaştırdık. Önbellekteki video biri isteyene kadar diskte bekleyebilir. Çıkarım içinse talep geldiği anda işlem gücü gerekir.

Büyük tesislerle küçük bölgesel merkezlerin birlikte çalışacağını düşünüyorum. GPU’yu kullanıcıya yaklaştırmadan önce bekleme süresinin ne kadarının ağdan, kuyruktan ve modelden kaynaklandığını ölçerim.

## 3. İki operatör aynı noktada devre dışı kalabilir

Köprüye dönelim. Farklı operatörlerden aldığınız iki devrenin kabloları aynı kanaldan geçebilir. Tek bir kazı ikisini de kesebilir. Aralarındaki mesafe yüzlerce kilometre olan iki bina bile aynı fiber hattının bir bölümüne bağımlı olabilir.

Araziyi almadan önce gerçek güzergâhları, denizaltı kablolarının karaya çıktığı noktaları, internet değişim noktalarını, doğrudan trafik alışverişi yapabileceğim ağları ve bir hat kesilirse kalan kapasiteyi görmek isterim.

## 4. Yeni veri merkezi pazarları bizi şaşırtabilir

Elektrik, soğutma, arazi ve tesise enerji vermek için gereken süre, yatırımın nerede anlamlı olduğunu değiştirebilir. Latin Amerika, Orta Doğu, Afrika ve Orta Asya’da fırsatlar görüyorum.

Ucuz elektrik dikkatimi çeker. Ardından elektriğin ne zaman sağlanacağını, tesisi kimin işleteceğini, kuralların ne kadar öngörülebilir olduğunu ve hangi ağların tesise ulaşabildiğini sorarım.

Her ülke küresel yapay zekâ ekonomisinin hangi alanında özellikle iyi olabileceğini düşünmeli.

## 5. Bir sonraki müşteriniz sitenize hiç uğramayabilir

Bir geliştiricinin bir ajandan şunu istediğini düşünün.

> Uygulamamı beş ülkede devreye al. Gecikmeyi düşük tut. Bir merkez devre dışı kalırsa hizmet devam etsin. Aylık maliyet 10.000 doların altında kalsın.

Ajan hangi sunucuların müsait olduğunu bulabilir mi? Gecikmeyi karşılaştırıp bant genişliği maliyetini hesaplayabilir ve onaylanan bütçeyle bir sunucu açabilir mi? Sunucuyu kapattığında ücretin de durduğunu doğrulayabilir mi?

Yıllardır sitelerimizi insanların rahatça gezebileceği, arama motorlarının kolayca dizine ekleyebileceği şekilde tasarlıyoruz. Bugün bir ajana dokümantasyonu verip nerede takıldığını izlerdim.

## 6. Kesintinin ilk dakikalarından başlardım

Tek bir fiber kesintisi yüzlerce alarma, rota değişikliğine ve müşteri bildirimine yol açabilir. İyi bir asistan olayları zaman sırasına koyup etkilenen rotaları geçmiş vakalarla karşılaştırabilir ve en olası açıklamanın dayanaklarını mühendise gösterebilir.

Önce çözdüğümüz olaylarla denerdim. Son raporu gizler, yalnızca ilk dakikalarda elimizdeki bilgileri verirdim. Nedeni ne sıklıkta doğru buluyor? Daha önemlisi, yanıldığında ne kadar ikna edici konuşuyor?

Canlı bir ağda değişiklik yapmasına izin vermeden önce bu soruların yanıtını isterdim.

## 7. Ajana kim yetki verdi?

Yazılım üretme hızımız, onu inceleme ve bakımını yapma hızımızı geçebiliyor. Ajanlar, gece üçte telefonu çalan mühendisin işine yeni sorular ekliyor.

Bir rota değiştiyse işlemi hangi kimliğin yaptığını, kimin yetki verdiğini, kararda hangi bilgilerin kullanıldığını ve erişimi nasıl iptal edeceğimi bilmek isterim. Olayı sonradan adım adım inceleyebileceğim bir kayıt da gerekir.

## 8. Tecrübe sorduğunuz soruları değiştirir

Son zamanlarda kod yazmaya, modelleri denemeye ve açık kaynak projelerine katkıda bulunmaya daha çok vakit ayırıyorum. Mühendisliği ne kadar sevdiğimi unutmuşum.

Yapay zekâ bir öğleden sonra çok sayıda satır yazabilir. Büyük bir yönlendirme sorunu yaşamış mühendis hangi arızayı test edeceğini bilir. Veri merkezi işletmecisi fizibilite raporunda hangi tarihi sorgulayacağını bilir. Girişimci de teknik açıdan etkileyici bir ürünün ticari açıdan berbat olabileceğini bilir.

Önümüzdeki on yılın en ilginç yapay zekâ girişimcilerinden bazıları bugün başka bir sektörde 20 veya 30 yıllık tecrübeye sahip olabilir.

## 9. Yeniden acemi olmaya alışıyorum

Elad’ın bir gözlemi aklımda kaldı. Yapay zekâyı her gün kullananlarla ara sıra deneyenlerin neyin mümkün olduğuna dair fikirleri birbirinden çok farklı olabiliyor.

Bir model bir işi başaramadığında testi saklamak istiyorum. Birkaç ay sonra tekrar deneyebilirim.

2027 planım basit. Her hafta bir şey üretmek, gerçek kullanıcılarla denemek, açık kaynağa katkıda bulunmak, sorunu anlamaya daha çok vakit ayırmak ve işe yaramayan denemeleri daha erken bırakmak.

## 10. Yazılım ve inşaat farklı hızlarda ilerler

Veri merkezi yatırımcısı hâlâ trafo beklerken bir ekip yeni bir model çıkarabilir. Denizaltı kablosu döşemek, iletim hattı kurmak veya büyük bir kampüse enerji vermek yıllar alabilir.

Bence en ilginç mühendislik sorularından bazıları bu zaman farkından doğacak. Hangi işleri başka yere taşıyabiliriz? Bugün nerede boş kapasite var? Önce hangi fiziksel engeli kaldırmaya değer?

## Merakım neden hâlâ canlı?

DNS kök sisteminin anycast ile yaygınlaşmasından içerik dağıtımına ve bulut bilişime kadar her yeni dönemde, birkaç yıl önce yatırımını savunmanın zor olduğu altyapılara ihtiyaç doğduğunu gördüm.

Yapay zekâ için kurduklarımızın bir kısmı atıl kalacak. Bugün gözden kaçırdığımız bazı yerlerde ise tam da ihtiyacımız olan kapasitenin eksikliğini hissedeceğiz.

Bu sektörde yirmi yılı geride bıraktım. Hâlâ sabah erkenden kalkıp kod yazıyor, birkaç ay önce yapamadığım şeyleri deniyorum. Bu bile bana önemli bir değişim yaşadığımızı söylüyor.

**İnternet, bilgiyi dünyanın her yerinden erişilebilir kıldı. Yapay zekâ aynı şeyi zekâ için yapabilir.**

Bir yerlerde birinin hâlâ nehri geçmek için ikinci bir yol bulması gerekiyor.

*Bu yazıya ilham veren [AI 10X acceleration in 2027](https://x.com/eladgil/status/2133665154470683001) makalesi için Elad Gil’e teşekkür ederim.*

## Kaynaklar

1. [Elad Gil, “AI 10X acceleration in 2027”](https://x.com/eladgil/status/2133665154470683001)
