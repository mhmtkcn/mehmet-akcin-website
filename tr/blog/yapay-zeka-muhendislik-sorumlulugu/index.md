---
title: "Yapay zekâ kod yazabilir. Sonuçların sorumluluğunu üstlenemez."
author: Mehmet Akcin
language: tr
published: 2026-12-28
updated: 2026-12-28
canonical: https://mehmet.akcin.net/tr/blog/yapay-zeka-muhendislik-sorumlulugu/
---

# Yapay zekâ kod yazabilir. Sonuçların sorumluluğunu üstlenemez.

Gerçek bir yönlendirme testinin yapay zekâ çağında mühendislik muhakemesi, kanıt ve sorumluluk hakkında öğrettikleri.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-28

Son birkaç haftadır açık kaynak yazılım geliştirme çalışmalarımı hızlandırmak için yapay zekâdan yararlanıyorum. Çıkardığım en önemli ders, yapay zekânın ne kadar çok kod yazabildiği değil. Kod yazmak artık darboğaz olmaktan çıktığında mühendislik muhakemesinin ne kadar önemli hâle geldiği.

Kariyerime mühendis olarak başladım, daha sonra CEO oldum. Yeniden yazılım geliştirmeye daha fazla zaman ayırmak bana yıllar önce öğrendiğim bir şeyi hatırlattı: İnternet, yazdığınız kodun ne kadar etkileyici göründüğüyle ilgilenmez. Bir şeyler ters gittiğinde çalışıp çalışmadığıyla ilgilenir.

## On beş pull request ve daha ilginç bir test

Yakın zamanda yapay zekâ destekli bir bakım çalışmasında GitHub hesabımdaki, fork’lar da dâhil olmak üzere, 44 deponun envanterini çıkardık. Güvenlik ve dayanıklılığı artırmaya yönelik 15 pull request birleştirildi. Bu sayı yapılan değişikliklerin sayısıdır; ayrı ayrı tespit edilmiş güvenlik açıklarının sayısı veya tüm depoların artık güvenli olduğu iddiası değildir.

En ilginç çalışmalardan biri, açık kaynak yönlendirme yazılımım [Sancak](https://github.com/mhmtkcn/sancak) için ayrı bir birlikte çalışabilirlik testiydi. Bir fonksiyonun beklenen değeri döndürdüğünü gösteren birim testinden fazlasını istiyordum. Gerçek bir BIRD yönlendiricisinin kimlik doğrulamalı IPv6 BGP oturumu kurmasını, duyurulan prefix ve next hop bilgisini öğrenmesini, BGP hold timer dolmadan BFD aracılığıyla arızayı algılamasını görmek istiyordum. Ardından oturumun yeniden kurulmasını.

İlk laboratuvar testi başarısız oldu. Beklenen arıza algılama kaydı, kontrol için ayrılan sürenin tam sonunda ortaya çıktı. Kontrol süresini hold timer’ın oldukça altında kalacak şekilde düzelttik ve arıza ile toparlanma testinin tamamını tekrar çalıştırdık. İzole BIRD laboratuvarı, Go testleri, race kontrolleri, vet ve bağımlılık denetimi [pull request birleştirilmeden önce](https://github.com/mhmtkcn/sancak/pull/12) başarılı oldu. Bu çalışma, üretim yönlendirme sistemlerinde değil, geçici bir CI ortamında gerçekleştirildi.

Gerçekten önemli davranışı sınamayan yüz başarılı birim testindense böyle bir örneği daha değerli buluyorum.

## Yapay zekâ destekli mühendislikten beklentim

Bir değişikliği kabul etmeden önce giderek daha sık sorduğum dört soru var:

- **Neyi düzeltiyoruz?** Kod yazmadan önce gerçek problemi ve değişiklikten sonra beklenen davranışı tanımla.

- **Ne bozulabilir?** Bağımlılıkları, hata senaryolarını ve değişikliğin kapsamını anla. Problemi çözen en küçük düzeltmeyi yap.

- **Çalıştığını nereden biliyoruz?** Birleştirilecek sürümün test kanıtlarına bak. Mümkün olduğunda gerçek bileşenleri ve işlerin ters gittiği senaryoları da sına.

- **Sonuçların sorumluluğu kime ait?** Projenin katkı kurallarına uy, gerektiğinde yapay zekâ desteğini belirt ve değişikliği sürdürmeye, geri almaya veya onarmaya hazır ol.

Bazen doğru sonuç, değişikliği birleştirmemektir. Bir bağımlılık için yayımlanmış düzeltme yoksa veya önemli bir platform testi tamamlanmadıysa, işi bitmiş gibi göstermektense pull request’i açık tutmayı tercih ederim. CI testlerinin yeşil olması tek başına üretime hazır olunduğunun belgesi değildir.

## Mühendislikten liderliğe

Bunun şirket yönetimi için de geçerli olduğunu düşünüyorum. Yapay zekâ bir teklif, analiz, sistem değişikliği veya karar notu hazırlamanın maliyetini azaltıyor. Ancak varsayımları anlamak, kanıtları sorgulamak ve sorumluluğu netleştirmek hâlâ gerekiyor.

Bir altyapı şirketinde yanlış kararın bedeli çoğu zaman başka bir yerde ortaya çıkar: bağlantı kuramayan bir müşteri, sabahın üçünde görev başında olan bir mühendis veya olması gerekenden daha geç toparlanan bir ağ.

Yapay zekâyı bizi daha iyi hâle getirdiği her yerde güçlü biçimde kullanmak istiyorum. Ama sistemlerin sorumluluğunu taşıyan insanların düşünmeye daha az değil, daha fazla zamanı olsun istiyorum.

2027’de hedefim en çok kodu üretmek değil. Faydalı şeyler geliştirmek, onları daha güvenilir kılmak ve onlara bağımlı insanların güvenini kazanmak.

Yapay zekâ kod yazabilir. Yayımladığımız yazılımın sorumluluğu hâlâ bize aittir.

## Kaynaklar

1. [Sancak](https://github.com/mhmtkcn/sancak)
2. [BIRD interoperability lab and CI evidence](https://github.com/mhmtkcn/sancak/pull/12)
