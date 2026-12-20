---
title: "De Bekchi a DeviceHawk"
author: Mehmet Akcin
language: es-CO
published: 2026-12-11
updated: 2026-12-20
canonical: https://mehmet.akcin.net/es/blog/bekchi-seguridad-red-de-casa/
---

# De Bekchi a DeviceHawk

Antes se llamaba Bekchi. La versión original para Mac se retiró. DeviceHawk está en pruebas privadas para Mac con chip de Apple y macOS 13 o posterior.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-11

¿Ese dispositivo que no reconoces será el televisor, la impresora o un celular? DeviceHawk te muestra cuáles respondieron en la red de tu casa. Puedes ponerles un nombre familiar y guardar el modelo y la versión del software en tu Mac.

[Visita devicehawk.app](https://devicehawk.app/)

[Prueba la demo interactiva](https://devicehawk.app/#demo). Explora una casa con 24 dispositivos y descubre cuáles son los tres que necesitan atención. La demo usa datos de ejemplo y no analiza tu red Wi-Fi.

## Ver cómo funciona

- **Elige un dispositivo**. Ábrelo en el panel y compara el modelo con el que aparece en la configuración del televisor.
- **Ponle un nombre**. Cuando sepas cuál es, elige Identify device y guárdalo como “Televisor de la sala”.
- **Guarda la versión**. Copia la versión exacta del software que aparece en el televisor. También puedes guardar el enlace HTTPS del fabricante.
- **Vuelve a revisar**. Elige Scan Now para crear otro informe. Si ves un aviso, compara el modelo y la versión antes de actualizar.

Tu lista de dispositivos y el historial de revisiones se guardan en tu Mac. La aplicación descarga avisos públicos sin enviar tu lista. No tienes que crear una cuenta.

DeviceHawk compara los datos disponibles con los registros recientes y modificados de NVD y el catálogo de vulnerabilidades explotadas de CISA. Algunos equipos no comparten suficiente información. Un informe sin avisos no garantiza que todo esté seguro.

Archivo de Bekchi 0.25.0 (retirado)

## En pocas palabras

- **Qué es.** Bekchi es una app gratuita para Mac que revisa cada aparato conectado a la red de tu casa, desde el televisor y las cámaras hasta los enchufes inteligentes, los parlantes y la nevera, y te dice en palabras sencillas qué es inseguro y cómo arreglarlo.

- **Qué busca.** Fallas que los atacantes están usando ahora mismo, puertas abiertas peligrosas como Telnet o la depuración de Android, contraseñas de fábrica si se lo pides, actualizaciones de firmware pendientes y televisores que reportan lo que ves.

- **Cómo lo sabe.** Cuando el aparato lo permite, lee el modelo y la versión exacta de su firmware, y luego revisa los registros oficiales de vulnerabilidades para esa versión. Así hay menos falsas alarmas.

- **Los resultados se quedan en tu Mac.** Sin cuenta, sin nube, sin registrarte en nada.

- **Gratis, pero no de código abierto.** A diferencia de mis otras herramientas, esta es por ahora de código cerrado, mientras trabajo en una versión para el App Store.

Hoy en una casa cualquiera hay decenas de cosas conectadas al wifi. La mayoría se configuró una vez y nunca más se actualizó. La cámara del garaje sigue con la contraseña que traía de fábrica, el televisor le manda en silencio a una empresa de publicidad lo que ves, y el router quizás tiene una falla que ya se está usando en ataques. Todo eso está en la misma red que tu portátil y los iPads de tus hijos. Y no ves nada de eso.

Quería algo que revisara todos los días y me avisara como me gustaría que me avisara un ingeniero de seguridad: qué aparato, qué pasa, qué tan grave es y exactamente qué ajuste cambiar. Primero busqué. Fing es bueno para listar aparatos, y algunas apps más nuevas agregan un puntaje de seguridad. Ninguna de las que revisé dice comparar el firmware real de cada aparato con las fallas que se están explotando esta semana, y ninguna menciona la preparación poscuántica. Así que hice Bekchi.

## Por qué el nombre

*Bekçi* es la palabra turca para el sereno, el vigilante nocturno. En las ciudades otomanas, y todavía hoy en los barrios de Turquía, el *bekçi* recorre las calles de noche para que los demás puedan dormir. No te arregla la puerta. Te avisa que quedó abierta. Ese es el trabajo.

## Qué revisa

- **Quién está en tu red.** Recorre la red, escucha los nombres que los aparatos anuncian de sí mismos y busca el fabricante de cada uno.

- **Qué es exactamente cada aparato.** Muchos te dicen su modelo y su firmware si les preguntas con buenos modales, entre ellos Roku, Chromecast, Sonos, Philips Hue, televisores Samsung y Sony, Apple TV, los enchufes Shelly y Kasa, las impresoras de red y cada nodo eero. Bekchi solo lee. Nunca inicia sesión ni cambia nada.

- **Fallas conocidas en esa versión exacta.** Consulta la base de datos de vulnerabilidades del NIST, los registros oficiales de CVE, la base de datos de vulnerabilidades de la Unión Europea y las listas de Estados Unidos y la UE de fallas que se están explotando ahora. Si una falla se corrigió antes del firmware que tienes, Bekchi la oculta en vez de asustarte.

- **Puertas abiertas.** Telnet, depuración de Android, cámaras que transmiten sin contraseña, páginas de administración por HTTP sin cifrar y puertos que tu router abrió a internet sin preguntarte.

- **Privacidad.** Si quieres, con qué empresas habla cada aparato, incluidos los servicios que usan los televisores inteligentes para reportar lo que hay en pantalla, con el ajuste que lo apaga.

El panel se abre en tu navegador, ordena lo que necesita atención y muestra cómo arreglar cada cosa. Ve marcando en la lista de arreglos lo que ya hiciste, y el siguiente escaneo confirma que de verdad quedó resuelto. Con un clic sacas un informe de seguridad de tu casa para imprimir o guardar en PDF. También revisa la configuración de tu wifi y tus aparatos de casa inteligente con Matter y Thread.

## Lo que no puede hacer

Un escaneo de red solo ve lo que el aparato le muestra a la red. Muchísimos electrodomésticos no publican ninguna información de vulnerabilidades, así que un resultado limpio quiere decir que no se conoce nada, no que no haya nada. Actualizar el firmware sigue siendo la mejor defensa. Además, esta es una versión temprana. La probé en la red de mi casa y sé que habrá cosas por corregir a medida que más hogares la usen.

## ¿Está lista para las computadoras cuánticas?

Para las conexiones que Bekchi hace por su cuenta, sí, y viene activado. Cuando consulta los modelos de tus aparatos, solo acepta TLS 1.3 con el intercambio de claves híbrido X25519 + ML-KEM-768, así que lo que envía no se puede grabar hoy y descifrar después. Si una base de datos no lo soporta, Bekchi te lo dice y tú decides. También revisa cada aparato de tu red y te muestra cuáles siguen usando cifrado clásico.

Las actualizaciones van firmadas con ML-DSA-65, el estándar de firma poscuántica (FIPS 204). La app solo instala una versión firmada con la llave propia de Bekchi, así que si alguien alterara el archivo de este sitio, la actualización se rechazaría. Lo único que falta: la app no está firmada por Apple hasta que configure la cuenta de desarrollador.

## Cómo instalarla

No hay que instalar nada más: Bekchi trae su propio Python.

- Descomprime la descarga y arrastra **Bekchi** a Aplicaciones.

- La primera vez que la abras, macOS la va a bloquear porque todavía no está firmada. Ve a Configuración del Sistema › Privacidad y seguridad y haz clic en **Abrir de todas formas**. Si después macOS pregunta por *python3.13*, apruébalo igual: es el Python que trae Bekchi.

- Haz clic en **Permitir** cuando macOS pregunte por los dispositivos de tu red local, y luego en **Scan now**.

Las actualizaciones llegan solas. Cada vez que abres Bekchi, después de cada escaneo y al iniciar sesión, revisa este sitio por si hay una versión nueva. Si la hay, el panel muestra **Update now**: con un clic la descarga, verifica el checksum, la reemplaza en su lugar y vuelve a abrir la app. Sin ir al sitio web ni borrar archivos. Si prefieres que se instalen solas, escribe `bekchi config --auto-update on`.

## Qué hay de nuevo

**0.25.0** (12 de diciembre de 2026)

- **Adiós a la Terminal.** Cambia el nombre de un aparato, márcalo como revisado u oculta una vulnerabilidad que no aplica, todo desde el panel del aparato.

- **Ajustes dentro de la app.** Activa los escaneos diarios, los avisos de aparatos nuevos y las actualizaciones automáticas con un clic.

- **Un primer uso más amable.** El primer escaneo muestra qué está haciendo y por qué macOS pide acceso a tu red local. Si un escaneo falla, ves una frase clara y un botón para escanear de nuevo.

**0.24.0** (11 de diciembre de 2026)

- **Actualizaciones con firma poscuántica.** Cada versión va firmada con ML-DSA-65 (FIPS 204), y Bekchi rechaza cualquier actualización que no esté firmada con su propia llave.

- **Lista de arreglos.** Ve marcando lo que ya arreglaste. El siguiente escaneo confirma cada cosa o te avisa que sigue ahí.

- **Informe de seguridad de tu casa.** Con un clic sacas un informe limpio para imprimir o guardar en PDF.

- **Más aparatos dicen su versión.** Los enchufes Kasa, los televisores Sony y las impresoras de red ya informan su modelo y firmware exactos, y Bekchi te muestra cuándo eero tiene una actualización pendiente para cada nodo.

**0.23.1**

- Se arregló un cierre inesperado de `bekchi update` en Macs que también tenían una copia de desarrollo del código.

Bekchi es gratis para usar en redes que sean tuyas o que tengas permiso de revisar. Se entrega tal como está, sin garantía, y las condiciones completas están en la [licencia](https://mehmet.akcin.net/bekchi/License.txt). Me encantaría saber qué encuentra en tu red y en qué se equivoca. Me encuentras en [X](https://x.com/mhmdatx) o en [LinkedIn](https://www.linkedin.com/in/mehmet).

## Fuentes

1. [CISA, Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
2. [NIST, National Vulnerability Database](https://nvd.nist.gov)
3. [CVE Program, official CVE records](https://www.cve.org)
4. [ENISA, European Vulnerability Database](https://euvd.enisa.europa.eu)
5. [FIRST, Exploit Prediction Scoring System (EPSS)](https://www.first.org/epss/)
6. [PQ Ready, a post-quantum readiness checker](https://pq.akcin.net)
