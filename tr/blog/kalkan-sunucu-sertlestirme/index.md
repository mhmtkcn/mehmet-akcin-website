---
title: "Kalkan ve Yıllardır Biriktirdiğim Araç Kutusu"
author: Mehmet Akcin
language: tr
published: 2026-12-12
updated: 2026-12-12
canonical: https://mehmet.akcin.net/tr/blog/kalkan-sunucu-sertlestirme/
---

# Kalkan ve Yıllardır Biriktirdiğim Araç Kutusu

Yıllardır kendi sunucularımda çalıştırdığım betikleri ve küçük araçları yayımlıyorum. En yenisi Kalkan: SSH’ı ve güvenlik duvarını kontrol eden, plan çıkaran ve siz konsoldan onaylayana kadar hiçbir şeyi değiştirmeyen temkinli bir sıkılaştırma aracı.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-12

## Kısaca

- **Bu araçlar neden var?** Yıllardır kendi sunucularımda çalıştırdığım betik ve küçük programlarla dolu bir klasör tutuyorum. Şimdi onları toparlayıp ücretsiz ve açık kaynak olarak yayımlıyorum, başkaları sıfırdan yazmak zorunda kalmasın diye.

- **En yenisi Kalkan.** Linux ve BSD sunucular için temkinli bir sıkılaştırma aracı. SSH ve güvenlik duvarı kurulumunuzu kontrol eder, bir plan çıkarır ve siz konsoldan onay verene kadar hiçbir şeyi değiştirmez.

- **Artık sekiz araç var.** Her biri tek bir iş yapıyor ve adını Osmanlı tarihinden alıyor. [Ana sayfamda](https://mehmet.akcin.net/tr/) her birinin bir isteğin yolunda nerede durduğunu görebilirsiniz.

- **Kalkan henüz çok yeni.** 0.1 sürümü deneysel. Önemli bir sistemden önce bir test makinesinde deneyin.

Bir süre sunucu yönetmiş herkesin o klasörü vardır: yeni bir makineye güvenmeden önce üzerine kopyaladığınız betikler. Benimki yıllar boyunca ağ ve sunucu işletirken büyüdü. Bir kısmı zekice, çoğu sıkıcı, ama her parçası bir gün bir şey bozulduğu için var.

Bir betik klasörü sadece onu yazan kişinin işine yarar. Son zamanlarda benimkileri gerçek araçlara dönüştürüyorum: her biri tek program, belgelenmiş, test edilmiş ve lisanslı, herkes alıp kullanabilsin diye. Ferman ve Peyk DNS işini görüyor, Zamantp saati tutuyor, Sancak rotaları duyuruyor, Menzil yolu çiziyor, PQ Ready kilidi kontrol ediyor, Hekim sunucuları yamalı tutuyor, Bekchi de ev ağını gözlüyor. Kalkan bunların en yenisi.

## Neden bu isim?

Kalkan tek başına bir savaşı kazanmaz. İlk darbeyi karşılar ki arkasındaki kişi işine devam edebilsin. Bu aracın işi de bu: biri denemeden önce sunucudaki kolay kapıları kapatmak.

## Ne yapıyor?

- **Bakar.** `kalkan audit`, SSH sunucunuzun gerçekten kullandığı ayarları okur, bir güvenlik duvarının çalışıp çalışmadığına bakar ve ilgilenmeniz gerekenleri listeler. Sadece okur, hiçbir şeyi değiştirmez.

- **Planlar.** Bir profil seçersiniz: dengeli, sıkı ya da küçük bir JSON dosyasındaki kendi ayarlarınız. Kalkan tam olarak neyi değiştireceğini yazar. Sunucuları yönettiğiniz ağları verirseniz, plana SSH’a sadece o ağlardan erişilmesine izin veren bir güvenlik duvarı kuralı da eklenir.

- **Sadece siz konsoldayken değiştirir.** Uygulamak için root yetkisi, açık bir onay ve SSH’a bağlı olmayan bir konsolunuz olduğuna dair beyanınız gerekir. Kalkan SSH yapılandırmasının yedeğini alır, yenisini yazmadan önce `sshd` ile kontrol eder ve SSH’ı sizin yerinize asla yeniden başlatmaz. Geri almak tek komut.

## Neden bu kadar temkinli?

Bir sunucuyu kaybetmenin en hızlı yolu, SSH’ı bir SSH oturumunun içinden sıkılaştırmaktır. Klasik bir hatadır ve bunu kolaylaştıran bir sıkılaştırma aracı, hiç olmamasından daha kötüdür. Kalkan bu yüzden sizi dışarıda bırakmamak üzerine kurulu. Keyboard-interactive girişe dokunmaz, çünkü çok faktörlü kimlik doğrulama çoğu zaman onunla çalışır. Ayarlarını dosyanın başında açıkça işaretlenmiş tek bir blokta tutar, böylece görebilir ve kaldırabilirsiniz. Ve neyi kontrol etmediğini açıkça söyler; olduğundan daha kesin görünen bir puan vermez.

Güvenlik duvarı kuralı da aynı mantıkla çalışır. Kendi tablosunda durur, mevcut kurallarınıza dokunmaz, bir sonraki yeniden başlatmaya kadar geçerlidir ve o tabloyu ancak Kalkan’ın kendi makbuzu tekrar kaldırabilir.

## Kuantum bilgisayarlara hazır mı?

Kalkan kendi başına şifreleme yapmaz ve ağ bağlantısı kurmaz; yani içinde bir kuantum bilgisayarın kırabileceği bir şey yok. Henüz yapmadığı şey, SSH sunucunuzun post-kuantum anahtar değişimi sunup sunmadığını kontrol etmek; örneğin yeni OpenSSH sürümlerindeki `mlkem768x25519-sha256`. Eklediğim sıradaki kontrol bu.

## Deneyin

```
git clone https://github.com/mhmtkcn/kalkan
cd kalkan && go build -trimpath -o kalkan ./cmd/kalkan
sudo ./kalkan audit
```

Son satır sadece okur. Kalkan; Ubuntu, Debian, RHEL, Rocky Linux, AlmaLinux, FreeBSD ve OpenBSD’yi hedefliyor ve Apache-2.0 lisansıyla [github.com/mhmtkcn/kalkan](https://github.com/mhmtkcn/kalkan) adresinde. 0.1 sürümü deneysel ve bu sistemlerin hepsinde henüz tam olarak test edilmedi; lütfen önce bir sunucunun kopyasında çalıştırın.

Bunları yayımlamamın bütün amacı bu. Biri size bir hafta sonu kazandırırsa, değmiş demektir. Bir şey bozulursa ya da araç olmayı hak eden kendi betiğiniz varsa, bir issue açın veya bana [X](https://x.com/mhmdatx) ya da [LinkedIn](https://www.linkedin.com/in/mehmet) üzerinden ulaşın.

## Kaynaklar

1. [Kalkan on GitHub](https://github.com/mhmtkcn/kalkan)
2. [OpenBSD manual: sshd_config, including Match blocks and authentication options](https://man.openbsd.org/sshd_config)
3. [nftables, the Linux packet filtering framework](https://netfilter.org/projects/nftables/)
4. [OpenBSD manual: pf.conf](https://man.openbsd.org/pf.conf)
5. [CIS Benchmarks, OS-specific hardening guidance](https://www.cisecurity.org/cis-benchmarks)
6. [PQ Ready, a post-quantum readiness checker](https://pq.akcin.net)
