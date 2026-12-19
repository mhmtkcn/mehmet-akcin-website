---
title: "Derbent: un chequeo de BGP que muestra su evidencia"
author: Mehmet Akcin
language: es-CO
published: 2026-12-13
updated: 2026-12-13
canonical: https://mehmet.akcin.net/es/blog/derbent-chequeo-bgp/
---

# Derbent: un chequeo de BGP que muestra su evidencia

Escribe un ASN, una dirección IP o un prefijo y mira cómo lo enruta internet: quién lo anuncia, con quién se conecta, qué rutas llegan a él, si los registros coinciden y si RPKI lo autoriza. Cada respuesta viene con su fuente.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-13

## En resumen

- **Derbent es un chequeo gratuito de BGP** en [bgp.akcin.net](https://bgp.akcin.net/). Escribe un ASN, una dirección IP o un prefijo y mira cómo lo enruta internet.

- **Muestra evidencia, no un puntaje.** Cada número viene del Routing Information Service de RIPE NCC, con la fuente y la hora en que se consultó. Si una fuente no responde, lo dice en vez de adivinar.

- **Está listo para la era poscuántica.** Tu navegador se conecta con TLS 1.3 y el intercambio híbrido X25519 + ML-KEM-768, por HTTP/2 y HTTP/3, y mi propia herramienta [PQ Ready](https://pq.akcin.net/) lo califica como listo.

- **Trata a todas las redes por igual,** incluida la de EdgeUno. El código es abierto, con licencia BSD.

Quien opera una red se hace las mismas preguntas todas las semanas. ¿Mi prefijo nuevo se ve en todas partes o solo en algunas? ¿El ROA que acabo de crear sí coincide con el anuncio? ¿Con qué redes está conectada esta red? ¿Los registros de enrutamiento dicen lo mismo que BGP? Los datos para responder todo eso son públicos, pero están repartidos en varias API, y leer JSON crudo a las dos de la mañana no tiene nada de divertido.

Derbent reúne esas respuestas en una sola página.

## Por qué ese nombre

En el Imperio otomano, un *derbent* era un paso custodiado en un camino principal. Los pueblos vecinos mantenían el camino seguro y vigilaban quién pasaba, y a cambio quedaban exentos de algunos impuestos. Toda caravana tenía que cruzar uno. Las rutas BGP son el mismo tipo de camino: todo lo que viaja por internet pasa por ellas, y alguien tiene que estar pendiente de quién las usa.

## Qué muestra

- **Para una red (ASN):** quién la tiene, cuántos prefijos IPv4 e IPv6 ve el mundo, cuántos de los colectores de rutas de RIPE la ven, una muestra de sus vecinos dibujada como grafo y si sus anuncios coinciden con lo que tiene registrado en los registros de enrutamiento (IRR).

- **Para una dirección IP o un prefijo:** si está anunciado, qué redes lo originan y una verificación RPKI para cada origen: válido, inválido o sin ROA que lo cubra.

- **Para un prefijo, las rutas que toma:** Derbent puede cargar una muestra de los caminos AS que los colectores de RIPE vieron hacia él, agrupados y ordenados según cuántas veces apareció cada uno. Así ves qué redes hay entre los colectores y el origen. El orden es el que anunció BGP, no un contrato entre esas redes.

- **Una verificación rápida de origen:** dale un ASN y un prefijo y te dice si RPKI autoriza esa pareja.

La versión 0.3 divide cada informe en pestañas: resumen, prefijos relacionados, rutas, seguridad del enrutamiento y la evidencia sin procesar. Haz clic en cualquier red o prefijo de un informe para consultarlo enseguida. Tus búsquedas recientes se guardan solo en tu navegador y puedes borrarlas. La página funciona en español, inglés, portugués y turco, y todo lo que muestra también está disponible en JSON, así que puedes usarla desde un script.

## Lo que no afirma

A las herramientas de enrutamiento les encanta dar un solo puntaje de salud. Derbent no tiene uno, porque no hay una forma honesta de calcularlo. En cambio, es cuidadoso con lo que significan los datos. Los datos de RIS son una foto, no una transmisión en vivo. Que dos redes sean vecinas no dice nada sobre quién le paga a quién. RPKI verifica quién está autorizado a originar un prefijo, no la ruta completa, así que Derbent nunca dice que algo es un secuestro o una fuga de rutas. Y una fuente que no respondió aparece como no disponible, nunca como cero.

## ¿Está listo para las computadoras cuánticas?

Sí, donde importa. Todo lo que va entre tu navegador y Derbent usa TLS 1.3 con el intercambio de claves híbrido X25519 + ML-KEM-768, tanto en HTTP/2 como en HTTP/3. Las versiones antiguas de TLS están desactivadas. Un cliente demasiado viejo para ML-KEM todavía puede conectarse con X25519 clásico, pero todos los navegadores actuales usan el híbrido. PQ Ready le da 96 de 100.

Todavía no: dos cosas que no dependen de mí. El certificado sigue firmado con un algoritmo clásico, como el de cualquier sitio web, porque las autoridades de certificación públicas aún no pueden emitir certificados poscuánticos para navegadores. Y la conexión de Derbent a los servidores de RIPE todavía usa intercambio de claves clásico, porque ellos aún no ofrecen ML-KEM. El día que lo ofrezcan, Derbent lo usará por sí solo. De todos modos, lo que consulta allí son datos públicos de enrutamiento.

## Qué ha cambiado

- **Corrección, 13 de diciembre de 2026.** Las redes muy grandes ahora cargan más de su informe. La primera consulta a RIPEstat para una red como Cloudflare puede tardar más de 15 segundos y devolver más de 5 MB, y antes Derbent se rendía. Ahora espera más y acepta respuestas más grandes. Si RIPEstat aun así no responde a tiempo, el informe lo dice con claridad, y volver a intentarlo un minuto después suele ser rápido.

- **Actualización del sitio, 13 de diciembre de 2026.** El menú de apariencia ahora es un botón de día/noche bien visible en la barra superior: cada clic alterna entre Automático, Día y Noche. El sitio también les explica a los buscadores y asistentes de IA de qué se trata, con una imagen para compartir hecha a partir de un informe real, datos estructurados, un resumen en texto plano en [bgp.akcin.net/llms.txt](https://bgp.akcin.net/llms.txt) y una breve descripción para navegadores sin JavaScript.

- **0.4, 13 de diciembre de 2026.** Más rápido. Los resultados ahora aparecen por partes, a medida que responde cada fuente, gracias al nuevo endpoint de transmisión `/api/v1/diagnose-stream`, en lugar de esperar a la más lenta. Las consultas idénticas comparten una sola solicitud a RIPEstat, las respuestas recientes se guardan cinco minutos y la página es más liviana y tu navegador la guarda en caché. Las redes muy grandes todavía pueden tardar, porque la velocidad de la primera consulta depende de RIPEstat.

- **0.3.1, 13 de diciembre de 2026.** Apariencia de día, de noche o la del sistema, que tu navegador recuerda. La página ahora muestra su versión, la hora de compilación y la revisión del código, también disponibles en `/api/v1/version`. Un formulario de comentarios abre un correo ya redactado en tu propia aplicación de correo; Derbent no envía ni guarda nada.

- **0.3, 12 de diciembre de 2026.** Informes divididos en pestañas, con clic para consultar cualquier red o prefijo. Caminos AS observados para un prefijo, con el nuevo `/api/v1/paths`. Prefijos relacionados, verificaciones RPKI individuales y búsquedas recientes guardadas solo en tu navegador.

- **0.2, 12 de diciembre de 2026.** Un tablero nuevo: cifras principales, barras de visibilidad en RIS, una barra de consistencia de registros, un grafo de vecinos observados y una tabla de prefijos con filtro.

- **0.1, 12 de diciembre de 2026.** Primera versión pública en bgp.akcin.net: informes de redes, IP y prefijos, la verificación de origen RPKI y la API JSON, en cuatro idiomas.

## Pruébalo

Abre [bgp.akcin.net](https://bgp.akcin.net/) y escribe tu propio ASN. Desde una terminal:

```
curl 'https://bgp.akcin.net/api/v1/diagnose?resource=AS13335'
curl 'https://bgp.akcin.net/api/v1/rpki?asn=AS13335&prefix=1.1.1.0/24'
curl 'https://bgp.akcin.net/api/v1/paths?resource=1.1.1.0/24'
curl 'https://bgp.akcin.net/api/v1/version'
```

O corre tu propia copia. Es un solo programa pequeño en Go, sin base de datos:

```
git clone https://github.com/mhmtkcn/derbent
cd derbent && go run .
```

Derbent es una versión temprana y no comercial, y los datos son de RIPE NCC, sujetos a sus condiciones de uso. El código está en [github.com/mhmtkcn/derbent](https://github.com/mhmtkcn/derbent). Si muestra algo equivocado sobre tu red, o quieres una verificación que todavía no tiene, abre un issue o escríbeme en [X](https://x.com/mhmdatx) o [LinkedIn](https://www.linkedin.com/in/mehmet).

## Créditos de los datos

Todos los resultados de enrutamiento, registros y RPKI de Derbent vienen de [RIPEstat](https://stat.ripe.net/), operado por RIPE NCC, y los datos de los colectores de rutas que hay detrás vienen del [Routing Information Service](https://www.ripe.net/analyse/internet-measurements/routing-information-service-ris/) de RIPE NCC. Ese servicio existe porque cientos de redes en todo el mundo comparten con él sus sesiones BGP. Derbent usa los datos según los [términos y condiciones de RIPEstat](https://www.ripe.net/about-us/legal/ripestat-service-terms-and-conditions/), con fines no comerciales, y cada informe vincula cada cifra con su fuente y su hora de consulta. Gracias a RIPE NCC y a todas las redes que comparten sus rutas con RIS.

## Fuentes

1. [Derbent, live at bgp.akcin.net](https://bgp.akcin.net/)
2. [Derbent on GitHub](https://github.com/mhmtkcn/derbent)
3. [RIPEstat Data API, the source of Derbent’s routing data](https://stat.ripe.net/docs/data-api/ripestat-data-api)
4. [RIPE NCC Routing Information Service (RIS)](https://www.ripe.net/analyse/internet-measurements/routing-information-service-ris/)
5. [RIPEstat service terms and conditions](https://www.ripe.net/about-us/legal/ripestat-service-terms-and-conditions/)
6. [RFC 6811: BGP prefix origin validation with RPKI](https://www.rfc-editor.org/rfc/rfc6811)
7. [PQ Ready, a post-quantum readiness checker](https://pq.akcin.net)
