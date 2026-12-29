---
title: "¿Por qué SSH usa el puerto 22? Las historias detrás de los puertos de internet"
author: Mehmet Akcin
language: es-CO
published: 2026-12-29
updated: 2026-12-29
canonical: https://mehmet.akcin.net/es/blog/por-que-ssh-usa-el-puerto-22/
---

# ¿Por qué SSH usa el puerto 22? Las historias detrás de los puertos de internet

SSH pidió el 22 por correo. La web empezó con el teléfono de unos papás. BGP nació en servilletas. Así recibieron su número los puertos más conocidos de internet.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-29

En julio de 1995, un programador finlandés llamado Tatu Ylonen necesitaba un número. Había escrito un programa para reemplazar a Telnet y FTP, y estaba a punto de publicarlo. Telnet usaba el puerto 23. FTP, el 21. Así que [le escribió a IANA](https://ssh.com/ssh/port) y pidió el 22.

Según la hora de los correos, le respondieron en menos de 14 horas. No hubo comité ni tarifa. Joyce Reynolds le contestó que el 22 era suyo.

La dirección IP lleva el paquete hasta la máquina correcta. El puerto le dice a esa máquina qué programa debe recibirlo. Escribimos estos números en los firewalls cada semana y casi nunca preguntamos quién los escogió. Volví a las listas viejas para averiguarlo. Algunos tienen una historia buenísima. De otros nadie dejó escrita la razón, y así lo voy a decir.

## Al principio hubo un zar

En mayo de 1972, Jon Postel, que trabajaba en UCLA, [propuso](https://www.rfc-editor.org/rfc/rfc349.txt) que alguien llevara una lista oficial de números de socket, los antepasados de los puertos de hoy. Al encargado lo llamó "zar" y se ofreció con dos palabras: "me ?", algo así como "¿yo?".

En diciembre, la lista ya lo presentaba como ["el zar de los números de socket"](https://datatracker.ietf.org/doc/rfc433/). Telnet tenía el 1, la transferencia de archivos el 3, el envío remoto de trabajos el 5, echo el 7 y discard el 9.

Fíjense en que todos son impares. En la primera ARPANET las conexiones iban en un solo sentido, y para conversar hacían falta [dos números vecinos](https://computer.rip/2020-05-20-file-transfer-pseudoprotocol.html). TCP funciona en ambos sentidos, así que el segundo número sobró. Los huecos se quedaron.

## 21: FTP

FTP empezó en el 3. Cuando rediseñaron el protocolo, las dos versiones tuvieron que convivir y la nueva recibió su propio número. En una [lista de 1977](https://www.rfc-editor.org/rfc/rfc739.txt) aparece la "vieja" transferencia de archivos en el 3 y la "nueva" en el 21. La vieja desapareció y nadie devolvió la nueva a su sitio.

## 23: Telnet

A Telnet le pasó lo mismo. El "viejo" tenía el 1, el primer número de la lista. El "nuevo" quedó en el 23. Si alguna vez se preguntaron por qué el protocolo de acceso remoto más antiguo de internet no tiene el número más bajo, la respuesta es que lo tuvo.

## 25: El correo

El correo tuvo antes otro puerto. En 1980, al Mail Transfer Protocol le [asignaron el 57](https://www.rfc-editor.org/rfc/rfc772.txt). Un año después, Postel publicó un reemplazo más sencillo, SMTP, [en el puerto 25](https://www.rfc-editor.org/rfc/rfc788.txt). Ese número también era de segunda mano. En 1977 pertenecía a algo llamado Distributed Programming System.

En 1983 el 57 ya figuraba para [acceso privado de terminales](https://www.rfc-editor.org/rfc/rfc870.txt), y el correo sigue en el 25 desde entonces.

## 53: DNS

Este es el puerto con el que más tiempo he pasado. La [lista de octubre de 1983](https://www.rfc-editor.org/rfc/rfc870.txt) ya muestra el 53 como Domain Name Server. La [especificación del DNS](https://www.rfc-editor.org/rfc/rfc883.txt) de Paul Mockapetris tiene fecha de noviembre de 1983. El puerto se publicó un mes antes que el protocolo.

En el 42 había un servicio de nombres más antiguo. No encontré ninguna nota que explique por qué a DNS le tocó el 53.

## 123: La hora

En 1983 todo del 109 al 123 estaba libre, y un servicio de hora más simple usaba el 37. Dos años después, David Mills publicó [NTP en el 123](https://www.rfc-editor.org/rfc/rfc958.txt).

En el Reino Unido se marca el 123 para oír la hora por teléfono. Me encantaría que esa fuera la razón, pero no encontré nada de Mills que lo diga.

## 110 y 143: Para leer el correo

POP2 tenía el 109. Cuando Marshall Rose escribió [POP3](https://www.rfc-editor.org/rfc/rfc1081.html) en 1988, se quedó con la puerta de al lado, el 110. IMAP ya estaba en el 143 en la [lista de 1990](https://www.rfc-editor.org/rfc/rfc1060.txt). Quien configuró un programa de correo en los noventa seguramente todavía se sabe los dos de memoria.

## 179: BGP

En 1989, Kirk Lougheed y Len Bosack, de Cisco, se sentaron con Yakov Rekhter, de IBM, en la cafetería de una reunión del IETF. En una tarde dibujaron un nuevo protocolo de enrutamiento [en servilletas](https://weare.cisco.com/c/r/weare/amazing-stories/amazing-things/two-napkin.html). Las servilletas terminaron en la basura, pero Cisco guardó fotocopias.

La [especificación salió ese junio](https://datatracker.ietf.org/doc/html/rfc1105/) con el puerto TCP 179. Sabemos qué usaron de papel, pero no por qué les tocó el 179. Las redes que forman internet todavía usan ese puerto para contarse a dónde pueden llegar.

## 80: La web

El primer puerto de la web fue el 2784. [Según Jeremy Keith](https://adactio.medium.com/2f2e2224eace), eran los últimos cuatro dígitos del teléfono de los papás de Tim Berners-Lee. El código antiguo del CERN todavía tenía una línea para probar el puerto viejo si nadie respondía en el 80.

¿Y por qué el 80? En la [lista de marzo de 1990](https://www.rfc-editor.org/rfc/rfc1060.txt), el 79 es de Finger, el 81 de un servidor de nombres y el 80 ni aparece. Estaba libre, y es más fácil de recordar que el teléfono de los papás de otra persona.

## 443: La web segura

HTTPS aparece en la [lista de octubre de 1994](https://www.rfc-editor.org/rfc/rfc1700.txt) junto al nombre de Kipp Hickman y una dirección de mcom.com. Era Mosaic Communications, la empresa que después conocimos como Netscape. Hickman trabajaba allí en SSL.

La explicación más repetida es que el 443 era simplemente el siguiente número libre. No pude confirmarla. Lo más probable es que su navegador haya usado ese puerto para cargar esta página.

## 22: SSH

Volvamos a Tatu. Ya usaba el 22 en su versión beta. Estaba libre, quedaba justo entre los dos protocolos que quería reemplazar, y pensó que un número así le daría algo de credibilidad al programa.

También confesó que le daba miedo escribirle a Postel, el hombre detrás de los RFC fundamentales de internet. Igual mandó el correo, y dos días después salió SSH 1.0.

## 465 y 587: El puerto que volvió

El 465 se registró en los noventa para el correo cifrado. Después revocaron el registro y el número pasó a un protocolo de Cisco que no tenía nada que ver. La idea era que todos enviaran correo por el 587 y activaran el cifrado después de conectarse.

Muchos programas de correo no hicieron caso y siguieron con el 465. En 2018 el IETF cedió. El [RFC 8314](https://www.rfc-editor.org/rfc/rfc8314.html) volvió a hacerlo oficial y llamó "verruga" a ese doble registro.

## 666: Doom

Busquen el 666 en el [registro oficial de IANA](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml?search=666) y van a encontrar "doom Id Software". Comparte el número con un servicio más antiguo llamado mdqs. El registro no explica la razón. No creo que haga falta.

## 8080: El de repuesto

En Unix, los puertos por debajo del 1024 eran del administrador. Para probar un servidor web sin ser root hacía falta un número más alto. El [manual del servidor del CERN](https://www.w3.org/Daemon/User/Installation/PrivilegedPorts) sugería varios, entre ellos el 8080 y el viejo 2784. El 8080 parece un 80 escrito dos veces, y fue el que se quedó.

## 5353: El DNS de la casa

Cuando el portátil encuentra la impresora sin que nadie configure nada, muchas veces usa multicast DNS en el 5353, que es 53 dos veces. Los autores, ambos de Apple, [explicaron por qué no usaron el 53](https://www.rfc-editor.org/rfc/rfc6762.txt). Algunas VPN mandan todo el tráfico de ese puerto a un servidor remoto, y la impresora no está allá.

## 6379: Redis

En el teclado de un teléfono, 6379 se lee MERZ, por Alessia Merz, una figura de la televisión italiana. Salvatore Sanfilippo, el creador de Redis, [contó](https://news.ycombinator.com/item?id=35893871) que muchos lo tomaron como una burla y que no lo era. A él y a un amigo les gustaba la ligereza con la que ella respondía en televisión. Les recordaba lo que sentían al programar por diversión.

## Búsquenlo ustedes

Años después trabajé en ICANN, que opera IANA, así que les tengo cariño a estas listas. Durante años esta estuvo a cargo de dos personas, Jon Postel y Joyce Reynolds, que contestaban sus correos.

Si usan Mac o Linux, abran una terminal y escriban `less /etc/services`. Ahí están casi todos estos números. Si saben por qué a BGP le tocó el 179 o a DNS el 53, y me pueden mostrar dónde quedó escrito, cuéntenme y lo agrego aquí.

## Fuentes

1. [RFC 349 · Proposed Standard Socket Numbers · 1972](https://www.rfc-editor.org/rfc/rfc349.txt)
2. [RFC 433 · Socket Number List · 1972](https://datatracker.ietf.org/doc/rfc433/)
3. [RFC 739 · Assigned Numbers · 1977](https://www.rfc-editor.org/rfc/rfc739.txt)
4. [J. B. Crawford · NCP, FTP](https://computer.rip/2020-05-20-file-transfer-pseudoprotocol.html)
5. [RFC 772 · Mail Transfer Protocol · 1980](https://www.rfc-editor.org/rfc/rfc772.txt)
6. [RFC 788 · SMTP · 1981](https://www.rfc-editor.org/rfc/rfc788.txt)
7. [RFC 870 · Assigned Numbers · 1983](https://www.rfc-editor.org/rfc/rfc870.txt)
8. [RFC 883 · Domain Names · 1983](https://www.rfc-editor.org/rfc/rfc883.txt)
9. [RFC 958 · NTP · 1985](https://www.rfc-editor.org/rfc/rfc958.txt)
10. [RFC 1081 · POP3 · 1988](https://www.rfc-editor.org/rfc/rfc1081.html)
11. [RFC 1060 · Assigned Numbers · 1990](https://www.rfc-editor.org/rfc/rfc1060.txt)
12. [Cisco · The Two-Napkin Protocol](https://weare.cisco.com/c/r/weare/amazing-stories/amazing-things/two-napkin.html)
13. [RFC 1105 · BGP · 1989](https://datatracker.ietf.org/doc/html/rfc1105/)
14. [Jeremy Keith · 2784](https://adactio.medium.com/2f2e2224eace)
15. [RFC 1700 · Assigned Numbers · 1994](https://www.rfc-editor.org/rfc/rfc1700.txt)
16. [Tatu Ylonen · SSH Port](https://ssh.com/ssh/port)
17. [RFC 8314 · 465, 587 · 2018](https://www.rfc-editor.org/rfc/rfc8314.html)
18. [IANA · 666](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml?search=666)
19. [W3C · CERN httpd · Privileged Ports](https://www.w3.org/Daemon/User/Installation/PrivilegedPorts)
20. [RFC 6762 · Multicast DNS · 2013](https://www.rfc-editor.org/rfc/rfc6762.txt)
21. [Salvatore Sanfilippo (antirez) · Hacker News · MERZ](https://news.ycombinator.com/item?id=35893871)
