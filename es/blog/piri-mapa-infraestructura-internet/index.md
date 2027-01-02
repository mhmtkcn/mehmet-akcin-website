---
title: "piri: Infrapedia vuelve, construida al revés"
author: Mehmet Akcin
language: es-CO
published: 2026-12-12
updated: 2027-01-01
canonical: https://mehmet.akcin.net/es/blog/piri-mapa-infraestructura-internet/
---

# piri: Infrapedia vuelve, construida al revés

Hace años fundé Infrapedia para mapear la capa física de internet. piri retoma la idea sin necesidad de cuenta, armada por completo con datos abiertos que se actualizan solos cada semana.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-12

## En pocas palabras

- **Qué es.** piri es un mapa abierto y gratuito de la capa física de internet: 715 cables submarinos, 1.930 estaciones de aterrizaje, 144 redes de fibra terrestre en África, 5.305 centros de datos y 1.167 puntos de intercambio, todo en un solo mapa en el que puedes buscar.

- **Por qué existe.** Hace años fundé Infrapedia para mapear la infraestructura de internet del mundo. piri retoma esa idea con un enfoque muy distinto.

- **Qué cambia.** Sin necesidad de cuenta, sin editores a los que mantener contentos. piri se arma solo a partir de fuentes abiertas que la industria ya mantiene al día, y publica el resultado como archivos simples.

- **Cómo se mantiene al día.** Los datos de infraestructura se actualizan cada semana, y el mapa incorpora los nuevos sismos y tormentas cada 30 minutos, siempre revisados antes de publicarse. El mapa en sí son unos pocos archivos estáticos que puedes copiar, bifurcar o alojar tú mismo.

- **Lista para la era poscuántica.** Cada conexión que hace tu navegador para cargar el mapa usa intercambio de claves poscuántico.

[Abrir piri](https://piri.akcin.net) Gratis · sin registro · [código en GitHub](https://github.com/mhmtkcn/piri)

Si le preguntas a la mayoría de la gente dónde está internet, señala hacia arriba, a “la nube”. En realidad está abajo: en cables tendidos en el fondo del océano, en edificios llenos de servidores junto a las autopistas y en salas donde cientos de redes se conectan al mismo switch para intercambiar tráfico. Dónde está cada cosa decide qué tan rápido carga una página, cuánto cuesta el ancho de banda y qué se rompe cuando un barco arrastra el ancla.

Pasé buena parte de mi carrera en esos edificios y sobre esos cables, y siempre quise un solo mapa que lo mostrara todo junto.

## De dónde viene Infrapedia

Por eso fundé Infrapedia. La meta era un atlas de las redes y los centros de datos del mundo, la referencia que la industria pedía una y otra vez. Lo presenté en el IX Fórum de São Paulo en 2019 y de nuevo en 2022, y la respuesta me confirmó que la necesidad era real.

Construirlo también me enseñó otra cosa: un atlas de infraestructura que curas tú mismo es una carga pesada. Alguien tiene que juntar los datos, revisarlos, guardarlos, mantener funcionando los accesos y los permisos, y perseguir a cada operador cuya red cambió el mes pasado. El mapa es lo fácil. El trabajo de verdad es mantenerlo.

## Un enfoque muy distinto

piri es mi regreso a la misma idea, pero construida al revés. En lugar de recolectar y curar los datos yo mismo, piri se apoya en fuentes que la industria ya mantiene al día:

- **PeeringDB** para centros de datos y puntos de intercambio. Las redes mantienen ahí sus propios registros porque de eso depende su peering, así que los datos están más frescos de lo que podría lograr cualquier equipo externo.

- **El Submarine Cable Map de TeleGeography** para los cables submarinos y las estaciones donde llegan a tierra.

- **AfTerFibre** para la fibra terrestre en África. Steve Song mantiene vivo este mapa comunitario desde 2011 y lo comparte con una licencia abierta.

Un pequeño script en Python descarga las tres fuentes, las limpia y genera unos cuantos archivos de mapa. Una tarea programada en GitHub lo ejecuta cada semana. El mapa es una sola página que lee esos archivos, así que no necesita base de datos ni cuenta. Hoy lo acompañan dos piezas pequeñas: una tarea que trae sismos y eventos naturales cada 30 minutos y un inicio de sesión opcional para funciones que más adelante lo van a necesitar. Si yo desapareciera mañana, cualquiera podría bifurcar el repositorio y seguir.

Ese era el intercambio que buscaba: menos control sobre los datos, mucho menos mantenimiento y un mapa que se mantiene al día sin mí.

## Qué puedes hacer

- **Buscar cualquier cosa.** Escribe un cable, un punto de intercambio, un centro de datos, un operador o una ciudad, y el mapa vuela hasta ahí.

- **Seguir un cable.** Haz clic en uno para iluminar toda su ruta y ver su longitud, el año en que entró en servicio y, cuando se ha hecho público, quiénes son sus dueños. Por ahora, 40 cables tienen dueños identificados.

- **Seguir la fibra por tierra.** En África, haz clic en una ruta de fibra para ver quién la opera y desde cuándo funciona. Las rutas planeadas o en construcción aparecen punteadas.

- **Ver qué llega a cada lugar.** Haz clic en una estación de aterrizaje y se iluminan todos los cables que llegan ahí.

- **Mirar dentro de un punto de intercambio.** Haz clic en uno para ver cuántas redes tiene, con líneas trazadas hasta cada centro de datos al que llega. DE-CIX Frankfurt, por ejemplo, muestra 1.020 redes repartidas en 26 edificios.

- **Ver el tamaño de un vistazo.** Los centros de datos y los puntos de intercambio se dibujan más grandes cuantas más redes tienen, así que los lugares que de verdad importan resaltan solos.

- **Girar el mundo.** piri se abre como un globo. Puedes cambiar a un mapa plano, a una perspectiva inclinada, a las imágenes Blue Marble de la NASA o al relieve, cada uno con mapa base de día o de noche. En 23 ciudades puedes acercarte hasta ver los edificios en 3D.

- **Ver qué cables están averiados.** Las averías conocidas se marcan sobre los propios cables, con el tiempo que llevan abiertas y la fecha prevista de reparación. Si eliges [ver solo las averías](https://piri.akcin.net/?outages=1), el resto del mapa se atenúa. Solo aparecen las que se han hecho públicas, así que faltará alguna.

- **Ver qué está haciendo la naturaleza.** Activa las capas de Tierra y espacio para ver sismos, tormentas, incendios forestales, inundaciones y volcanes recientes junto a los cables y edificios que podrían afectar. Vienen apagadas para que el mapa siga siendo rápido.

- **Mirar hacia arriba.** Activa los satélites para ver dónde está ahora el catálogo activo, y luego limítalo a Starlink, OneWeb, Amazon Kuiper o Iridium, o filtra por operador, tipo de hardware y año de lanzamiento.

- **Buscar una red.** Escribe un número de AS como AS13335, o un nombre como Cloudflare, y verás dónde aparece esa red: los centros de datos y puntos de intercambio que declara, resaltados en el mapa. Abre un punto de intercambio para ver quién está conectado, o elige un país para ver un perfil rápido.

## Poscuántico por defecto

Como todo lo que estoy publicando, piri está listo para la era poscuántica. El sitio se sirve por TLS 1.3 con X25519 + ML-KEM-768, el intercambio de claves híbrido que impide que el tráfico grabado hoy se descifre mañana con una computadora cuántica. La biblioteca del mapa se sirve desde el propio piri y no desde una CDN, y el mapa base viene de OpenFreeMap, que usa el mismo intercambio de claves. Una política de seguridad estricta impide que la página se conecte a cualquier otro lugar, así que una dependencia nueva no puede colar en silencio una conexión que no sea poscuántica. Puedes comprobarlo tú mismo con [PQ Ready](https://pq.akcin.net/?d=piri.akcin.net). Las imágenes Blue Marble, el relieve y los datos de sismos y tormentas también se copian a piri de antemano, así que activarlos no suma ninguna conexión nueva.

Lo que todavía no es poscuántico es la firma del certificado. Eso tiene que esperar a que las autoridades de certificación públicas emitan certificados poscuánticos.

## Por qué “piri”

El nombre viene de Piri Reis, almirante y cartógrafo otomano. Su mapamundi de 1513 reunía cartas de muchas fuentes, algunas ya antiguas en su época, en una sola imagen de las costas en las que confiaban los navegantes. piri hace algo parecido con las costas de internet.

## Lo que todavía no hace

- **Fibra terrestre fuera de África.** Los cables bajo el mar están bien mapeados. Los que van bajo las carreteras, en su mayoría no, al menos en datos abiertos. África es la excepción, gracias a AfTerFibre. Iré sumando otras regiones a medida que aparezcan datos abiertos, y aun así la fibra terrestre siempre será más incompleta que la capa submarina.

- **Ubicación exacta de los puntos de intercambio.** PeeringDB lista los edificios a los que llega un punto de intercambio, no un punto en el mapa. piri ubica cada uno en su edificio más céntrico. Para los que no listan ningún edificio, usa el centro de datos con más redes de su ciudad y marca la ubicación como aproximada.

- **Uso comercial de los datos de cables.** TeleGeography comparte su mapa de cables con una licencia no comercial, así que la capa de cables de piri lleva las mismas condiciones.

## Qué ha cambiado

Aquí están las tres últimas versiones. Todas las anteriores están en el [registro de cambios en GitHub](https://github.com/mhmtkcn/piri/blob/main/CHANGELOG.md) (en inglés).

- **1.4.8, 2 de enero de 2027.** El botón Atrás vuelve al punto del mapa donde estabas. Los enlaces copiados guardan también la vista, los fenómenos naturales y los satélites, y los enlaces con filtros se abren con la lista de resultados. El buscador reconoce más formas de escribir un país, y «aws» encuentra Amazon. La vista de relieve muestra las cordilleras, y cada avería indica a qué distancia se notificó.

- **1.4.7, 2 de enero de 2027.** Al pulsar el logo de piri vuelves al mapa completo, sin filtros ni nada seleccionado.

- **1.4.6, 2 de enero de 2027.** Solo mantenimiento: se actualizaron las herramientas con las que se genera y se prueba piri. El mapa no cambia.

- **1.4.5, 2 de enero de 2027.** El buscador ya reconoce los países por sus otros nombres, como «Brasil» o «Turkey». Los filtros indican qué se está mostrando y los enlaces filtrados abren el mapa en la zona correcta. Los terremotos y demás fenómenos naturales tienen símbolos propios y ya no se confunden con averías de cables.

- **1.4.4, 2 de enero de 2027.** Los filtros ya no se pierden al recargar la página y se incluyen en el enlace que compartes. En tabletas, la vista de averías va directa a ellas, y en modo día el cable seleccionado se distingue mucho mejor.

- **1.4.3, 2 de enero de 2027.** El menú tiene una nueva sección con un feed de las versiones de piri, para seguir las novedades desde tu lector de feeds.

- **1.4.2, 2 de enero de 2027.** Las averías ahora son más fiables de leer: al pasar por un marcador aparece el cable correcto, cada ficha dice cuándo se actualizó el registro y un borde discontinuo avisa de que la posición es aproximada. Los cables sin averías también lo indican, y el rojo queda reservado para las averías. Además, el mapa se usa mejor con el teclado y con letra grande.

- **1.4.1, 2 de enero de 2027.** Las averías de los cables ahora se actualizan cada 30 minutos, igual que los sismos y las tormentas.

- **1.4.0, 2 de enero de 2027.** Las averías de los cables submarinos ya se ven en el mapa. Los cables afectados aparecen en rojo, o en ámbar discontinuo cuando la reparación está prevista o en marcha, con una marca donde está la avería. [Un solo botón](https://piri.akcin.net/?outages=1) deja a la vista solo las averías, y la ficha de cada cable incluye las fechas, la reparación prevista y las fuentes. Los registros vienen de [Submarine Cable Status](https://submarinecablestatus.com) (CC BY 4.0), donde una persona revisa cada uno.

- **1.3.1, 2 de enero de 2027.** Los perfiles de países fuera de África vuelven a leerse bien, después de que la 1.3.0 apretara su tabla de datos. Pulsar Esc en un cuadro de diálogo ya no cierra la tarjeta de detrás, y el punto de intercambio seleccionado ahora se distingue de sus centros de datos. En el móvil, el primer botón dice "Buscar y explorar" y los enlaces a redes mantienen el perfil a la vista. Los satélites se ven en modo día, con una leyenda de colores, y los deslizamientos de tierra tienen color propio.

- **1.3.0, 2 de enero de 2027.** Si eliges algo fuera de un país o una red resaltados, el resaltado desaparece, en lugar de apagar lo que elegiste. En el móvil, los enlaces compartidos a una red abren directamente su perfil, y la barra del menú muestra el nombre de piri y un botón de búsqueda. Al buscar una empresa como "Equinix", aparece cerca del principio. Además hay atajos de teclado (pulsa ?), un enlace "Restablecer mapa", satélites y estaciones de aterrizaje más discretos, los demás cables se atenúan al elegir uno, los controles del mapa siguen el modo noche y la página de "no encontrada" es más útil.

- **1.2.1, 2 de enero de 2027.** Los botones y los cuadros de búsqueda tienen bordes bien visibles, tanto de día como de noche. Actualizar e Iniciar sesión pasaron al pie de página: el primero como "Recargar datos", junto a la fecha de los datos, y el segundo como un enlace que aclara que el mapa funciona sin cuenta. Los perfiles de redes y países muestran qué lista está abierta, las fichas de cables son más cortas y las opciones de amenazas naturales aparecen en orden.

- **1.2.0, 2 de enero de 2027.** La búsqueda ahora encuentra países: escribe "Brasil" o "BR" y pulsa Enter para ver sus centros de datos, puntos de intercambio y cables. Los resultados se agrupan por tipo, y las filas con el mismo nombre muestran la ciudad o la ruta que las distingue. Ahora hay un solo cuadro de búsqueda en vez de dos. Un enlace compartido a algo que ya no está en los datos lo dice, en lugar de mostrar sin más el mapa del mundo. En el celular, al elegir algo el menú baja para que se vea más mapa, y una pestaña arriba permite subirlo de nuevo.

- **1.1.7, 1 de enero de 2027.** Las versiones nuevas de piri ahora se publican pocos minutos después de pasar las pruebas, sin esperar a una de las dos actualizaciones diarias. Si una versión nueva no funciona en el sitio, la anterior vuelve sola.

- **1.1.6, 1 de enero de 2027.** Las vistas del mapa vuelven a funcionar con la densidad de población activada. Antes, los botones de globo, perspectiva, imágenes de la Tierra, relieve y ciudad en 3D podían no responder, porque el mapa se quedaba esperando datos de población de lugares donde no vive nadie. Las capas de terremotos, eventos naturales y satélites podían atascarse por lo mismo, y eso también está corregido.

- **1.1.5, 21 de diciembre de 2026.** piri sigue funcionando cuando falla algo de lo que depende. Si no carga el mapa base, los cables, los sitios y la búsqueda aparecen sobre un fondo liso con una nota. Sin WebGL, el menú explica por qué el mapa no arranca. Los valores de enlace que no sirven se quitan de la dirección.

## Créditos de los datos

piri existe porque otras personas comparten sus datos. Los centros de datos, los puntos de intercambio y la búsqueda de redes vienen de [PeeringDB](https://www.peeringdb.com/), según su [política de uso aceptable](https://www.peeringdb.com/aup), y los mantienen al día las propias redes. Los cables submarinos y las estaciones de aterrizaje son © [TeleGeography](https://www.submarinecablemap.com/), compartidos con licencia [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/); por eso piri no es comercial. La fibra terrestre en África es © de los colaboradores de [AfTerFibre](https://afterfibre.opentelecomdata.org/), con licencia [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). El mapa base es de [OpenFreeMap](https://openfreemap.org/), © OpenMapTiles y © [colaboradores de OpenStreetMap](https://www.openstreetmap.org/copyright). Las imágenes son el Blue Marble de la NASA, vía NASA Earth Observatory y NASA GIBS; el relieve es de [Mapterhorn y sus colaboradores](https://mapterhorn.com/attribution/); los sismos, del [USGS](https://earthquake.usgs.gov/), y los eventos naturales, de [NASA EONET](https://eonet.gsfc.nasa.gov/). La propiedad de 12 cables proviene de anuncios públicos de Google Cloud, Meta Engineering, Telxius, Seaborn Networks y Global Cloud Xchange. La propiedad de los cables también viene de los colaboradores de [Wikidata](https://www.wikidata.org/) (CC0). Las posiciones de los satélites se estiman con datos de [CelesTrak](https://celestrak.org/); los operadores y el hardware vienen del [GCAT](https://planet4589.org/space/gcat/) de Jonathan McDowell (CC BY 4.0). La lista completa, con las fuentes que solo se usan al activarlas, está en la [página de créditos](https://piri.akcin.net/web/credits.html) de piri. Gracias a todos.

Si ves algo mal en el mapa, lo mejor casi siempre es corregirlo en la fuente. Actualiza el registro en PeeringDB y piri toma el cambio a la semana siguiente.

## Fuentes

1. [piri, the live map](https://piri.akcin.net)
2. [piri source code on GitHub](https://github.com/mhmtkcn/piri)
3. [PeeringDB, the interconnection database](https://www.peeringdb.com)
4. [TeleGeography, Submarine Cable Map](https://www.submarinecablemap.com)
5. [AfTerFibre, African terrestrial fibre map](https://afterfibre.opentelecomdata.org)
6. [PQ Ready report for piri.akcin.net](https://pq.akcin.net/?d=piri.akcin.net)
7. [piri changelog](https://github.com/mhmtkcn/piri/blob/main/CHANGELOG.md)
8. [piri data credits](https://piri.akcin.net/web/credits.html)
9. [NASA GIBS, Blue Marble imagery](https://www.earthdata.nasa.gov/gibs)
10. [Mapterhorn terrain attribution](https://mapterhorn.com/attribution/)
11. [USGS earthquake feeds](https://earthquake.usgs.gov/)
12. [NASA EONET natural events](https://eonet.gsfc.nasa.gov/)
13. [OpenFreeMap base map](https://openfreemap.org/)
14. [IX Fórum 13 (2019), Infrapedia talk](https://forum.ix.br/2019/)
15. [IX Fórum 16 (2022), Infrapedia talk slides](https://forum.ix.br/files/apresentacao/arquivo/1545/18.pdf)
