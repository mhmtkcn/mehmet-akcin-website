---
title: "IA em casa: NVIDIA DGX Spark ou Mac Studio?"
author: Mehmet Akcin
language: pt-BR
published: 2026-12-12
updated: 2026-12-12
canonical: https://mehmet.akcin.net/pt/blog/ia-local-dgx-spark-vs-mac-studio/
---

# IA em casa: NVIDIA DGX Spark ou Mac Studio?

Cinco modelos locais em duas máquinas de 128 GB. Qual eu instalaria em casa e qual usaria para programar?

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-12

Qual computador preciso para rodar minha própria IA? Gosto da ideia de manter documentos da família, código e conversas privadas em uma máquina que controlo. Mas, se cada pergunta levar um minuto, ninguém em casa vai usar.

## Meus cinco favoritos em cada máquina

No Mac Studio, quero um assistente que a família toda consiga usar. No DGX Spark, quero mexer no código e testar o software antes de colocá-lo em um servidor com CUDA. Por isso, meu favorito muda. A ordem reflete o uso que eu faria de cada modelo, não a velocidade.

| Modelo · Download | Mac Studio | DGX Spark |  |
| [GPT-OSS 120B](https://ollama.com/library/gpt-oss:120b) · 65 GBComparar duas apólices e mostrar quais cláusulas mudaram. | #1 | #2 |  |
| [Gemma 3 27B](https://ollama.com/library/gemma3:27b) · 17 GBExtrair as datas da foto de um comunicado da escola. | #2 | #4 |  |
| [Devstral 24B](https://ollama.com/library/devstral:24b) · 14 GBInvestigar em vários arquivos por que um teste falhou e sugerir uma correção pontual. | #3 | #1 |  |
| [Llama 3.3 70B](https://ollama.com/library/llama3.3:70b) · 43 GBResumir em inglês a transcrição de uma reunião em espanhol. | #4 | #3 |  |
| [Qwen 3.8 Flash Next](https://huggingface.co/vultr/Qwen3.8-Flash-Next-GGUF) · 98 GBAnalisar um relatório com gráficos quando puder reservar a máquina só para isso. | #5 | #5 |  |

## Por que o Qwen ficou em quinto

É uma questão de espaço. Para ler uma captura de tela, eu testaria o Gemma de 17 GB antes de carregar quase 98 GB do Qwen. O tamanho do arquivo não é o consumo total de memória. O sistema, as imagens e o histórico da conversa também precisam de espaço. Em qualquer uma das máquinas, começaria com um modelo e uma janela de 4.096 tokens.

O link do Qwen aponta para a versão IQ3_M, diferente da usada no teste abaixo. Só o arquivo Q4_K_M do mesmo fornecedor tem cerca de 131 GB. Confira o formato e use um projetor visual compatível para processar imagens.

## Onde dá para comparar a velocidade

Encontrei um teste nas duas máquinas com dois dos cinco modelos: GPT-OSS 120B e Qwen 3.8 Flash Next, da Alibaba. Não tenho números equivalentes para Gemma, Devstral ou Llama.

O M4 Max com GPU de 40 núcleos tem 546 GB/s de largura de banda de memória; o Spark tem 273 GB/s. O Mac pode transportar o dobro dos dados, mas isso não significa o dobro da velocidade em tudo.

Um [teste independente da AIMultiple](https://aimultiple.com/dgx-spark-alternatives) rodou os dois modelos com llama.cpp, Metal no Mac e CUDA no Spark: 8.192 tokens de entrada e 1.024 de saída. Os gráficos usam resultados publicados, não medições minhas. GPT-OSS usou MXFP4 e Qwen quantização mista de 4,27 bits, um modelo por vez.

## Depende do trabalho

O Mac terminou o relatório do GPT-OSS a 48,29 tokens/s (Spark: 41,20) e o do Qwen a 26,56 tokens/s (Spark: 23,36). O Spark começou a gerar antes, especialmente com entradas longas. Velocidade entre modelos diferentes não mede inteligência, e cada carga de trabalho muda o resultado. Para desenvolver software Linux e CUDA para data centers, o Spark tem vantagem.

## O que eu compraria

Para casa escolheria o **Mac Studio M5 Max de 128 GB com SSD de pelo menos 2 TB**, começando pelo GPT-OSS 120B. O M5 Max chega a 614 GB/s; os números dos gráficos são do M4 Max. Para fotos, começaria pelo Gemma. Um modelo grande por vez, com contexto moderado.

Se meu trabalho principal fosse desenvolver para CUDA, escolheria o Spark. Em casa, o que importa é que a família realmente queira usar a IA.

## Fontes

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
