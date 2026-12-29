---
title: "SSH neden 22 numaralı portta? İnternetin port numaralarının hikâyesi"
author: Mehmet Akcin
language: tr
published: 2026-12-29
updated: 2026-12-29
canonical: https://mehmet.akcin.net/tr/blog/ssh-neden-22-port-hikayeleri/
---

# SSH neden 22 numaralı portta? İnternetin port numaralarının hikâyesi

SSH, 22’yi e-postayla istedi. Web, bir ailenin telefon numarasıyla başladı. BGP peçetelere çizildi. İnternetin en bilinen portları numaralarını böyle aldı.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-29

Temmuz 1995’te Finlandiyalı programcı Tatu Ylonen’in bir numaraya ihtiyacı vardı. Telnet ile FTP’nin yerini alacak bir program yazmıştı ve yayımlamak üzereydi. Telnet 23 numaralı portu, FTP ise 21’i kullanıyordu. [IANA’ya bir e-posta yazıp](https://ssh.com/ssh/port) 22’yi istedi.

E-postaların saatlerine bakılırsa yanıt 14 saatten kısa sürede geldi. Ne komisyon vardı ne de başvuru ücreti. Joyce Reynolds, 22’nin artık onun olduğunu yazdı.

IP adresi paketi doğru makineye götürür. Port numarası da o makineye paketi hangi programa vereceğini söyler. Bu numaraları her hafta güvenlik duvarlarına yazıyoruz ama kimin seçtiğini pek sormuyoruz. Ben de eski listelere dönüp baktım. Bazılarının hikâyesi çok güzel. Bazılarının nedenini ise kimse yazmamış, onları da açıkça söyleyeceğim.

## Önce bir "çar" vardı

Mayıs 1972’de UCLA’de çalışan Jon Postel, bugünkü portların atası olan soket numaraları için birinin resmî bir liste tutmasını [önerdi](https://www.rfc-editor.org/rfc/rfc349.txt). Bu işi yapacak kişiye "çar" dedi ve iki kelimeyle gönüllü oldu: "me ?" Yani "ben mi?"

Aralık ayında yayımlanan liste onu ["soket numaralarının çarı"](https://datatracker.ietf.org/doc/rfc433/) diye anıyordu. Telnet 1, dosya aktarımı 3, uzaktan iş gönderme 5, echo 7, discard 9 numaradaydı.

Hepsi tek sayı, fark ettiniz mi? İlk ARPANET’te bağlantılar tek yönlüydü. Karşılıklı konuşmak için [yan yana iki numara](https://computer.rip/2020-05-20-file-transfer-pseudoprotocol.html) gerekiyordu. TCP iki yönde de çalıştığı için ikinci numaraya gerek kalmadı ama boşluklar listede durdu.

## 21: FTP

FTP işe 3 numarada başladı. Protokol yeniden tasarlanınca iki sürümün bir süre birlikte yaşaması gerekti, yenisine ayrı bir numara verildi. [1977 tarihli listede](https://www.rfc-editor.org/rfc/rfc739.txt) "Eski Dosya Aktarımı" 3’te, "Yeni Dosya Aktarımı" 21’de görünüyor. Eskisi kullanımdan kalktı, yenisini de kimse geri taşımadı.

## 23: Telnet

Telnet’in hikâyesi de aynı. "Eski Telnet" listenin ilk numarası olan 1’deydi, "Yeni Telnet" 23’e yerleşti. İnternetin en eski oturum açma protokolü neden en küçük numarada değil diye merak ettiyseniz, bir zamanlar öyleydi.

## 25: E-posta

E-postanın ilk portu 25 değildi. 1980’de Mail Transfer Protocol’e [57 numara verilmişti](https://www.rfc-editor.org/rfc/rfc772.txt). Postel bir yıl sonra onun daha sade hâli olan SMTP’yi [25 numaralı portla](https://www.rfc-editor.org/rfc/rfc788.txt) yayımladı. O numara da ikinci eldi. 1977’de Distributed Programming System adlı başka bir işe ayrılmıştı.

1983’e gelindiğinde 57, ["özel terminal erişimi"](https://www.rfc-editor.org/rfc/rfc870.txt) için listelenmişti. E-posta o günden beri 25’te.

## 53: DNS

En çok vakit geçirdiğim port bu. [Ekim 1983 listesinde](https://www.rfc-editor.org/rfc/rfc870.txt) 53’ün karşısında Domain Name Server yazıyor. Paul Mockapetris’in [DNS belgesi](https://www.rfc-editor.org/rfc/rfc883.txt) ise Kasım 1983 tarihli. Yani port, protokolden bir ay önce basılmış.

42’de daha eski bir isim servisi vardı. DNS’e neden 53 verildiğini anlatan bir not bulamadım.

## 123: Saat

1983’te 109 ile 123 arası boştu, daha basit bir saat servisi de 37’yi kullanıyordu. David Mills iki yıl sonra [NTP’yi 123 numarayla](https://www.rfc-editor.org/rfc/rfc958.txt) yayımladı.

İngiltere’de saati öğrenmek için telefonda 123 çevrilir. Keşke nedeni bu olsaydı ama Mills’in böyle bir şey söylediğine rastlamadım.

## 110 ve 143: Gelen kutusu

POP2’nin portu 109’du. Marshall Rose 1988’de [POP3’ü](https://www.rfc-editor.org/rfc/rfc1081.html) yazınca bir yandaki kapıya, 110’a yerleşti. IMAP de [1990 listesinde](https://www.rfc-editor.org/rfc/rfc1060.txt) 143’te. Doksanlarda e-posta programı kurduysanız ikisini de hâlâ ezbere biliyor olabilirsiniz.

## 179: BGP

1989’da Cisco’dan Kirk Lougheed ve Len Bosack, IBM’den Yakov Rekhter ile bir IETF toplantısının kafeteryasında oturdu. Bir öğleden sonra yeni bir yönlendirme protokolünü [peçetelere](https://weare.cisco.com/c/r/weare/amazing-stories/amazing-things/two-napkin.html) çizdiler. Peçeteler çöpe gitti ama Cisco fotokopilerini sakladı.

[Belge o yılın haziranında](https://datatracker.ietf.org/doc/html/rfc1105/) TCP 179 portuyla çıktı. Kâğıt olarak ne kullandıklarını biliyoruz, neden 179 aldıklarını bilmiyoruz. İnterneti oluşturan ağlar, nerelere ulaşabildiklerini birbirlerine hâlâ bu port üzerinden anlatıyor.

## 80: Web

Web’in ilk portu 2784’tü. [Jeremy Keith’in anlattığına göre](https://adactio.medium.com/2f2e2224eace) bu, Tim Berners-Lee’nin anne ve babasının telefon numarasının son dört hanesiydi. CERN’deki eski kodda, 80’den yanıt gelmezse eski portu denemesini söyleyen bir satır bile duruyordu.

Peki neden 80? [Mart 1990 listesinde](https://www.rfc-editor.org/rfc/rfc1060.txt) 79 Finger’ın, 81 bir isim sunucusunun. 80 ise listede hiç yok. Boştu, üstelik başkasının anne babasının telefonundan daha kolay akılda kalıyor.

## 443: Güvenli web

HTTPS, [Ekim 1994 listesinde](https://www.rfc-editor.org/rfc/rfc1700.txt) Kipp Hickman adıyla ve mcom.com uzantılı bir adresle karşımıza çıkıyor. Bu, sonradan Netscape olarak tanıdığımız Mosaic Communications’dı. Hickman orada SSL üzerinde çalışıyordu.

Yaygın tahmin, 443’ün sıradaki boş numara olduğu yönünde. Bunu doğrulayamadım. Bugün tarayıcınız bu sayfayı büyük olasılıkla o port üzerinden açtı.

## 22: SSH

Tatu’ya dönelim. Beta sürümünde zaten 22’yi kullanıyordu. Numara boştu ve yerini almak istediği iki protokolün tam ortasındaydı. Böyle bir numaranın yazılıma biraz itibar kazandıracağını da düşünmüştü.

Postel’e yazmaktan çekindiğini de itiraf ediyor. Karşısında internetin temel RFC’lerinin arkasındaki isim vardı. Yine de e-postayı gönderdi. İki gün sonra SSH 1.0 yayındaydı.

## 465 ve 587: Geri dönen port

465, doksanlarda şifreli e-posta için kaydedildi. Sonra kayıt iptal edildi ve numara, Cisco’nun ilgisiz bir protokolüne verildi. Herkesin 587’ye bağlanıp şifrelemeyi sonradan başlatması bekleniyordu.

Pek çok e-posta yazılımı buna uymadı, 465’i kullanmaya devam etti. IETF 2018’de durumu kabullendi. [RFC 8314](https://www.rfc-editor.org/rfc/rfc8314.html) ile 465 yeniden resmî oldu. Belge, aynı numaranın iki işe kayıtlı olmasını "siğil" diye niteliyor.

## 666: Doom

[IANA’nın resmî kaydında](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml?search=666) 666’yı ararsanız "doom Id Software" yazısını görürsünüz. Aynı numarada mdqs adlı daha eski bir servis de var. Kayıtta neden belirtilmemiş. Bence gerek de yok.

## 8080: Yedek

Unix’te 1024’ün altındaki portlar sistem yöneticisine ayrılmıştı. Root yetkisi olmadan bir web sunucusu denemek isterseniz daha büyük bir numara gerekiyordu. [CERN’in sunucu kılavuzu](https://www.w3.org/Daemon/User/Installation/PrivilegedPorts) aralarında 8080’in ve eski 2784’ün de olduğu birkaç numara öneriyordu. 8080, yan yana yazılmış iki 80 gibi. Akılda kalan da o oldu.

## 5353: Evinizin DNS’i

Dizüstü bilgisayarınız hiçbir ayar yapmadan yazıcıyı buluyorsa çoğu zaman 5353 üzerinden multicast DNS kullanıyordur. Yani iki kere 53. İkisi de Apple’da çalışan yazarlar [neden 53’ü kullanmadıklarını](https://www.rfc-editor.org/rfc/rfc6762.txt) anlatmış. Bazı VPN yazılımları 53 numaralı portun bütün trafiğini uzaktaki bir sunucuya gönderiyor. Yazıcınız ise orada değil.

## 6379: Redis

Telefon tuşlarında 6379, MERZ diye okunur. İtalyan televizyon yıldızı Alessia Merz’in soyadı. Redis’i yazan Salvatore Sanfilippo, bunun hakaret sanıldığını ama öyle olmadığını [anlatmıştı](https://news.ycombinator.com/item?id=35893871). Bir arkadaşıyla birlikte Merz’in televizyonda sorulara verdiği rahat yanıtları seviyorlarmış. Bu hâli onlara keyif için kod yazmayı hatırlatıyormuş.

## Kendiniz bakın

Sonraki yıllarda IANA’yı yürüten ICANN’de çalıştım, bu listeleri o yüzden ayrı severim. Bu liste yıllarca iki kişiye emanetti. Jon Postel ile Joyce Reynolds, gelen e-postalara yanıt veriyordu.

Mac ya da Linux kullanıyorsanız terminali açıp `less /etc/services` yazın. Bu numaraların çoğunu orada bulacaksınız. BGP’nin neden 179, DNS’in neden 53 aldığını biliyorsanız ve yazılı bir kaynak gösterebiliyorsanız lütfen bana iletin. Buraya eklerim.

## Kaynaklar

1. [RFC 349 · Proposed Standard Socket Numbers · 1972](https://www.rfc-editor.org/rfc/rfc349.txt)
2. [RFC 433 · Socket Number List · 1972](https://datatracker.ietf.org/doc/rfc433/)
3. [RFC 739 · Assigned Numbers · 1977](https://www.rfc-editor.org/rfc/rfc739.txt)
4. [J. B. Crawford · NCP, FTP](https://computer.rip/2020-05-20-file-transfer-pseudoprotocol.html)
5. [RFC 772 · Mail Transfer Protocol · 1980](https://www.rfc-editor.org/rfc/rfc772.txt)
6. [RFC 788 · SMTP · 1981](https://www.rfc-editor.org/rfc/rfc788.txt)
7. [RFC 870 · Assigned Numbers · 1983](https://www.rfc-editor.org/rfc/rfc870.txt)
8. [RFC 883 · Domain Names · 1983](https://www.rfc-editor.org/rfc/rfc883.txt)
9. [RFC 958 · NTP · 1985](https://www.rfc-editor.org/rfc/rfc958.txt)
10. [RFC 1081 · POP3 · 1988](https://www.rfc-editor.org/rfc/rfc1081.html)
11. [RFC 1060 · Assigned Numbers · 1990](https://www.rfc-editor.org/rfc/rfc1060.txt)
12. [Cisco · The Two-Napkin Protocol](https://weare.cisco.com/c/r/weare/amazing-stories/amazing-things/two-napkin.html)
13. [RFC 1105 · BGP · 1989](https://datatracker.ietf.org/doc/html/rfc1105/)
14. [Jeremy Keith · 2784](https://adactio.medium.com/2f2e2224eace)
15. [RFC 1700 · Assigned Numbers · 1994](https://www.rfc-editor.org/rfc/rfc1700.txt)
16. [Tatu Ylonen · SSH Port](https://ssh.com/ssh/port)
17. [RFC 8314 · 465, 587 · 2018](https://www.rfc-editor.org/rfc/rfc8314.html)
18. [IANA · 666](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml?search=666)
19. [W3C · CERN httpd · Privileged Ports](https://www.w3.org/Daemon/User/Installation/PrivilegedPorts)
20. [RFC 6762 · Multicast DNS · 2013](https://www.rfc-editor.org/rfc/rfc6762.txt)
21. [Salvatore Sanfilippo (antirez) · Hacker News · MERZ](https://news.ycombinator.com/item?id=35893871)
