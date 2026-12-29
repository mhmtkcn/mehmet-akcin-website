---
title: "El día que generamos la clave raíz del DNS"
author: Mehmet Akcin
language: es-CO
published: 2026-12-12
updated: 2026-12-29
canonical: https://mehmet.akcin.net/es/blog/el-dia-que-generamos-la-clave-raiz-del-dns/
---

# El día que generamos la clave raíz del DNS

Ocho segundos en el registro y 35 páginas de instrucciones. Lo que hice en la primera ceremonia y lo que todavía aplico como ingeniero y CEO.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-12

Hay dos líneas en el [registro del 16 de junio de 2010](https://data.iana.org/ksk-ceremony/1/kskgen-20100616-211906.log) que quiero mostrarles. A las `21:19:16 UTC` la máquina empezó a generar un par de claves. A las `21:19:24` confirmó que había terminado.

Ocho segundos. El [guion que seguimos](https://data.iana.org/ksk-ceremony/1/ceremony1-script.pdf) tiene 35 páginas.

Ese día yo estaba en Culpeper, Virginia. En la primera página, al lado de mi nombre, aparecen las letras **CA**. Significan Ceremony Administrator. Me correspondió dirigir la primera ceremonia de ICANN para generar la clave de firma de claves (KSK) que se usaría en producción en la raíz del DNS.

Culpeper, Virginia, 16 de junio de 2010. Soy el de camisa roja y corbata negra, en la mesa del frente.

## Cómo llegué a esa sala

Cuando entré a ICANN en 2006, L-root, uno de los 13 servidores raíz del DNS, operaba desde un solo lugar. Formé parte del equipo que desplegó anycast por primera vez en L-root. Empezamos con [Los Ángeles y Miami](https://archive.icann.org/en/meetings/losangeles2007/files/losangeles/presentation-ccnso-iana-updates-davies-30oct07.pdf#page=13). Podíamos responder desde dos ciudades a consultas dirigidas a la misma dirección IP. Si una sede quedaba fuera de servicio, el tráfico podía llegar a la otra.

En marzo de 2013, [Joe Abley documentó 273 nodos en 143 ubicaciones](https://datatracker.ietf.org/doc/html/draft-jabley-dnsop-anycast-mapping-00#section-3). Ese año salí de ICANN.

Anycast nos ayudó a hacerle llegar una respuesta al usuario. DNSSEC abordaba otra pregunta. ¿Cómo podía el resolvedor comprobar que esa respuesta era auténtica?

## Mi trabajo en Culpeper

Fui parte del [equipo original que diseñó DNSSEC para la raíz](https://archive.icann.org/en/meetings/nairobi2010/bitcache/Signing%20the%20Root%20-%20Kim%20Davies%2C%20IANA-vid%3D9503%26disposition%3Dattachment%26op%3Ddownload.pdf#page=49). ICANN y VeriSign trabajaron juntos con el apoyo de la NTIA del Departamento de Comercio de Estados Unidos. El 16 de junio, como administrador de la ceremonia, ejecuté los pasos que generaron la primera KSK de producción de la raíz. ICANN quedó a cargo de su custodia. Los responsables de criptografía, los testigos y los auditores supervisaron el proceso.

La KSK firma el conjunto de claves públicas de la zona raíz. Otras claves firman los datos de la zona. A partir de una clave raíz de confianza, el resolvedor puede seguir la cadena de firmas y registros de delegación hasta un dominio firmado.

Por eso importan los demás nombres de la primera página. Se puede ver quién era responsable de cada paso, [mirar la ceremonia desde tres ángulos](https://www.iana.org/dnssec/ceremonies/1) y comparar lo que hicimos con el guion. Dieciséis años después, cualquiera puede revisar mi trabajo.

Tres días después [hablé con Webrazzi en turco](https://webrazzi.com/2010/06/19/icann-turk-muhendis-ile-dnssec-ve-web-guvenligi-hakkinda-konustuk/). El 12 de julio dirigí la [segunda ceremonia en El Segundo](https://www.iana.org/dnssec/ceremonies/2), California. El 15 de julio [se publicó el ancla de confianza de la raíz](https://www.iana.org/archive/root-dnssec-launch/launch-status-updates).

## Del DNS a la distribución de contenido

En Microsoft ayudé al equipo de DNS a mejorar la compatibilidad del servidor con los estándares del IETF. Luego quise trabajar en lo que pasa después de obtener una dirección. ¿Cómo se le entrega un archivo grande a alguien que está a miles de kilómetros? Eso me llevó a las redes de distribución de contenido y más tarde a la red global de Yahoo.

## Por qué sigo programando

Hoy soy CEO de EdgeUno. Llegué aquí como ingeniero. Sigo programando por las noches y los fines de semana.

Puedo ver la nueva clave DNSSEC en mi servidor, pero es posible que el resolvedor de un usuario todavía tenga las claves anteriores en caché. ¿Qué pasa si empiezo a firmar solo con la nueva?

Quería que [la herramienta de verificación de Ferman](https://github.com/mhmtkcn/ferman-dns#automated-rollover-checks) ayudara a responder esa pregunta antes de publicar el cambio. Compara la zona propuesta con la actual y con los registros DS de la zona superior. Le pide al operador datos sobre [cuánto tiempo pueden seguir en caché las claves anteriores](https://www.rfc-editor.org/rfc/rfc7583.html). La decisión de retirar una clave queda en manos de una persona.

Vuelvan al registro y busquen `19036`. Esa era la etiqueta de la clave. Unas semanas después de esos ocho segundos en Culpeper, los operadores de DNS de todo el mundo podían usar ese número para reconocer la clave que generamos.

## Fuentes

1. [IANA · Root KSK Ceremony 1 · Recordings](https://www.iana.org/dnssec/ceremonies/1)
2. [ICANN · Ceremony 1 · PDF](https://data.iana.org/ksk-ceremony/1/ceremony1-script.pdf)
3. [IANA · kskgen · 2010-06-16](https://data.iana.org/ksk-ceremony/1/kskgen-20100616-211906.log)
4. [IANA · Root DNSSEC Launch Status Updates](https://www.iana.org/archive/root-dnssec-launch/launch-status-updates)
5. [IANA · Root KSK Ceremony 2](https://www.iana.org/dnssec/ceremonies/2)
6. [Webrazzi · Mehmet Akcin · 19.06.2010](https://webrazzi.com/2010/06/19/icann-turk-muhendis-ile-dnssec-ve-web-guvenligi-hakkinda-konustuk/)
7. [ICANN · Update on IANA · 2007, p. 13](https://archive.icann.org/en/meetings/losangeles2007/files/losangeles/presentation-ccnso-iana-updates-davies-30oct07.pdf#page=13)
8. [J. Abley · L-Root Anycast Node Identification · March 2013](https://datatracker.ietf.org/doc/html/draft-jabley-dnsop-anycast-mapping-00#section-3)
9. [Ferman · DNSSEC](https://github.com/mhmtkcn/ferman-dns#automated-rollover-checks)
10. [IETF · RFC 7583 · DNSSEC Key Rollover Timing Considerations](https://www.rfc-editor.org/rfc/rfc7583.html)
11. [ICANN 37 · Root DNSSEC Design Team · Nairobi, 2010, p. 49](https://archive.icann.org/en/meetings/nairobi2010/bitcache/Signing%20the%20Root%20-%20Kim%20Davies%2C%20IANA-vid%3D9503%26disposition%3Dattachment%26op%3Ddownload.pdf#page=49)
12. [RFC 7108 · L-Root Anycast Nodes](https://www.rfc-editor.org/rfc/rfc7108.html)
