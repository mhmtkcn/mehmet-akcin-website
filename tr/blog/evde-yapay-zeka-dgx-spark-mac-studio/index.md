---
title: "Evde Yapay Zekâ: NVIDIA DGX Spark mı, Mac Studio mu?"
author: Mehmet Akcin
language: tr
published: 2026-12-12
updated: 2026-12-12
canonical: https://mehmet.akcin.net/tr/blog/evde-yapay-zeka-dgx-spark-mac-studio/
---

# Evde Yapay Zekâ: NVIDIA DGX Spark mı, Mac Studio mu?

128 GB belleğe sahip iki bilgisayarda beş yerel dil modeli. Evde hangisini kurardım, kod yazarken hangisini seçerdim?

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-12

Evde kendi yapay zekâmı çalıştırmak için hangi bilgisayara ihtiyacım var? Aile belgelerini, kodu ve özel konuşmaları kendi cihazımda tutma fikrini seviyorum. Ama her küçük sorunun cevabı bir dakika sürerse evde kimse kullanmaz.

## İki bilgisayar için ilk beşim

Mac Studio’da evde herkesin rahatça kullanabileceği bir asistan istiyorum. DGX Spark’ta ise kod yazıp yazılımı CUDA kullanan bir sunucuya taşımadan önce denemek istiyorum. İlk tercihim bu yüzden değişiyor. Sıralama hız ölçümüne değil, modeli ne için kullanacağıma dayanıyor.

| Model · Dosya | Mac Studio | DGX Spark |  |
| [GPT-OSS 120B](https://ollama.com/library/gpt-oss:120b) · 65 GBİki sigorta poliçesini karşılaştırıp farklı maddeleri göstermek. | #1 | #2 |  |
| [Gemma 3 27B](https://ollama.com/library/gemma3:27b) · 17 GBOkuldan gelen duyurunun fotoğrafından önemli tarihleri çıkarmak. | #2 | #4 |  |
| [Devstral 24B](https://ollama.com/library/devstral:24b) · 14 GBBirden fazla dosyayı inceleyerek bir testin neden başarısız olduğunu bulmak ve küçük bir düzeltme önermek. | #3 | #1 |  |
| [Llama 3.3 70B](https://ollama.com/library/llama3.3:70b) · 43 GBİspanyolca bir toplantı dökümünü İngilizce özetlemek. | #4 | #3 |  |
| [Qwen 3.8 Flash Next](https://huggingface.co/vultr/Qwen3.8-Flash-Next-GGUF) · 98 GBBilgisayarı tek bir işe ayırabildiğimde grafiklerle dolu bir raporu incelemek. | #5 | #5 |  |

## Qwen neden son sırada?

Nedeni bellek. Bir ekran görüntüsünü okumak için yaklaşık 98 GB’lık Qwen dosyasını yüklemeden önce 17 GB’lık Gemma’yı denerdim. Dosya boyutu toplam bellek tüketimini göstermez. İşletim sistemi, görüntü işleme ve sohbet geçmişi de yer kaplar. İki bilgisayarda da tek modelle ve 4.096 tokenlık bir bağlam penceresiyle başlardım.

Tablodaki Qwen bağlantısı, aşağıdaki testte kullanılandan farklı olan IQ3_M sürümüne gidiyor. Aynı yayıncının Q4_K_M dosyası tek başına yaklaşık 131 GB. İndirmeden önce biçimi kontrol edin. Görüntüleri işlemek için uyumlu bir görsel izdüşüm dosyası da gerekiyor.

## Hangi modellerin hızını karşılaştırabiliyoruz?

Beş modelden ikisinin her iki bilgisayarda da denendiği bir test buldum: GPT-OSS 120B ve Alibaba’nın Qwen 3.8 Flash Next modelleri. Gemma, Devstral ve Llama için aynı koşullarda ölçülmüş sonuçlar elimde yok.

40 çekirdekli GPU'lu M4 Max'in bellek bant genişliği 546 GB/s, Spark'ınki 273 GB/s. Mac iki kat veri taşıyabilir; her işte iki kat hızlı olduğu anlamına gelmez.

[AIMultiple'ın bağımsız testi](https://aimultiple.com/dgx-spark-alternatives) iki modeli de llama.cpp ile, Mac'te Metal ve Spark'ta CUDA kullanarak çalıştırdı. Girdi 8.192, çıktı 1.024 token. Grafikler benim ölçümlerim değil, yayımlanan sonuçlar. GPT-OSS MXFP4, Qwen ise karma 4,27 bit ağırlıklarla, birer birer çalıştırıldı.

## İşe göre değişen hız

Mac, GPT-OSS raporunu saniyede 48,29 token (Spark: 41,20), Qwen raporunu 26,56 token (Spark: 23,36) hızla tamamladı. Spark ise özellikle uzun girdilerde ilk token'ı daha erken üretti. Farklı modellerin token hızları zekâ ölçüsü değildir; sonuçlar iş yüküne göre değişir. Linux ve CUDA ile veri merkezi yazılımı geliştirmek için Spark avantajlı.

## Ben ne alırdım?

Ev için **128 GB bellekli, en az 2 TB SSD'li M5 Max Mac Studio** alır, önce GPT-OSS 120B kurardım. M5 Max 614 GB/s'ye kadar bant genişliği sunuyor; testteki Mac ise M4 Max. Fotoğraflar için önce Gemma’yı denerdim. Bir seferde tek büyük model, ölçülü bağlam uzunluğu.

Asıl işim CUDA geliştirmek olsaydı Spark alırdım. Evde ise en önemli ölçü, ailenin gerçekten kullanmak istemesi.

## Kaynaklar

1. [AIMultiple – workstation benchmark and methodology (November 2026)](https://aimultiple.com/dgx-spark-alternatives)
2. [NVIDIA – DGX Spark hardware specifications](https://docs.nvidia.com/dgx/dgx-spark/hardware.html)
3. [Apple – Mac Studio (2025) technical specifications](https://support.apple.com/en-us/122211)
4. [Apple – current Mac Studio technical specifications](https://www.apple.com/mac-studio/specs/)
5. [Ollama – Qwen3.8-Flash-Next](https://ollama.com/library/qwen3.8-flash-next)
6. [GPT-OSS 120B](https://ollama.com/library/gpt-oss:120b)
7. [Gemma 3 27B](https://ollama.com/library/gemma3:27b)
8. [Devstral 24B](https://ollama.com/library/devstral:24b)
9. [Llama 3.3 70B](https://ollama.com/library/llama3.3:70b)
10. [Qwen 3.8 Flash Next](https://huggingface.co/vultr/Qwen3.8-Flash-Next-GGUF)
