---
title: "IA en casa: NVIDIA DGX Spark frente a Mac Studio"
author: Mehmet Akcin
language: es-CO
published: 2026-12-12
updated: 2026-12-12
canonical: https://mehmet.akcin.net/es/blog/ia-local-dgx-spark-vs-mac-studio/
---

# IA en casa: NVIDIA DGX Spark frente a Mac Studio

Cinco modelos locales en dos equipos de 128 GB. ¿Cuál instalaría en casa y cuál usaría para programar?

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-12

¿Qué computador necesito para correr mi propia IA? Me gusta poder guardar los documentos de la familia, el código y las conversaciones privadas en un equipo que controlo. Pero si cada pregunta demora un minuto, nadie en casa lo va a usar.

## Mis cinco favoritos para cada equipo

Al Mac Studio le pediría que le sirva a toda la familia. En el DGX Spark quiero trabajar con código y hacer pruebas antes de llevarlo a un servidor con CUDA. Por eso cambia mi primera opción. El orden refleja el uso que les daría, no la velocidad.

| Modelo · Descarga | Mac Studio | DGX Spark |  |
| [GPT-OSS 120B](https://ollama.com/library/gpt-oss:120b) · 65 GBComparar dos pólizas y señalar las cláusulas que cambian. | #1 | #2 |  |
| [Gemma 3 27B](https://ollama.com/library/gemma3:27b) · 17 GBSacar las fechas de una foto de una circular del colegio. | #2 | #4 |  |
| [Devstral 24B](https://ollama.com/library/devstral:24b) · 14 GBRastrear en varios archivos por qué falla una prueba y proponer un cambio mínimo. | #3 | #1 |  |
| [Llama 3.3 70B](https://ollama.com/library/llama3.3:70b) · 43 GBResumir en inglés la transcripción de una reunión en español. | #4 | #3 |  |
| [Qwen 3.8 Flash Next](https://huggingface.co/vultr/Qwen3.8-Flash-Next-GGUF) · 98 GBAnalizar un informe con gráficas cuando pueda dedicarle todo el equipo. | #5 | #5 |  |

## Por qué dejo a Qwen de último

Por espacio. Para leer una captura de pantalla probaría primero Gemma, que ocupa 17 GB, antes de cargar unos 98 GB de Qwen. El tamaño de la descarga no equivale a la memoria total que se necesita. El sistema, las imágenes y el historial también ocupan espacio. En ambos equipos empezaría con un solo modelo y un contexto de 4.096 tokens.

El enlace de Qwen lleva al archivo IQ3_M, distinto del que se usó en la prueba. La versión Q4_K_M del mismo proveedor pesa unos 131 GB por sí sola. Revisa el formato y, para procesar imágenes, usa un proyector visual compatible.

## Qué modelos tienen cifras comparables

Encontré una prueba en ambos equipos para dos de los cinco modelos: GPT-OSS 120B y Qwen 3.8 Flash Next de Alibaba. No tengo cifras equivalentes para Gemma, Devstral ni Llama.

El M4 Max con GPU de 40 núcleos tiene 546 GB/s de ancho de banda de memoria; Spark tiene 273 GB/s. El Mac puede mover el doble de datos, pero eso no implica el doble de velocidad en todo.

Una [prueba independiente de AIMultiple](https://aimultiple.com/dgx-spark-alternatives) ejecutó ambos modelos con llama.cpp, Metal en el Mac y CUDA en Spark: 8.192 tokens de entrada y 1.024 de salida. Las gráficas usan esos resultados publicados, no mediciones propias. GPT-OSS usó MXFP4 y Qwen una cuantización mixta de 4,27 bits, un modelo a la vez.

## Depende del trabajo

El Mac completó el informe de GPT-OSS a 48,29 tokens/s (Spark: 41,20) y el de Qwen a 26,56 tokens/s (Spark: 23,36). Spark empezó a generar antes, especialmente con textos largos. La velocidad de modelos distintos no mide su inteligencia y los resultados dependen de la carga de trabajo. Para desarrollar software con Linux y CUDA destinado a centros de datos, Spark tiene ventaja.

## Qué compraría

Para casa elegiría el **Mac Studio M5 Max de 128 GB con SSD de al menos 2 TB**, empezando por GPT-OSS 120B. El M5 Max ofrece hasta 614 GB/s; las mediciones de arriba corresponden al M4 Max. Para fotos empezaría con Gemma. Un modelo grande a la vez y un contexto moderado.

Si mi trabajo principal fuera desarrollar para CUDA, elegiría Spark. En casa, lo importante es que toda la familia quiera usar la IA.

## Fuentes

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
