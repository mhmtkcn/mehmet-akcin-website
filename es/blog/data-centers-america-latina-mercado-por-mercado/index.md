---
title: "El internet de América Latina llega por unas pocas playas. ¿Alcanza para lo que viene?"
author: Mehmet Akcin
language: es-CO
published: 2026-12-11
updated: 2026-12-12
canonical: https://mehmet.akcin.net/es/blog/data-centers-america-latina-mercado-por-mercado/
---

# El internet de América Latina llega por unas pocas playas. ¿Alcanza para lo que viene?

Mapeé los cables submarinos que llegan a América Latina y los 665 data centers de interconexión. São Paulo es la puerta de entrada, el Pacífico se queda corto y la capacidad podría más que duplicarse a 2031.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-11

## En pocas palabras

- **Casi todo el internet de la región llega por el mar.** Mapeé 31 cables submarinos que llegan a América Latina, y salen a tierra en una lista sorprendentemente corta de playas.

- **São Paulo es la puerta de entrada.** Siete cables en servicio llegan a su costa, a poca distancia del data center más conectado de América Latina. Fortaleza tiene todavía más llegadas. La costa del Pacífico tiene muchas menos.

- **Los data centers siguen a los cables.** De los 665 data centers de interconexión registrados en PeeringDB, 370 están en Brasil, y un solo edificio cerca de São Paulo tiene 604 redes.

- **Los próximos cinco años podrían más que duplicar la capacidad de la región.** Mi estimación aproximada es de 1,4 GW hoy y de 3,5 a 4 GW en 2031. Lo que define si pasa es la energía, no la demanda.

Cuando la gente se imagina el internet, se imagina algo que no pesa. En América Latina es muy físico. Llega por un puñado de playas, en cables del grosor de una manguera de jardín, y vive en unas pocas decenas de edificios cerca de esas playas. Dónde llegan esos cables y dónde están esos edificios define qué tan rápido carga una página en Lima, cuánto cuesta un gigabit en Bogotá y qué pasa cuando un barco arrastra su ancla frente a la costa de Chile.

Así que puse las dos cosas en un solo mapa: los cables submarinos y todos los data centers de interconexión de la región.

Cables submarinos que llegan a América Latina y 665 data centers de interconexión, según las redes presentes en cada uno. Las rutas de los cables son aproximadas. Fuentes: Submarine Cable Map de TeleGeography y PeeringDB, diciembre de 2026.

Una aclaración sobre el mapa. La lista de cables y los puntos de llegada vienen del Submarine Cable Map de TeleGeography. Tracé cada cable por mar abierto entre sus puntos de llegada reales, así que las rutas se parecen mucho, pero no son exactamente, a los trazados reales. "Redes presentes" es el conteo de PeeringDB para cada data center, reportado por los mismos operadores, así que es un piso, no un techo.

## São Paulo es la puerta de entrada

Siete cables en servicio llegan a la costa de São Paulo, en Santos y Praia Grande: Seabras-1 y Monet hacia Estados Unidos, Malbec, Tannat y Firmina hacia Uruguay y Argentina, y los anillos más antiguos SAm-1 y SAC. De la playa a los data centers al occidente de la ciudad hay un trayecto corto. Por ahí entra de verdad el tráfico. Equinix SP4, en Barueri, tiene 604 redes, más que cualquier otro edificio de América Latina, y el Gran São Paulo por sí solo tiene casi tantos data centers como toda Argentina.

## Fortaleza es el cruce de caminos

Fortaleza, en la punta nororiental de Brasil, es la ciudad con más llegadas en mi lista: nueve cables en servicio. Es el salto más corto hacia Europa (EllaLink), hacia África (SACS a Angola, SAIL a Camerún) y hacia la costa este de Estados Unidos. Una ciudad que mucha gente fuera de Brasil no sabría ubicar en el mapa se volvió uno de los puntos de interconexión más importantes del hemisferio, con Tecto, AngoNAP y Ascenty operando ahí. Al lado, en Pecém, se construye un data center de 200 MW para un solo cliente.

## El Pacífico se queda corto

La costa occidental cuenta otra historia. La capacidad internacional de Perú llega a Lurín, al sur de Lima, y la de Chile a Valparaíso y Arica, por un puñado de sistemas: SAm-1, SAC, Mistral y Curie, de Google. Chile tiene además su propio cable doméstico, Prat, a lo largo de la costa. Es una lista corta para dos países que suman más de 50 millones de personas y tienen mercados de nube en crecimiento. Una sola falla del lado del Pacífico pesa más que una del lado del Atlántico, y por eso importan tanto rutas nuevas como Alisios, planeado para 2028, y Halaihai, que cruzará el Pacífico.

## El Caribe es un conmutador

Al norte de la línea ecuatorial el mapa se vuelve una red. Cartagena, Barranquilla, Panamá y Puerto Rico están cada una sobre varios sistemas, y casi todo termina llegando a la Florida, a Boca Raton o a Hollywood. Panamá es la bisagra: los cables que llegan por el lado del Caribe cruzan el istmo por tierra para alcanzar el Pacífico. México es la excepción. Su mayor mercado de data centers, Querétaro, está tierra adentro, y buena parte de su tráfico internacional llega a Estados Unidos por tierra, no por mar.

## Dónde están los data centers

Cada mercado tiene uno o dos edificios que lo lideran:

- **Brasil:** 370 instalaciones registradas, encabezadas por Equinix SP4 (604 redes), SP2 (232) y RJ2 en Río (183).

- **Argentina:** 70, repartidas por todo el país gracias a los puntos de intercambio de CABASE en 27 ciudades. CABASE Buenos Aires tiene 159 redes.

- **México:** 54, con Querétaro como el nuevo centro. KIO Querétaro 1 va adelante con 69 redes.

- **Chile:** 49, de las cuales 32 están en Santiago, encabezadas por Cirion SAN1 (71).

- **Colombia:** 24, la mayoría en Bogotá, encabezadas por Equinix BG1 (82), con Barranquilla como llegada en la costa.

- **Perú:** 15, y el mercado pasa por Cirion LIM1 (67).

## Los próximos cinco años

¿Cuánta capacidad hay y cuánta viene? La respuesta honesta depende de quién cuente. JLL calcula el inventario de data centers de la región en 1.105 MW a finales de 2025, frente a 384 MW en 2019. BNEF registra unos 1.183 MW en operación. Algunos estudios que incluyen sitios privados de empresas llegan a 2,5 GW. Mi número de trabajo para hoy es de unos 1,4 GW.

Para 2031, el rango más probable que veo es de **3,5 a 4 GW**, entre dos veces y media y tres veces lo de hoy. Es mi propia estimación aproximada, armada con estos pronósticos:

- **Brasil:** JLL espera que el mercado se duplique a 2030, con 660 MW ya en construcción.

- **México:** la Asociación Mexicana de Data Centers proyecta 1.516 MW a 2030, frente a 279 MW hoy. Cuento solo una parte, porque en México lo anunciado va muy por delante de lo que realmente opera.

- **Chile:** Colliers cuenta 367,8 MW de capacidad nueva en proyectos hasta 2031.

- **Colombia:** más de 400 MW en proyectos, la mayoría alrededor de Bogotá.

Si solo se termina lo que está en construcción, la región queda cerca de 2,5 GW. Si se construyen los campus de IA anunciados en Río, Porto Alegre, Querétaro y la Patagonia, se pueden superar los 6 GW. Las decenas de gigavatios que a veces se citan son listas de anuncios, no pronósticos.

## Las preguntas que me sigo haciendo

- **¿Los cables van a crecer al ritmo de los edificios?** En mi lista hay ocho sistemas nuevos planeados, pero los campus de IA se están diseñando en gigavatios. Un campus de 200 MW sirve tanto como las rutas que llegan a él.

- **¿Está la costa del Pacífico a una mala semana de una crisis?** Chile y Perú dependen de muy pocos sistemas. Allá la redundancia no es un lujo.

- **¿Quién se queda con la energía?** En Querétaro y en Santiago el límite lo pone la red eléctrica, no la tierra ni la demanda. Los países que conecten más rápido los data centers a la energía se van a quedar con la próxima ola.

- **¿La región va a construir o solo a alquilar?** La mayor parte de la capacidad nueva se construye para unas pocas plataformas globales. La pregunta interesante es cuánta de esa capacidad va a servir a empresas y usuarios latinoamericanos.

Trabajo en esto todos los días en EdgeUno, donde conectamos muchos de estos edificios, pero el mapa es más grande que cualquier empresa. Lo voy a seguir actualizando a medida que entren cables y campus. Si ves algo que me quedó mal, escríbeme por [LinkedIn](https://www.linkedin.com/in/mehmet) o [X](https://x.com/mhmdatx).

## Fuentes

1. [TeleGeography, Submarine Cable Map](https://www.submarinecablemap.com/)
2. [PeeringDB, facility listings for Latin America and the Caribbean](https://www.peeringdb.com/)
3. [JLL via Bloomberg Línea, Latin America data center inventory 2019 to 2025](https://www.bloomberglinea.com/economia/centros-de-datos-se-expanden-a-ritmo-record-en-latinoamerica-y-estos-cuatro-paises-dominan/)
4. [JLL, Data Center Brasil 2026](https://www.jll.com/en-us/insights/brazil-data-center-report-shows-record-growth-in-2026)
5. [Mexico Business News, BNEF and MEXDC on Mexico's operating capacity](https://mexicobusiness.news/energy/news/ioa-data-center-race-depends-grid-not-generation)
6. [Mexico Business News, MEXDC capacity outlook to 2030](https://mexicobusiness.news/energy/news/powering-manufacturing-and-data-center-boom)
7. [Intelligent CIO, Colliers on Chile's 367.8 MW pipeline](https://www.intelligentcio.com/latam/?p=20083)
8. [Industrial Info Resources, Colombia's data center pipeline](https://www.industrialinfo.com/iirenergy/industry-news/article/colombias-us343-billion-data-center-pipeline-could-add-more-than-400-mw-in-new-capacity--364784)
9. [Industrial Info Resources, Latin American data center projects](https://www.industrialinfo.com/news/article/latin-american-data-center-projects-near-us200-billion--364354)
