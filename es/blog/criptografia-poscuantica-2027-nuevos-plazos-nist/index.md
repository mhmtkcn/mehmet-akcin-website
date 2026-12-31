---
title: "La fecha límite poscuántica se adelantó. Esto es lo que internet debe hacer en 2027."
author: Mehmet Akcin
language: es-CO
published: 2026-12-31
updated: 2026-12-31
canonical: https://mehmet.akcin.net/es/blog/criptografia-poscuantica-2027-nuevos-plazos-nist/
---

# La fecha límite poscuántica se adelantó. Esto es lo que internet debe hacer en 2027.

Los nuevos plazos del NIST, su impacto en redes y un plan práctico de 30 días.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-31

Ayer, cinco organismos del Gobierno de Estados Unidos cambiaron la conversación sobre la seguridad de internet. El calendario que conocíamos se adelantó. Pero lo más importante es que la advertencia no se limita a la llegada de una computadora cuántica.

El 30 de diciembre de 2026, ODNI, ONCD, NSA, CISA y NIST emitieron una [declaración conjunta](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/) que identifica algoritmos tradicionales de clave pública que requieren una migración más rápida. Ese mismo día, NIST publicó un [calendario actualizado](https://csrc.nist.gov/projects/crypto-transitions/timelines). Quienes operamos redes, servicios de nube o infraestructura crítica deberíamos prestarle atención.

## ¿Qué cambió exactamente?

El Gobierno afirma que nuevos resultados matemáticos de laboratorios avanzados de inteligencia artificial estadounidenses revelaron riesgos para algunos algoritmos clásicos. No publica los resultados criptoanalíticos subyacentes ni demuestra que hoy se pueda descifrar cualquier conexión HTTPS. Hay que separar los hechos de las especulaciones.

- **Ahora:** mitigar DSA, grupos obsoletos de Diffie–Hellman (incluidos IKE 22, 23 y 24) y la criptografía basada en emparejamientos. NIST ya desaconseja las curvas pequeñas, como P-256 y Ed25519.
- **1 de enero de 2028:** su nuevo uso independiente para proteger información queda desautorizado bajo el calendario del NIST; persisten excepciones limitadas para verificar firmas antiguas y recalcular claves previas.
- **1 de enero de 2029:** otros algoritmos clásicos contemplados, como RSA y P-384/P-521, pasan a estar desaconsejados.
- **1 de enero de 2033:** se prevé la prohibición general de algoritmos de clave pública vulnerables a ataques cuánticos contemplados en el calendario.

Estas fechas sustituyen a las anteriores de NIST IR 8547. No son plazos legales universales ni predicciones sobre cuándo se romperá el cifrado. Una combinación aprobada con ML-KEM puede incorporar un componente clásico según las condiciones de NIST; no debe confundirse con el intercambio clásico independiente.

## ¿Qué pasa con mi navegador, mi correo y mis datos?

Imaginemos dos personas que quieren conversar en privado. Primero necesitan acordar un secreto para cifrar sus mensajes. Después necesitan comprobar con quién hablan. Son dos tareas distintas: establecimiento de claves y autenticación. Una conexión HTTPS puede utilizar una clave poscuántica mientras el certificado que autentica el sitio sigue usando firmas RSA o de curvas elípticas.

Los algoritmos clásicos de clave pública son vulnerables frente a una computadora cuántica suficientemente potente. Además, un adversario podría guardar tráfico cifrado hoy y descifrarlo años más tarde. Esto importa para historiales médicos, información financiera, documentos gubernamentales y propiedad intelectual. No significa que el comunicado demuestre que esos ataques ya ocurren. Tampoco significa que AES haya quedado obsoleto: NIST sigue considerándolo aceptable.

## ¿Cuáles son las alternativas?

NIST estandarizó ML-KEM (FIPS 203) para establecer claves, y ML-DSA (FIPS 204) y SLH-DSA (FIPS 205) para firmas digitales. Para muchos servicios HTTPS, un primer paso práctico es TLS 1.3 con un intercambio híbrido compatible, como X25519MLKEM768. Debemos utilizar implementaciones estandarizadas y mantenidas, no inventar criptografía propia. Migrar temporalmente a un algoritmo clásico aún aprobado puede reducir riesgos inmediatos, pero no es una solución poscuántica definitiva.

## Por qué importa a los operadores de redes

Se trata de migrar la infraestructura de confianza, no de sustituir internet por completo. Revisemos SSH de gestión, VPN, APIs HTTPS, PKI interna, correo, DNSSEC, firmas para seguridad del enrutamiento y actualizaciones de software y firmware. Diferenciemos las comunicaciones cifradas por el cliente de aquellas que el operador termina o autentica.

Algunos sistemas dependen de proveedores, autoridades certificadoras, equipos o estándares todavía en evolución. Una migración indiscriminada puede interrumpir servicios. Probemos clientes reales, midamos latencia, consumo de CPU y fallos de negociación, y preparemos una reversión. Antes de invertir en hardware con una etiqueta cuántica, evaluemos qué permite el software actual.

## Un plan de 30 días, sin laboratorio cuántico

- **Inventario:** servicios, bibliotecas, certificados, claves, algoritmos, propietarios y dependencias, incluidos activos internos. Identificar cuánto tiempo necesitan confidencialidad los datos.
- **Prioridades:** mitigar primero los algoritmos de mayor urgencia y luego las curvas pequeñas desaconsejadas, anclas de confianza y servicios expuestos. Confirmar los hallazgos con la configuración real.
- **Proveedores:** exigir versiones concretas, planes de soporte PQC, compatibilidad de certificados, costes de actualización y fechas.
- **Piloto:** ensayar intercambio híbrido interoperable y evaluar las firmas y certificados por separado; incluir clientes antiguos, móviles, entrega de correo y reversión.
- **Medición:** asignar responsables, fechas y evidencias; repetir comprobaciones y registrar lo que no se pudo verificar.

## Una herramienta gratuita para empezar: PQ Ready

Creé [PQ Ready](https://pq.akcin.net/?lang=es), un proyecto de código abierto, para convertir esta conversación en algo medible. Introduce un dominio y comprueba el comportamiento observable de web, correo y DNS, con pruebas opcionales de otros servicios. Muestra intercambios de claves, certificados, acciones sugeridas y un inventario criptográfico. Puedes consultar el [código fuente](https://github.com/mhmtkcn/pq).

El calendario actualizado es la base de la próxima actualización de sus plazos y alertas. Una buena puntuación no equivale a una certificación: no permite ver configuraciones internas de VPN, todos los servidores detrás de un balanceador, todas las negociaciones ni toda la infraestructura de confianza. Una prueba fallida puede indicar falta de evidencia.

## Mi mensaje para 2027

La agilidad criptográfica debe ser un requisito de producto y de compras. ¿Podemos cambiar algoritmos sin reemplazar hardware, romper aplicaciones o pasar años en un rediseño? A quienes dirigen empresas les recomiendo exigir responsables y evidencia, no solo presentaciones sobre computación cuántica.

Inventariemos, mitiguemos lo urgente, probemos estándares interoperables y ampliemos por etapas. Internet ya ha cambiado sus fundamentos antes. La mejor respuesta no es el pánico, sino una ingeniería disciplinada.

**Empieza por tu dominio:** [pq.akcin.net](https://pq.akcin.net/?lang=es).

## Fuentes

1. [NSA · USG follow-up joint statement · 30 December 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/)
2. [NIST · Accelerating cryptographic algorithm transition timelines](https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition)
3. [NIST · Cryptographic algorithm transition schedule](https://csrc.nist.gov/projects/crypto-transitions/timelines)
4. [NIST · PQC standards](https://csrc.nist.gov/News/2024/postquantum-cryptography-fips-approved)
5. [PQ Ready · Open source](https://github.com/mhmtkcn/pq)
