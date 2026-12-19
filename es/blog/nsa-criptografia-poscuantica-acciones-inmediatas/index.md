---
title: "La NSA dice que hay que migrar ya a la criptografía poscuántica. Esto es lo que yo haría primero."
author: Mehmet Akcin
language: es-CO
published: 2026-12-03
updated: 2026-12-12
canonical: https://mehmet.akcin.net/es/blog/nsa-criptografia-poscuantica-acciones-inmediatas/
---

# La NSA dice que hay que migrar ya a la criptografía poscuántica. Esto es lo que yo haría primero.

Las seis acciones inmediatas en lenguaje sencillo, qué cambió realmente esta semana y un plan de 30 días para equipos de redes, nube y seguridad.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-03

## Resumen ejecutivo

- **Qué pasó.** El 2 de diciembre la NSA pidió a los responsables de sistemas de seguridad nacional acelerar la migración a la criptografía poscuántica, y ocho de las mayores empresas tecnológicas dijeron que todos los demás también deberían hacerlo.

- **Qué significa.** No hay evidencia pública de una ruptura práctica. El riesgo son los datos grabados hoy y descifrados después, y el hardware comprado ahora que no se pueda actualizar.

- **Mi recomendación.** No espere más detalles. Empiece este mes: nombre un responsable, haga el inventario de lo que está expuesto a internet, active TLS 1.3 con intercambio de claves híbrido donde su software ya lo soporte y exija requisitos poscuánticos en cada nueva orden de compra.

- **Lo que voy a hacer en EdgeUno.** Esta semana nombro a un responsable de la migración, con presupuesto y mi respaldo. En 30 días ese equipo me trae un plan con fechas hecho por ellos. Desde enero no compramos equipos de red ni de seguridad sin una hoja de ruta poscuántica por escrito del proveedor. Y compartiremos nuestro plan con los clientes que lo pidan.

Cuando la NSA publicó *Immediate Actions to Push Toward Post-Quantum*, mi línea de tiempo en X se dividió en dos. La mitad decía que el cifrado está roto. La otra mitad decía que no hay nada nuevo. Ninguna de las dos tiene toda la razón, y el trabajo de verdad está en medio.

## Por qué le presto atención

Trabajé en ICANN de 2006 a 2013. Formé parte del equipo que operaba L-root, uno de los 13 servidores raíz de internet, y en enero de 2010 fue el primer servidor raíz en servir datos DNSSEC. También estuve en el equipo de diseño original que firmó la zona raíz del DNS, con ICANN como titular de la clave de firma de claves de la raíz (KSK). También fui el Administrador de Ceremonias de ICANN para las operaciones de la KSK. Es la persona que dirige la ceremonia de claves: cada paso con la clave raíz se hace bajo la dirección del Administrador de Ceremonias, frente a los Oficiales Criptográficos de la comunidad y los auditores. ICANN describió la firma de la raíz como la mayor mejora estructural del DNS en veinte años. Ese proyecto me dejó una lección que no olvido. Cambiar la criptografía de internet casi nunca es un problema de matemáticas. Las matemáticas estaban listas mucho antes que nosotros. Lo que toma años es encontrar cada lugar donde vive la criptografía vieja, lograr que los fabricantes entreguen, y resolver qué hacer con los equipos que nadie puede actualizar. El cambio de la clave raíz lo volvió a demostrar: se planeó para octubre de 2017, se aplazó y se completó en octubre de 2018.

De eso trata este aviso. Es un documento corto, y la mayor parte habla de inventario, proveedores y sistemas atascados.

## Qué pasó realmente, sin drama

- **22 de junio.** La Orden Ejecutiva 14412 fijó fechas para los sistemas federales de Estados Unidos: establecimiento de claves poscuántico en los sistemas más sensibles para finales de 2030 y firmas digitales poscuánticas para finales de 2031.

- **Agosto.** El IETF publicó el RFC 10024, el estándar para el acuerdo de claves híbrido poscuántico en TLS 1.3.

- **30 de noviembre.** Un equipo de investigación en IA publicó cuatro artículos de investigación sobre criptografía de retículos, la matemática detrás de ML-KEM y ML-DSA. El resultado principal es un nuevo algoritmo cuántico para ciertos problemas de retículos. La empresa y criptógrafos externos dijeron que no tiene efecto práctico en los sistemas de hoy. Un experto calculó que el ataque necesitaría un computador del tamaño de una galaxia. Ambos algoritmos siguen siendo la recomendación.

- **2 de diciembre.** La NSA pidió a los responsables de sistemas de seguridad nacional que aceleren, y citó descubrimientos recientes de empresas de IA de frontera que afectan a algunos sistemas criptográficos en uso. No publicó los detalles. La declaración conjunta del gobierno dijo que los avances recientes no representan una amenaza inmediata y generalizada, y advirtió que esto podría cambiar a medida que avance la IA.

- **También el 2 de diciembre.** Amazon, Apple, Google, Microsoft y Oracle respaldaron públicamente la orientación.

Entonces: no hay algoritmo nuevo, no hay fecha nueva y no hay evidencia pública de una ruptura práctica. Lo que cambió es el tono. El mensaje pasó de "planeen" a "háganlo". Nadie fuera de esas reuniones sabe exactamente qué se informó. El ingeniero de criptografía Filippo Valsorda lee el aviso como una señal de que las curvas elípticas comunes de 256 bits (P-256, X25519, Ed25519) podrían ser mucho más débiles de lo que se creía, posiblemente incluso sin un computador cuántico. La NSA no lo ha confirmado, y otros criptógrafos no están de acuerdo: la NSA exige P-384 en sus propios sistemas desde hace cerca de una década, así que dejar por fuera las curvas de 256 bits no es nuevo. No voy a adivinar. No hace falta saberlo para actuar.

## Por qué moverse ahora

- **Cosechar ahora, descifrar después.** Cualquiera puede grabar hoy su tráfico cifrado y esperar. Si sus datos deben seguir siendo privados dentro de diez años, el reloj ya empezó a correr.

- **El hardware dura mucho tiempo.** Un router, firewall o HSM que compre en 2027 seguirá en el rack en 2034. Si no soporta criptografía poscuántica, compró un problema.

- **La IA está acelerando la investigación en criptoanálisis.** Los artículos sobre retículos de esta semana se hicieron con ayuda de IA. Los nuevos ataques pueden aparecer más rápido de lo que nadie había previsto.

## Las seis acciones, en lenguaje sencillo

- **Hacer el inventario de dónde se usa criptografía.** TLS, IPsec, SSH, certificados, firma de código, Wi-Fi, identidad. Para cada sistema anote producto, nivel de parche, responsable y algoritmo. No se puede arreglar lo que no se puede listar.

- **Llevar TLS a la versión 1.3.** Active las opciones poscuánticas donde el producto las tenga. Si necesita híbrido, siga el RFC 10024. Elimine curvas débiles y grupos Diffie-Hellman antiguos. Si un servidor no soporta 1.3, refuerce TLS 1.2 y déjelo registrado.

- **Contar con autoridades de certificación y raíces de confianza poscuánticas.** Si un tercero opera su PKI, pídale su fecha.

- **Reemplazar certificados y volver a firmar software.** Reemita lo que dependa de algoritmos obsoletos, vuelva a firmar firmware y paquetes de actualización, y anote qué equipo es dueño de cada certificado.

- **Actualizar software y firmware.** Mucho soporte poscuántico ya viene en las versiones de los fabricantes, apagado. Pruebe, actualice y luego quite los valores antiguos por defecto. Si no hay actualización, pregúntele al proveedor por escrito.

- **Clasificar lo que no se puede actualizar.** Aíslelo, segméntelo, vigile el tráfico en vivo para detectar criptografía débil y póngale fecha de reemplazo.

## Lo que yo haría primero

**Intercambio de claves antes que firmas.** El tráfico grabado se puede descifrar más adelante. Una firma no se puede falsificar en el pasado. Por eso, arregle primero el intercambio de claves en todo lo que esté expuesto a internet y deje firmas y certificados para la segunda fase. Las fechas federales siguen ese mismo orden. Una excepción: en el hardware que compre ahora, revise primero las firmas y las raíces de confianza, porque eso no se puede corregir después de la entrega.

**Use híbrido donde pueda.** El modo híbrido combina un intercambio clásico de curva elíptica con ML-KEM y sigue siendo seguro mientras uno de los dos resista. Después de la investigación sobre retículos de esta semana, esa cobertura me parece sensata. Importa todavía más si las curvas de 256 bits resultan débiles: ML-KEM sigue protegiendo la conexión. Evite intercambios de claves que dependan solo de una curva de 256 bits. El RFC 10024 define tres opciones, y X25519MLKEM768 es la más desplegada. Una advertencia: los sistemas de seguridad nacional de Estados Unidos siguen CNSA 2.0, que tiene reglas propias y más estrictas. Si le vende a ese mercado, lea las preguntas frecuentes de la NSA antes de elegir.

**Arregle la orden de compra.** Pídale a cada proveedor una hoja de ruta poscuántica por escrito antes de firmar. El ACSC de Australia, CISA y la NSA publicaron una lista de preguntas para proveedores. Úsela.

**Seamos honestos con la infraestructura de internet.** RPKI todavía depende de firmas RSA, y DNSSEC de firmas RSA y de curva elíptica. Las firmas poscuánticas son mucho más grandes, lo cual es un problema real para el DNS, y los estándares siguen en desarrollo. Hoy nadie debería venderle "enrutamiento seguro contra lo cuántico". Hágale seguimiento. No finja que ya está resuelto.

**Diseñe para la agilidad.** Esta semana demostró que los algoritmos recomendados pueden volver a cambiar. El diseño ganador es aquel donde cambiar un algoritmo es un cambio de configuración y no un reemplazo completo de equipos.

## Qué significa esto para Latinoamérica

El aviso está escrito para los sistemas de seguridad nacional de Estados Unidos. Si usted opera un banco en São Paulo, un ISP en Bogotá o una nube en Ciudad de México, no lo obliga. Úselo de todas formas. Es la mejor lista de verificación gratuita que existe, y los clientes que le venden a Estados Unidos van a empezar a enviarle cuestionarios.

Las grandes nubes y CDN van adelante. La brecha en nuestra región está en el medio: VPN de sitio a sitio, firewalls antiguos, balanceadores de carga e interfaces de gestión que nadie ha tocado en años. Ahí miraría primero.

## Un plan de 30 días

- **Semana 1.** Nombre un responsable de la migración. Una persona, no un comité.

- **Semanas 1 y 2.** Haga el inventario de todo lo que esté expuesto a internet. Los sistemas internos vienen después.

- **Semanas 2 y 3.** Active TLS 1.3 e intercambio de claves híbrido donde su software actual ya lo soporte.

- **Semana 3.** Envíe las preguntas a sus diez proveedores principales y agregue requisitos poscuánticos a las nuevas órdenes de compra.

- **Semana 4.** Publique la lista de sistemas que no se pueden actualizar, con medidas de aislamiento y fechas de reemplazo. Revísela cada mes con la dirección.

## Preguntas frecuentes

**¿Qué es la criptografía poscuántica?** Algoritmos de cifrado y firma diseñados para resistir ataques de computadores cuánticos. Los principales estándares del NIST son ML-KEM para intercambio de claves y ML-DSA para firmas.

**¿Qué es CNSA 2.0?** La lista de algoritmos aprobados por la NSA para los sistemas de seguridad nacional de Estados Unidos. Las nuevas compras para esos sistemas deben soportarla desde 2027.

**¿Esto aplica fuera de Estados Unidos?** Legalmente no. En la práctica, los mismos pasos protegen a cualquier organización, y el NCSC del Reino Unido dijo que la advertencia refuerza la necesidad de acelerar la migración, a un ritmo medido.

*Si usted también está en esta migración, cuénteme qué lo está frenando. Leo las respuestas.*

## Fuentes

1. [NSA, Immediate Actions to Push Toward Post-Quantum (PP-26-4956)](https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF)
2. [ONCD, NSA, CISA joint statement, December 2, 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/)
3. [NSA press release, December 2, 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)
4. [ICANN, DNSSEC deployment in the root zone begins, January 27, 2010](https://www.icann.org/en/announcements/details/dnssec-deployment-in-root-zone-of-dns-begins-at-icann-27-1-2010-en)
5. [VentureBeat, December 3, 2026 (Valsorda reading of the advisory)](https://venturebeat.com/security/nsa-cites-ai-discoveries-in-encryption-warning-as-a-cryptographer-says-the-threat-may-not-require-quantum-computers)
6. [CSO Online, December 3, 2026 (Valsorda on P-256, X25519, Ed25519)](https://www.csoonline.com/article/4256210/nsa-urges-immediate-post-quantum-shift-after-ai-labs-report-cryptography-breakthroughs.html)
7. [IETF RFC 10024, hybrid key agreement for TLS 1.3](https://www.rfc-editor.org/rfc/rfc10024)
8. [Executive Order 14412](https://www.presidency.ucsb.edu/documents/executive-order-14412-securing-the-nation-against-advanced-cryptographic-attacks)
9. [ASD ACSC, CISA, NSA: Post-quantum questions to ask your vendors](https://www.cyber.gov.au/publication/post-quantum-questions-to-ask-your-vendors)
