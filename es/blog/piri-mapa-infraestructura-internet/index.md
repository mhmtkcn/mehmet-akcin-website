---
title: "piri: Infrapedia vuelve, construida al revés"
author: Mehmet Akcin
language: es-CO
published: 2026-12-12
updated: 2026-12-13
canonical: https://mehmet.akcin.net/es/blog/piri-mapa-infraestructura-internet/
---

# piri: Infrapedia vuelve, construida al revés

Hace años fundé Infrapedia para mapear la capa física de internet. piri retoma la idea sin base de datos ni necesidad de cuenta, armada por completo con datos abiertos que se actualizan solos cada semana.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-12

## En pocas palabras

- **Qué es.** piri es un mapa abierto y gratuito de la capa física de internet: 715 cables submarinos, 1.930 estaciones de aterrizaje, 144 redes de fibra terrestre en África, 5.305 centros de datos y 1.167 puntos de intercambio, todo en un solo mapa en el que puedes buscar.

- **Por qué existe.** Hace años fundé Infrapedia para mapear la infraestructura de internet del mundo. piri retoma esa idea con un enfoque muy distinto.

- **Qué cambia.** Sin base de datos, sin necesidad de cuenta, sin editores a los que mantener contentos. piri se arma solo a partir de fuentes abiertas que la industria ya mantiene al día, y publica el resultado como archivos simples.

- **Cómo se mantiene al día.** Los datos de infraestructura se actualizan cada semana, y el mapa incorpora los nuevos sismos y tormentas dos veces al día, siempre revisados antes de publicarse. Todo el sitio son unos pocos archivos estáticos que puedes copiar, bifurcar o alojar tú mismo.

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

Un pequeño script en Python descarga las tres fuentes, las limpia y genera unos cuantos archivos de mapa. Una tarea programada en GitHub lo ejecuta cada semana. El sitio es una sola página sin código de servidor detrás. No hay dónde iniciar sesión ni base de datos que se caiga, y si yo desapareciera mañana, cualquiera podría bifurcar el repositorio y seguir.

Ese era el intercambio que buscaba: menos control sobre los datos, mucho menos mantenimiento y un mapa que se mantiene al día sin mí.

## Qué puedes hacer

- **Buscar cualquier cosa.** Escribe un cable, un punto de intercambio, un centro de datos, un operador o una ciudad, y el mapa vuela hasta ahí.

- **Seguir un cable.** Haz clic en uno para iluminar toda su ruta y ver su longitud, el año en que entró en servicio y, cuando se ha hecho público, quiénes son sus dueños. Por ahora, 40 cables tienen dueños identificados.

- **Seguir la fibra por tierra.** En África, haz clic en una ruta de fibra para ver quién la opera y desde cuándo funciona. Las rutas planeadas o en construcción aparecen punteadas.

- **Ver qué llega a cada lugar.** Haz clic en una estación de aterrizaje y se iluminan todos los cables que llegan ahí.

- **Mirar dentro de un punto de intercambio.** Haz clic en uno para ver cuántas redes tiene, con líneas trazadas hasta cada centro de datos al que llega. DE-CIX Frankfurt, por ejemplo, muestra 1.020 redes repartidas en 26 edificios.

- **Ver el tamaño de un vistazo.** Los centros de datos y los puntos de intercambio se dibujan más grandes cuantas más redes tienen, así que los lugares que de verdad importan resaltan solos.

- **Girar el mundo.** piri se abre como un globo. Puedes cambiar a un mapa plano, a una perspectiva inclinada, a las imágenes Blue Marble de la NASA o al relieve, cada uno con mapa base de día o de noche. En 23 ciudades puedes acercarte hasta ver los edificios en 3D.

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

- **1.1.5, 21 de diciembre de 2026.** piri sigue funcionando cuando falla algo de lo que depende. Si no carga el mapa base, los cables, los sitios y la búsqueda aparecen sobre un fondo liso con una nota. Sin WebGL, el menú explica por qué el mapa no arranca. Los valores de enlace que no sirven se quitan de la dirección.

- **1.1.4, 20 de diciembre de 2026.** piri ahora se abre con el tema Día y el mapa plano, ajustado para que todo el mundo quepa en la ventana. El tema o la vista que elegiste antes sigue mandando.

- **1.1.3, 20 de diciembre de 2026.** piri tiene un logo nuevo: una «p» cuyo aro es el núcleo de un cable. Los botones seleccionados (Día y Noche, las vistas del mapa y las pestañas de la lista) ahora se ven igual. En el móvil el botón de minimizar apunta hacia abajo, y las casillas y el cursor de texto usan el verde azulado de piri.

- **1.1.2, 19 de diciembre de 2026.** Ya nadie puede dejarte fuera de tu cuenta. Antes, ocho contraseñas incorrectas para un mismo usuario, enviadas desde cualquier lugar, lo bloqueaban durante 15 minutos. Ahora el navegador desde el que ya has iniciado sesión tiene su propio límite. Si llegan muchos intentos a la vez, los que sobran reciben enseguida un aviso de que el servicio está ocupado.

- **1.1.1, 19 de diciembre de 2026.** El perfil de una red sigue a la vista al abrirla, aunque tengas desplegada la lista de lo que hay en el mapa. Y si eliges el mapa plano nada más cargar la página, el globo inicial ya no deshace tu elección.

- **1.1.0, 19 de diciembre de 2026.** Al abrir una red o un país se quita el sitio que tenías elegido, y Borrar deja el enlace limpio. El mapa se abre como globo desde el principio y lo sigue siendo al cambiar entre Día y Noche. El panel de una red indica cuántos de sus sitios declarados están en el mapa, por ejemplo 274 de 287. La capa de población se desvanece al acercarte a una ciudad, la barra de escala ya no sale cortada y South American Crossing figura con Cirion Technologies como propietario.

- **1.0.16, 19 de diciembre de 2026.** El botón Atrás vuelve a funcionar: al abrir una red, un país o un cable se añade un paso al historial del navegador, así que Atrás te lleva a lo que estabas viendo antes. La búsqueda de redes ya no se queda con resultados viejos, encuentra números AS escritos con ceros a la izquierda y trata los acentos igual que la búsqueda principal.

- **1.0.15, 18 de diciembre de 2026.** La búsqueda, los contadores y los filtros están listos antes. Hasta ahora esperaban a que terminara de cargar el mapa de fondo, aunque sus datos ya hubieran llegado. Con una conexión lenta eso ahorra unos segundos.

- **1.0.14, 18 de diciembre de 2026.** El mapa aparece mucho más rápido. Los cables, los centros de datos y los puntos de intercambio solo se dibujaban cuando el mapa de fondo había terminado de cargar. Ahora se dibujan primero, en cuanto la página está lista: en una prueba con una conexión de 10 Mbps aparecieron en unos 1,5 segundos en lugar de 6. El archivo que alimenta la búsqueda y los filtros también pesa cerca de un 40% menos.

- **1.0.13, 18 de diciembre de 2026.** Dos novedades. La nueva opción “Population density”, en “Map views”, colorea la tierra según los habitantes por km², con la estimación para 2025 del GHSL de la Comisión Europea. Queda por debajo de los cables y los centros de datos, así que se ve dónde está la infraestructura respecto a dónde vive la gente. Además, piri ya tiene inicio de sesión opcional, pensado para funciones que más adelante necesitarán una cuenta. Hoy nada en el mapa la pide. Las cuentas se crean con un código de invitación o con aprobación, y piri solo guarda el nombre de usuario y un hash de la contraseña, sin correo electrónico.

- **1.0.12, 17 de diciembre de 2026.** Una actualización de seguridad. La biblioteca del mapa, MapLibre GL JS, pasó de la versión 5.6.0 a la 5.24.2 para cerrar un fallo publicado en la forma en que limpia los créditos del mapa. En piri el riesgo era bajo, porque la política de seguridad de contenido del sitio ya bloqueaba el ataque. Ahora una revisión semanal audita las bibliotecas incluidas.

- **1.0.11, 16 de diciembre de 2026.** Los números de “On the map now” son correctos desde que se abre el mapa. A veces se calculaban justo antes de que el mapa plano se convirtiera en globo y seguían mal hasta que lo movías.

- **1.0.10, 16 de diciembre de 2026.** Una tanda de correcciones. La lista “On the map now” se dejaba muchos cables en la vista de globo (en una vista de África mostraba 58 de 351) y ahora los cuenta bien. Lo que eliges en la búsqueda se dibuja aunque su capa esté desactivada, los filtros de cables también se aplican a los cables resaltados de un país, las fichas abiertas ya no se cierran al cambiar un filtro que no tiene que ver, y las ventanas de satélites y terremotos se cierran al desactivar sus puntos.

- **1.0.9, 16 de diciembre de 2026.** Terremotos y fenómenos naturales más al día. Ahora el propio servidor de piri los consulta en el USGS y la NASA cada 30 minutos, en lugar de esperar a una tarea programada en GitHub que muchas veces solo se ejecutaba una o dos veces al día.

- **1.0.8, 16 de diciembre de 2026.** Vuelven los satélites. Se ocultaban cuando el archivo de posiciones tenía más de tres horas, y resultó que eso pasaba casi todo el día. Ahora el archivo incluye la órbita de cada satélite y es tu navegador el que calcula dónde está, más o menos una vez por minuto. Galileo y GLONASS tienen su propia entrada en el filtro, la búsqueda ya no distingue acentos (“dusseldorf” encuentra Düsseldorf), al desactivar los cables submarinos también desaparecen los que había resaltado la vista de un país, y al pasar de una ciudad en 3D al globo el mapa vuelve a alejarse.

- **1.0.7, 14 de diciembre de 2026.** El pie del menú enlaza ahora con el historial completo de cambios en GitHub.

- **1.0.6, 14 de diciembre de 2026.** El mapa de día se ve más claro: los cables llevan un fino contorno oscuro para que los colores pálidos destaquen sobre tierra y mar, y el cable seleccionado se dibuja en tinta oscura en vez de blanco. Los símbolos del menú son ahora pequeños iconos dibujados que se ven igual en cualquier dispositivo, la ficha de detalle muestra primero el nombre y el texto crece con el tamaño de letra de tu navegador.

- **1.0.5, 14 de diciembre de 2026.** Probado en un móvil emulado con pantalla táctil: al seleccionar algo, su ficha se abre arriba del todo en el panel inferior y el mapa lo encuadra en la zona visible de encima; la cabecera del menú ya no se come el panel, y la escala y la atribución del mapa ya no estorban. En el modo noche, el enlace para saltar a la búsqueda y la atribución del mapa se leen sin esfuerzo. Las páginas de créditos de datos y de “página no encontrada” por fin tienen el aspecto de piri, en claro y en oscuro, y el mapa, los marcadores y la leyenda comparten una sola paleta de colores.

- **1.0.4, 14 de diciembre de 2026.** La lista *On the map now* solo cuenta los cables y rutas de fibra que el mapa dibuja de verdad en tu vista, así que en Londres ya no aparecen cables que solo pasan cerca, y los tipos sin nada a la vista se ocultan. Las secciones del menú ahora son encabezados entre los que se puede saltar con un lector de pantalla, los símbolos de los botones ya no se leen en voz alta y el tabulador llega al menú antes que a los controles del mapa. Una dirección mal escrita muestra ahora una página de “no encontrada” en condiciones.

- **1.0.3, 14 de diciembre de 2026.** El mapa ya tiene una versión en texto: la sección *On the map now* enumera los cables, estaciones de amarre, centros de datos, puntos de intercambio y rutas de fibra que se ven, y respeta tus capas y filtros. Los enlaces compartidos de redes y países dibujan sus resaltados al instante, y los resaltados conservan su forma, así que el color nunca es la única pista. La búsqueda, los resultados de los filtros y un nuevo enlace para saltar a la búsqueda funcionan con lectores de pantalla, y en el móvil la página ya no se amplía al tocar el cuadro de búsqueda.

- **1.0.2, 14 de diciembre de 2026.** Una versión de pulido. Los filtros que nunca podían dar resultados quedan ocultos hasta que los datos puedan responderlos. Con el mapa alejado, los centros de datos y puntos de intercambio que se superponen se apartan para que se vean los cables y los nombres de lugares. El texto pequeño se lee mejor, los filtros de desastres naturales usan muestras de color que coinciden con el mapa, las filas de capas son más fáciles de tocar en el móvil y ya puedes añadir piri a tu pantalla de inicio.

- **1.0.1, 14 de diciembre de 2026.** Todo lo que encuentres tiene ahora su propio enlace para compartir: un cable, un centro de datos, la huella de una red o un país entero. Las fichas de detalle conectan el mapa: un cable muestra sus estaciones de amarre agrupadas por país y una estación de amarre, los centros de datos y puntos de intercambio cercanos. Con el mapa del mundo entero a la vista, todo se ve más despejado y los cables destacan.

- **1.0.0, 13 de diciembre de 2026.** La primera versión estable. Cables submarinos, estaciones de amarre, centros de datos, puntos de intercambio de internet y fibra africana en un solo mapa, con búsqueda por red, empresa o país, posiciones de satélites con sus detalles y comprobaciones automáticas de que el sitio en vivo funciona como debe.

- **0.15.0, 13 de diciembre de 2026.** Los países se asignan ahora con cuidado: cada sitio lleva un código de país estándar tomado de su fuente, y los países de un cable salen de las estaciones de amarre a las que de verdad se conecta. Los cables que cruzan la línea de cambio de fecha en el Pacífico ya no muestran el mundo entero al acercarse, sino el Pacífico.

- **0.14.0, 13 de diciembre de 2026.** Las vistas del mapa (globo, plano, perspectiva, imágenes de la Tierra, relieve y ciudades en 3D) aparecen ahora abiertas arriba del todo en el menú. Si falla la actualización de los satélites, el mapa conserva las últimas posiciones buenas en lugar de perderlas.

- **0.13.0, 13 de diciembre de 2026.** Datos más frescos sin reconstruir el sitio. Los terremotos, los fenómenos naturales y las posiciones de los satélites se revisan cada dos horas, el catálogo de redes dos veces al día y los datos de infraestructura a diario. Cada archivo se comprueba antes de publicarse, y nunca un dato más viejo reemplaza a uno más nuevo.

- **0.12.0, 13 de diciembre de 2026.** Más rápido en el móvil y con conexiones lentas. Al buscar una red ya no se descarga el catálogo entero, sino un pequeño índice de nombres; la búsqueda en el mapa ya no se traba mientras escribes y los móviles usan menos memoria.

- **0.11.0, 13 de diciembre de 2026.** Cada cable, estación de amarre, centro de datos y punto de intercambio tiene ahora un identificador permanente, que no cambia aunque cambien su nombre o su posición. Cada registro indica además de dónde salió su información y cuándo.

- **0.10.0, 13 de diciembre de 2026.** Actualizaciones más seguras: cada versión nueva del sitio entra de una sola vez y se comprueba, y si algo falla vuelve sola la anterior. Si una capa no carga, las demás siguen apareciendo, y la lista de fuentes bajo el menú pasó a ser un único enlace a los créditos de datos.

- **0.9.0, 13 de diciembre de 2026.** Un menú más limpio que pone la infraestructura primero, con un botón de Actualizar arriba. Las estaciones de aterrizaje ahora son anclas turquesa. Se quitaron las capas de aviones y barcos: piri se concentra en internet.

- **0.8.1, 13 de diciembre de 2026.** Elige una red o una empresa y el mapa se acerca a su huella, resalta cada sitio que declara y atenúa todo lo demás.

- **0.8.0, 13 de diciembre de 2026.** Busca cualquier red por su número de AS o por el nombre de la empresa y mira todos los centros de datos y puntos de intercambio donde declara presencia. Abre un punto de intercambio para ver quién está conectado, o elige un país para ver un perfil de sus centros de datos, puntos de intercambio, cables y redes.

- **0.7.1, 13 de diciembre de 2026.** En el celular, el menú ahora empieza plegado, así que lo primero que ves es el mapa. Por dentro, cada publicación comprueba que las teselas del mapa realmente se estén sirviendo.

- **0.7.0, 13 de diciembre de 2026.** La capa de satélites ahora abarca todo el catálogo activo, no solo Starlink, y la mayoría de los satélites muestra su operador y su hardware. Por dentro, piri ya puede cargar el mapa por partes en teselas vectoriales, para que el navegador descargue solo la zona que estás mirando. Ese modo se activó el mismo día.

- **0.6.7, 13 de diciembre de 2026.** Más espacio para el mapa: oculta el menú y el mapa ocupa toda la pantalla; en el celular, el menú se convierte en un panel que sube desde abajo. Los controles están agrupados en secciones que se pueden plegar, la búsqueda queda arriba, / te lleva directo a ella y el mapa se dibuja más rápido.

- **0.6.6, 13 de diciembre de 2026.** Marcadores que se distinguen de un vistazo: cuadrados azules para los centros de datos, rombos violeta para los puntos de intercambio y un ícono de onda sísmica para los sismos. Una sola capa de satélites con filtros por constelación, operador, tipo de hardware y año de lanzamiento, y además densidad histórica de tráfico aéreo y marítimo.

- **0.6.5, 13 de diciembre de 2026.** Dueños para 40 cables, frente a 12: más anuncios de operadores y una actualización semanal desde Wikidata donde no hay anuncio. Las estimaciones de posición de Starlink ahora se recopilan solas, pero solo aparecen cuando activas la capa. Quien vuelve al sitio siempre ve los datos más recientes.

- **0.6.4, 13 de diciembre de 2026.** Cada capa de Tierra y espacio ahora indica con claridad si sus datos faltan, están desactualizados o fallaron, con un botón para reintentar. Por detrás, cada compilación comprueba que el mapa no supere un presupuesto de descarga, y solo se publica una lista explícita de archivos.

- **0.6.3, 13 de diciembre de 2026.** Vuela en 3D sobre 23 ciudades, con los edificios de OpenStreetMap a su altura real alrededor de los centros de datos. piri también es ahora más fácil de leer para buscadores y asistentes de IA, con una imagen para compartir dibujada con sus propios datos y un `llms.txt`.

- **0.6.2, 13 de diciembre de 2026.** De quién es cada cable: los detalles ahora muestran los dueños reportados, el tipo de evidencia y su fecha, con una nota cuando la información es parcial o antigua. Por ahora hay 12 cables con propiedad documentada, a partir de anuncios públicos de Google Cloud, Meta, Telxius, Seaborn Networks y Global Cloud Xchange.

- **0.6.1, 13 de diciembre de 2026.** Instantáneas semanales confiables: si una fuente llega vacía, rota o con muchos menos registros que la semana anterior, se descarta y se conserva la última copia buena. El pie de página muestra qué tan reciente es cada fuente. El globo ya aparece al abrir la página, y las vistas Blue Marble y de relieve funcionan. Cada fuente ahora tiene su crédito en el propio mapa.

- **0.6, 13 de diciembre de 2026.** Primero la infraestructura: los eventos de la Tierra, los satélites y las capas de tráfico quedan apagados hasta que los activas, y solo entonces se cargan. Las imágenes de la NASA y el relieve se instalan en el propio servidor de piri.

- **0.5, 13 de diciembre de 2026.** Vistas de globo, plana y en perspectiva. Sismos del USGS y eventos naturales de la NASA, actualizados cada 30 minutos. Estimaciones opcionales de posición de satélites.

- **0.4, 13 de diciembre de 2026.** Mapas de día y de noche, filtros de cables por dueño, proveedor y estado, un botón para dejar comentarios, y la versión y la fecha de compilación en el pie de página.

- **13 de diciembre de 2026.** Fibra terrestre en toda África gracias a AfTerFibre, líneas de cada punto de intercambio a sus centros de datos y refuerzo poscuántico.

- **12 de diciembre de 2026.** Primera versión pública: cables submarinos, estaciones de aterrizaje, centros de datos y puntos de intercambio, con búsqueda.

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
