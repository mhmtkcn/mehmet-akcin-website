---
title: "Nabız: Sunucunun Nabzını Tutmak"
author: Mehmet Akcin
language: tr
published: 2026-12-13
updated: 2026-12-13
canonical: https://mehmet.akcin.net/tr/blog/nabiz-linux-saglik-bekcisi/
---

# Nabız: Sunucunun Nabzını Tutmak

Hekim sunucularımı yamalı tutuyor. Nabız ise nabzı tutan el: işlemciyi, belleği, diskleri, bant genişliğini ve servisleri izleyen, bir şey ters gittiğinde ve düzeldiğinde Slack’ten haber veren küçük bir bekçi.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-13

## Kısaca

- **Nedir?** Nabız, Linux sunucular için küçük, açık kaynak bir bekçi. Tek bir Go dosyası; yalnızca standart kütüphane, merkezi sunucu yok, telemetri yok.

- **Neyi izler?** İşlemci, bellek, swap, disk alanı ve inode’lar, bant genişliği, systemd servisleri, kaynak baskısı, eksik bağlama noktaları ve ağ hataları. SMART/NVMe, NVIDIA GPU, sıcaklık ve ECC kontrolleri isteğe bağlıdır.

- **Nasıl haber verir?** 0.3 sürümünde Slack, JSON webhook, e-posta ve SNMPv3 inform; 0.4 geliştirme dalında ayrı kuyruklar, Teams ve isteğe bağlı SNMPv3 trap. Bağımsız HTTPS heartbeat alıcısı sunucunun erişilemediğini fark edebilir.

- **Sakin olacak şekilde tasarlandı.** Kullanım uyarıları varsayılan olarak üst üste üç ölçüm bekler; kritik durumlar hemen bildirilir. Düzelme için daha düşük bir değer gerekir.

- **Kuantum sonrası uyarılar.** HTTPS ve örtük TLS kullanan SMTP, TLS 1.3 üzerinden hibrit ML-KEM sunar. Katı mod bunu zorunlu kılar; klasik SNMPv3 açıkça etkinleştirilmelidir ve katı modda reddedilir.

Hatırladığım her kesinti sessizce başladı. Hafta sonu dolan bir disk, her zamankinden biraz hızlı büyüyen bir log, gece üçte ölen ve müşteriler fark edene kadar kimsenin görmediği bir servis. Makine biliyordu. Sadece kimseye söyleyecek yolu yoktu.

Büyük izleme sistemleri bunu iyi çözüyor; zaten Zabbix, Nagios ya da Prometheus kullanıyorsanız kullanmaya devam edin. Ama hepsi merkezi bir sunucu istiyor ve küçük makineler, test sunucuları, tek seferlik sanal makineler çoğu zaman hiç eklenmiyor. Herhangi bir Linux sunucuya bir dakikada kurabileceğim, kendi hayati belirtilerini izleyen ve zaten okuduğum bir kanalda konuşan bir şey istedim. Barındırılacak bir şey yok, dışarıya veri gönderen bir şey yok. Ben de Nabız’ı yazdım.

## Neden bu isim?

Hekim, herhangi bir tahlilden önce ilk olarak nabza bakar; çünkü nabız birkaç saniyede ciddi bir sorun olup olmadığını söyler. Hekim zaten sunucularımı yamalı tutuyor. Nabız ise bileği tutan el. Ailenin geri kalanına katılıyor: Ferman, Peyk, Zamantp, Sancak, Hekim ve Kalkan.

Bir diskin kötü bir saati. Tek bir sıçrama kimseyi uyandırmaz: uyarı için üst üste üç ölçümün %80’in üzerinde olması gerekir. %95’i geçmek anında kritiktir. “Düzeldi” mesajı ise değer %75’in altına inene kadar bekler; böylece çizginin etrafında gidip gelen bir değer kanalı doldurmaz.

## Bir şeyin ters gittiğine nasıl karar verir?

İzlemenin zor kısmı ölçmek değil, birini ne zaman rahatsız edeceğine karar vermek. Çok sık haber verirseniz insanlar kanalı sessize alır; çok geç verirseniz bir anlamı kalmaz. Nabız, hepsi ayar dosyasında duran üç sayı kullanır:

- **%80’de uyarı**, ama ancak üst üste üç ölçümden sonra. İşlemciyi bir dakika dolduran bir yedekleme işi haber değildir.

- **%95’te kritik**, hemen. %96 dolu bir disk ikinci bir görüşe ihtiyaç duymaz.

- **%75’in altında düzeldi.** 75 ile 80 arasındaki boşluk bilerek bırakıldı. O olmasa %80 civarında gezinen bir değer bütün öğleden sonra “uyarı, düzeldi, uyarı, düzeldi” yazardı.

Sorun sürdüğü sürece dakikada bir değil, saatte bir hatırlatma gelir. Bir ölçüm başarısız olursa, örneğin okunamayan bir disk varsa, bu sağlıklı değil arıza sayılır. Sessizlik “kontrol edemedim” değil, “her şey yolunda” anlamına gelmeli.

# ops-alerts

**UYARI · edge-mia-01 üzerinde disk /**`disk / %86 dolu (üst üste 3 ölçüm ≥ %80)`10:07

**KRİTİK · edge-mia-01 üzerinde disk /**`disk / %96 dolu`10:09

**HATIRLATMA · hâlâ kritik**`disk / %95 dolu, ilk uyarıdan bu yana 1 saat`11:09

**DÜZELDİ · edge-mia-01 üzerinde disk /**`disk / %73 dolu`11:24

Kanalda nasıl göründüğü (örnektir). Başladığında bir mesaj, kötüleşirse bir mesaj, sürdüğü sürece saatte bir hatırlatma, bittiğinde bir mesaj.

## İki çalışma şekli

`nabiz check` yaklaşık bir saniye arayla iki ölçüm alır, bulduğunu yazar ve çıkar. Hiçbir şey göndermez, hiçbir şeyi değiştirmez; her makinede denemesi güvenlidir. `nabiz watch` ise sürekli çalışan hâli: yetkisiz bir systemd servisi olarak çalışır, her durum değişikliğini journal’a yazar ve uyarıları gönderir.

O makinede neyin önemli olduğunu siz söylersiniz: hangi diskler, hangi ağ bağlantıları ve hızları, hangi servisler. Varsayılan olarak yalnızca kök dosya sistemini izler. Örneğin `"interfaces_mbps": {"eth0": 10000}` 10 Gbps’lik bir bağlantının iki yönünü de izler, `"services": ["nginx.service"]` ise nginx’i.

## Düzeltebildiği tek şey ve neden kapalı?

Sürekli çalışan bekçi yetkisizdir ve dosya silmez. Ayrı ve isteğe bağlı root yetkili systemd zamanlayıcısı, journal dosya sisteminin kritik dolulukta olduğunu doğrularsa 14 günden eski arşivlenmiş journal dosyalarını saatte en fazla bir kez temizleyebilir. Doluluğu yeniden ölçer ve sonucu bildirir. Rastgele dosya silmez, servisleri veya sunucuyu yeniden başlatmaz.

Yardımcı servis varsayılan olarak kapalıdır ve deneme modunda çalışır. Gerçek temizliği açmadan önce denetim kayıtlarının saklama kurallarını kontrol edin ve geçici bir sanal makinede deneyin.

## Kuantum bilgisayarlara hazır mı?

HTTPS ve örtük TLS kullanan SMTP için anahtar değişimi kuantum sonrasına hazır olacak şekilde tasarlanmıştır; kimlik doğrulamanın tamamı için aynı şey söylenemez. Nabız üç hibrit grup sunar: X25519MLKEM768, SecP256r1MLKEM768 ve SecP384r1MLKEM1024. TLS 1.3 ve sertifika doğrulaması zorunludur. Klasik SNMPv3 açıkça etkinleştirilmelidir ve katı modda reddedilir.

`preferred`varsayılan

Önce hibrit ML-KEM önerir. Webhook desteklemiyorsa klasik TLS 1.3’e döner ve sizi yerel olarak uyarır.

Mümkünse hibritAsla TLS 1.3’ün altına inmez

`strict`en güvenli

Yalnızca üç hibrit grubu önerir. El sıkışma hibrit değilse uyarının tek baytı bile çıkmadan durur.

Ya hibrit ya hiçUyarı kuyrukta bekler, yeniden dener

`compatible`en sessiz

Yine hibrit önerir ama klasik TLS 1.3’ü uyarı vermeden kabul eder. Değiştiremediğiniz uç noktalar için.

Mümkünse hibritGeri dönüşte uyarı yok

Üç `pq_mode` ayarı. Hepsi TLS 1.3 ister, sertifikayı ve alan adını doğrular, yönlendirmeleri ve proxy’leri reddeder.

Kendi uç noktanızı `nabiz pq` ile kontrol edebilirsiniz. Gerçek bir el sıkışma yapar, hiçbir şey göndermez ve gerçekte hangi anahtar değişiminin kullanıldığını sertifikanın algoritmalarından ayrı olarak raporlar. İki şey henüz kuantum sonrasına hazır değil: sertifika imzaları (sertifika otoriteleri kuantum sonrası sertifika verene kadar) ve webhook sağlayıcınız mesajı çözdükten sonra olanlar. Hibrit anahtar değişimi yolculuğu korur, varış noktasını değil.

## Henüz olmayanlar

Ana daldaki deneysel 0.3 sürümü disk ve inode doluluk tahminleri, Linux kaynak baskısı, ağ hataları ve kayıpları, donanım kontrolleri, sınırlı dizin büyümesi ölçümleri, Prometheus textfile çıktısı, SMTP ve SNMPv3 inform bildirimlerini içeriyor. HTTPS heartbeat sinyalleri eksildiğinde bağımsız alıcı uyarı vermelidir. Donanım kontrolleri işletim sistemi, izinler ve isteğe bağlı araçlara bağlıdır.

0.4 bildirim güncellemesi CI testlerinden geçti ve [2 numaralı pull request](https://github.com/mhmtkcn/nabiz/pull/2) içinde yer alıyor: bağımsız kalıcı kuyruklar, önem derecesine göre yönlendirme, Teams Adaptive Cards, isteğe bağlı SNMPv3 trap, yapılandırılabilir MIB ve `nabiz notify test` / `nabiz notify status`. Slack çalışmazsa NOC’a giden SNMP bildirimi beklememeli.

Her iki sürüm de deneysel. Gerçek donanım, canlı bildirim uç noktaları, MIB uyumluluğu ve dosya silen işlemler üretime benzer ortamlarda doğrulanmalı. HTTP servis kontrolleri hâlâ planlanıyor. Sunucu arızaları için harici izlemeyi sürdürün.

## Deneyin

```
git clone https://github.com/mhmtkcn/nabiz
cd nabiz && CGO_ENABLED=0 go build -trimpath -o nabiz ./cmd/nabiz
./nabiz check
```

Derlemek için Go 1.27.5 ya da daha yenisi gerekiyor. Apache lisanslı ve [github.com/mhmtkcn/nabiz](https://github.com/mhmtkcn/nabiz) adresinde. Sunucularınızda çalıştırırsanız neyi yakaladığını duymak isterim. Bir issue açın ya da bana [X](https://x.com/mhmdatx) veya [LinkedIn](https://www.linkedin.com/in/mehmet) üzerinden ulaşın.

## Kaynaklar

1. [Nabız on GitHub](https://github.com/mhmtkcn/nabiz)
2. [FIPS 203: Module-Lattice-Based Key-Encapsulation Mechanism (ML-KEM)](https://csrc.nist.gov/pubs/fips/203/final)
3. [IETF draft: hybrid ECDHE and ML-KEM key agreement for TLS 1.3](https://datatracker.ietf.org/doc/draft-ietf-tls-ecdhe-mlkem/)
4. [systemd journalctl manual, including --vacuum-time](https://www.freedesktop.org/software/systemd/man/latest/journalctl.html)
5. [Hekim, the patching tool Nabız sits next to](https://github.com/mhmtkcn/hekim)
6. [PQ Ready, a post-quantum readiness checker](https://pq.akcin.net)
