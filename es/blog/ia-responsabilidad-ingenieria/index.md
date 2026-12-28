---
title: "La IA puede escribir código. No puede asumir las consecuencias."
author: Mehmet Akcin
language: es-CO
published: 2026-12-28
updated: 2026-12-28
canonical: https://mehmet.akcin.net/es/blog/ia-responsabilidad-ingenieria/
---

# La IA puede escribir código. No puede asumir las consecuencias.

Lo que una prueba real de interoperabilidad de enrutamiento me enseñó sobre el criterio de ingeniería, la evidencia y la responsabilidad.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-28

Durante las últimas semanas he estado usando inteligencia artificial para acelerar mi trabajo en software de código abierto. La lección más importante no ha sido cuánto código puede escribir la IA, sino cuánto más importante se vuelve el criterio de ingeniería cuando escribir código deja de ser el cuello de botella.

Comencé mi carrera como ingeniero y con el tiempo me convertí en CEO. Volver a dedicarle más tiempo al desarrollo de software me ha recordado algo que aprendí hace muchos años: a Internet no le importa lo impresionante que parezca tu implementación. Le importa que funcione cuando algo sale mal.

## Quince pull requests y una prueba más interesante

En una revisión reciente de mantenimiento asistida por IA, hicimos un inventario de 44 repositorios de mi cuenta de GitHub, incluidos los forks. Se integraron 15 pull requests de seguridad y fortalecimiento. Esa cifra corresponde a cambios, no a vulnerabilidades distintas ni a una afirmación de que todos los repositorios ya son seguros.

Uno de los trabajos más interesantes fue una prueba independiente de interoperabilidad para [Sancak](https://github.com/mhmtkcn/sancak), mi software de enrutamiento de código abierto. Quería algo más que una prueba unitaria que confirmara que una función devolvía el valor esperado. Quería comprobar que un router BIRD real pudiera establecer una sesión BGP IPv6 autenticada, aprender el prefijo anunciado y el next hop, y detectar una falla por BFD antes de que venciera el hold timer de BGP. Después quería ver la sesión recuperarse.

La primera prueba de laboratorio falló. El registro esperado de detección de la falla apareció justo al vencerse el plazo de comprobación. Ajustamos ese plazo, manteniéndolo bastante por debajo del hold timer, y repetimos toda la prueba de falla y recuperación. El laboratorio aislado de BIRD, las pruebas de Go, la detección de condiciones de carrera, vet y la auditoría de dependencias pasaron antes de [integrar el pull request](https://github.com/mhmtkcn/sancak/pull/12). Fue un entorno desechable de CI, no una validación de enrutamiento en producción.

Ese ejemplo me parece más valioso que cien pruebas unitarias exitosas si ninguna comprueba el comportamiento que realmente importa.

## Lo que espero de la ingeniería asistida por IA

Hay cuatro preguntas que me hago cada vez con más frecuencia antes de aceptar un cambio:

- **¿Qué estamos corrigiendo?** Define un problema real y el comportamiento esperado antes de escribir la solución.

- **¿Qué podría dejar de funcionar?** Comprende las dependencias, los modos de falla y el alcance del cambio. Haz la corrección más pequeña que resuelva el problema.

- **¿Cómo sabemos que funciona?** Revisa la evidencia de las pruebas de la revisión exacta que se va a integrar. Cuando sea posible, prueba componentes reales y escenarios de falla, no solo las condiciones ideales.

- **¿Quién asume las consecuencias?** Respeta las reglas de contribución del proyecto, declara la asistencia cuando se requiera y prepárate para mantener, revertir o corregir el cambio.

A veces, lo correcto es no integrar un cambio. Si una dependencia todavía no tiene una corrección publicada o una prueba esencial de plataforma no ha terminado, prefiero mantener abierto el pull request a fingir que el trabajo está terminado. Un CI exitoso no equivale, por sí solo, a certificar que algo está listo para producción.

## De la ingeniería al liderazgo

Creo que esto también aplica a la forma en que dirigimos empresas. La IA reduce el costo de producir una propuesta, un análisis, un cambio en un sistema o un documento de decisión. No elimina la necesidad de entender los supuestos, cuestionar la evidencia ni asignar responsabilidades con claridad.

En una empresa de infraestructura, el costo de una mala decisión suele aparecer en otro lugar: un cliente que no puede conectarse, un ingeniero de turno a las tres de la mañana o una red que tarda más de lo debido en recuperarse.

Quiero que usemos la IA con ambición donde nos ayuda a ser mejores. Pero también quiero que quienes responden por los sistemas tengan más tiempo para pensar, no menos.

Mi meta para 2027 no es producir la mayor cantidad de código. Es construir cosas útiles, hacerlas más confiables y ganarme la confianza de las personas que dependen de ellas.

La IA puede escribir código. La responsabilidad por lo que entregamos sigue siendo nuestra.

## Fuentes

1. [Sancak](https://github.com/mhmtkcn/sancak)
2. [BIRD interoperability lab and CI evidence](https://github.com/mhmtkcn/sancak/pull/12)
