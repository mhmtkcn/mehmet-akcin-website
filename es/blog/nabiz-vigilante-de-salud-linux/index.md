---
title: "Nabız: tomarle el pulso a un servidor"
author: Mehmet Akcin
language: es-CO
published: 2026-12-13
updated: 2026-12-13
canonical: https://mehmet.akcin.net/es/blog/nabiz-vigilante-de-salud-linux/
---

# Nabız: tomarle el pulso a un servidor

Hekim mantiene mis servidores parchados. Nabız es la mano que toma el pulso: un vigilante pequeño que revisa CPU, memoria, discos, ancho de banda y servicios, y te avisa por Slack cuando algo anda mal, y cuando vuelve a estar bien.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-13

## En corto

- **Qué es.** Nabız es un vigilante pequeño y de código abierto para servidores Linux. Un solo binario en Go, solo con la biblioteca estándar, sin servidor central y sin telemetría.

- **Qué vigila.** CPU, memoria, swap, espacio en disco e inodos, ancho de banda, servicios de systemd, presión de recursos, montajes faltantes y errores de red. Chequeos opcionales de SMART/NVMe, GPU NVIDIA, temperatura y ECC.

- **Cómo avisa.** Slack, webhooks JSON, correo e informs SNMPv3 en la versión 0.3; colas independientes, Teams y traps SNMPv3 opcionales en la rama 0.4. Un receptor externo de heartbeat HTTPS permite detectar la ausencia del servidor.

- **Tranquilo por diseño.** Las advertencias de utilización esperan tres lecturas seguidas por defecto; las críticas se notifican de inmediato. La recuperación exige un valor más bajo.

- **Alertas post-cuánticas.** HTTPS y SMTP con TLS implícito ofrecen ML-KEM híbrido sobre TLS 1.3. El modo estricto lo exige; SNMPv3 clásico requiere autorización explícita y se rechaza en modo estricto.

Todas las caídas que recuerdo empezaron en silencio. Un disco que se llenó durante el fin de semana, un log que creció un poco más rápido de lo normal, un servicio que se murió a las 3 de la mañana y nadie lo notó hasta que lo notaron los clientes. La máquina lo sabía. Solo que no tenía cómo decírselo a nadie.

Los grandes sistemas de monitoreo resuelven esto bien, y si ya usas Zabbix, Nagios o Prometheus, sigue usándolos. Pero todos necesitan un servidor central, y las máquinas pequeñas, los equipos de laboratorio y las VMs sueltas muchas veces nunca se agregan. Quería algo que pudiera instalar en cualquier servidor Linux en un minuto, que vigilara sus propios signos vitales y hablara en un canal que yo ya leo. Nada que alojar, nada que mande datos para afuera. Así que escribí Nabız.

## Por qué el nombre

*Nabız* significa pulso en turco. Es lo primero que revisa un médico, antes de cualquier examen, porque en pocos segundos te dice si algo anda muy mal. Hekim, el médico, ya mantiene mis servidores parchados. Nabız es la mano en la muñeca. Se suma al resto de la familia: Ferman, Peyk, Zamantp, Sancak, Hekim y Kalkan.

Una mala hora en un disco. Un pico aislado no despierta a nadie: hacen falta tres lecturas seguidas por encima del 80% para lanzar una advertencia. Pasar del 95% es crítico de inmediato. El aviso de recuperación espera a que la lectura baje del 75%, así un valor que oscila alrededor de la línea no inunda el canal.

## Cómo decide que algo anda mal

Lo difícil del monitoreo no es medir. Es decidir cuándo molestar a una persona. Si avisas demasiado, la gente silencia el canal; si avisas tarde, ya no sirve. Nabız usa tres números, todos en la configuración:

- **Advertencia al 80%**, pero solo después de tres lecturas seguidas. Un backup que satura la CPU por un minuto no es noticia.

- **Crítico al 95%**, de inmediato. Un disco al 96% no necesita una segunda opinión.

- **Recuperado por debajo del 75%.** El espacio entre 75 y 80 es a propósito. Sin él, un valor que ronda el 80% mandaría “advertencia, recuperado, advertencia, recuperado” toda la tarde.

Mientras algo siga mal, llega un recordatorio por hora, no uno por minuto. Si una medición falla, por ejemplo un disco que no puede leer, cuenta como falla, nunca como sano. El silencio tiene que significar “todo bien”, no “no pude revisar”.

# ops-alerts

**ADVERTENCIA · disco / en edge-mia-01**`disco / 86% usado (3 lecturas ≥ 80%)`10:07

**CRÍTICO · disco / en edge-mia-01**`disco / 96% usado`10:09

**RECORDATORIO · sigue crítico**`disco / 95% usado, 1 h desde la primera alerta`11:09

**RECUPERADO · disco / en edge-mia-01**`disco / 73% usado`11:24

Así se ve el canal (ejemplo ilustrativo). Un mensaje cuando empieza, otro si empeora, un recordatorio cada hora mientras dura y uno cuando termina.

## Dos formas de usarlo

`nabiz check` toma dos lecturas con un segundo de diferencia, muestra lo que encontró y termina. No envía nada ni cambia nada, así que es seguro probarlo en cualquier máquina. `nabiz watch` es la versión que se queda corriendo: funciona como un servicio de systemd sin privilegios, escribe cada cambio de estado en el journal y envía las alertas.

Tú le dices qué importa en esa máquina: qué discos, qué enlaces de red y de qué velocidad, qué servicios. Por defecto solo vigila el sistema de archivos raíz. Por ejemplo, `"interfaces_mbps": {"eth0": 10000}` vigila las dos direcciones de un enlace de 10 Gbps, y `"services": ["nginx.service"]` vigila nginx.

## Lo único que puede arreglar, y por qué viene apagado

El vigilante continuo corre sin privilegios y nunca borra archivos. Un temporizador separado y opcional de systemd, ejecutado como root, puede limpiar archivos archivados del journal de más de 14 días, máximo una vez por hora, si confirma que el sistema de archivos del journal está crítico. Vuelve a medir y reporta el resultado. No borra archivos arbitrarios ni reinicia servicios o máquinas.

El ayudante viene desactivado y en modo de simulación. Revisa la política de retención de registros de auditoría y prueba en una VM desechable antes de habilitar la limpieza real.

## ¿Está listo para las computadoras cuánticas?

En HTTPS y SMTP con TLS implícito, el intercambio de claves está preparado para la era poscuántica, no toda la autenticación. Nabız ofrece tres grupos híbridos: X25519MLKEM768, SecP256r1MLKEM768 y SecP384r1MLKEM1024. Exige TLS 1.3 y verificación de certificados. SNMPv3 clásico requiere autorización explícita y se rechaza en modo estricto.

`preferred`por defecto

Ofrece primero ML-KEM híbrido. Si el webhook no lo soporta, vuelve a TLS 1.3 clásico y te avisa localmente.

Híbrido cuando se puedeNunca por debajo de TLS 1.3

`strict`el más seguro

Ofrece solo los tres grupos híbridos. Si el handshake no es híbrido, se detiene antes de que salga un solo byte de la alerta.

Híbrido o nadaLa alerta queda en cola y reintenta

`compatible`el más silencioso

Sigue ofreciendo híbridos, pero acepta TLS 1.3 clásico sin advertir. Para endpoints que no puedes cambiar.

Híbrido cuando se puedeSin aviso al volver a clásico

Las tres opciones de `pq_mode`. Todas exigen TLS 1.3, verifican el certificado y el nombre del host, y rechazan redirecciones y proxies.

Puedes revisar tu propio endpoint con `nabiz pq`. Hace un handshake real, no envía nada y reporta el intercambio de claves que realmente obtuvo, aparte de los algoritmos del certificado. Dos cosas todavía no son post-cuánticas: las firmas de los certificados, hasta que las autoridades certificadoras emitan certificados post-cuánticos, y lo que pase después de que tu proveedor de webhook descifre el mensaje. El intercambio híbrido protege el viaje, no el destino.

## Lo que todavía no tiene

La versión de desarrollo 0.3 en la rama principal incluye predicción de agotamiento de disco e inodos, presión de recursos en Linux, errores y pérdidas de red, chequeos de hardware, medición acotada del crecimiento de directorios, salida textfile para Prometheus, SMTP e informs SNMPv3. Un receptor externo de heartbeat HTTPS debe avisar si deja de recibir señales. Los chequeos de hardware dependen del sistema, permisos y herramientas opcionales.

La actualización 0.4 de notificaciones pasó CI y está disponible en el [pull request #2](https://github.com/mhmtkcn/nabiz/pull/2): colas persistentes independientes, rutas por severidad, tarjetas adaptativas de Teams, traps SNMPv3 opcionales, MIB configurable y `nabiz notify test` / `nabiz notify status`. Una falla de Slack no debería frenar una alerta SNMP al NOC.

Ambas versiones son experimentales. Falta validar hardware real, destinos de notificación, interoperabilidad del MIB y limpieza destructiva en entornos similares a producción. Los chequeos de servicios HTTP siguen planeados. Mantén el monitoreo externo para fallas del servidor.

## Pruébalo

```
git clone https://github.com/mhmtkcn/nabiz
cd nabiz && CGO_ENABLED=0 go build -trimpath -o nabiz ./cmd/nabiz
./nabiz check
```

Necesita Go 1.27.5 o más nuevo para compilar. Tiene licencia Apache y está en [github.com/mhmtkcn/nabiz](https://github.com/mhmtkcn/nabiz). Si lo usas en tus servidores, me gustaría saber qué detectó. Abre un issue o búscame en [X](https://x.com/mhmdatx) o [LinkedIn](https://www.linkedin.com/in/mehmet).

## Fuentes

1. [Nabız on GitHub](https://github.com/mhmtkcn/nabiz)
2. [FIPS 203: Module-Lattice-Based Key-Encapsulation Mechanism (ML-KEM)](https://csrc.nist.gov/pubs/fips/203/final)
3. [IETF draft: hybrid ECDHE and ML-KEM key agreement for TLS 1.3](https://datatracker.ietf.org/doc/draft-ietf-tls-ecdhe-mlkem/)
4. [systemd journalctl manual, including --vacuum-time](https://www.freedesktop.org/software/systemd/man/latest/journalctl.html)
5. [Hekim, the patching tool Nabız sits next to](https://github.com/mhmtkcn/hekim)
6. [PQ Ready, a post-quantum readiness checker](https://pq.akcin.net)
