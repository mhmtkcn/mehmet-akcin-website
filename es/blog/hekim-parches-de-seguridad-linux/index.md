---
title: "Hekim: una visita médica diaria para cada servidor Linux"
author: Mehmet Akcin
language: es-CO
published: 2026-12-10
updated: 2026-12-12
canonical: https://mehmet.akcin.net/es/blog/hekim-parches-de-seguridad-linux/
---

# Hekim: una visita médica diaria para cada servidor Linux

Una herramienta pequeña y de código abierto que revisa las fuentes de CVE críticas dos veces al día, parcha tus servidores o solo te dice qué está pendiente, y avisa cuando necesita a una persona. Post-cuántica por defecto.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-10

## En pocas palabras

- **Qué es.** Hekim es un programa pequeño y de código abierto que mantiene los servidores Linux al día frente a vulnerabilidades críticas. Un solo binario, sin dependencias y gratis.

- **Qué hace.** Dos veces al día revisa las fuentes de CVE críticas, instala las actualizaciones de seguridad de tu distribución y luego verifica su propio trabajo.

- **Tú decides en cada servidor.** Puede parchar solo, o puede limitarse a decirte qué está pendiente para que lo instales con un solo comando. Recién instalado, solo te avisa.

- **Cuando necesita a una persona,** te enteras por tres vías: un aviso al iniciar sesión, un correo y un trap SNMP a tu sistema de monitoreo.

- **Post-cuántica por defecto.** Cada conexión que abre usa ML-KEM o cifrado simétrico fuerte, y rechaza cualquier cosa más débil.

La mayoría de los ataques no necesita una técnica nueva e ingeniosa. Aprovechan un error que se corrigió hace semanas en un servidor que nadie alcanzó a actualizar. Parchar es la tarea menos emocionante de la operación, y es la que en silencio decide qué tan malo va a ser tu año.

Quería algo que hiciera esa parte aburrida todos los días sin que nadie se lo pidiera, y que avisara con claridad cuando no pudiera. Primero busqué, porque prefiero usar una buena herramienta que escribir una nueva. Las piezas existen: unattended-upgrades y dnf-automatic instalan actualizaciones, cada uno en una sola familia de distribuciones; Vuls encuentra vulnerabilidades pero no las corrige; y Foreman o Uyuni parchan flotas completas si estás dispuesto a operar otro servidor y otra base de datos. No encontré un programa pequeño que hiciera todo el ciclo en cada máquina. Así que escribí Hekim.

## Por qué el nombre

*Hekim* significa médico en turco. El palacio otomano tenía un *hekimbaşı*, un médico jefe cuyo trabajo era revisar la salud de la casa todos los días, no esperar a que alguien se enfermara. Ese es el trabajo aquí. Hekim acompaña a mis otras herramientas pequeñas, que llevan nombres con la misma lógica: Ferman, Peyk, Zamantp y Sancak.

## Qué pasa en cada visita

- **Se pone al día.** Hekim toma las entradas críticas de [cve.now](https://cve.now), que reúne la lista CVE, NVD, GitHub, OSV, el catálogo de vulnerabilidades explotadas de CISA y EPSS. También lee directamente el catálogo de CISA como segunda fuente. Luego revisa cuáles de esas entradas afectan el software instalado en ese servidor.

- **Trata o informa.** En un servidor configurado para parchar, instala las actualizaciones de seguridad que tu distribución ya publicó, con lo que ese servidor ya tenga: apt, dnf, yum, zypper, apk o pacman. Las correcciones solo vienen de tus propios repositorios. En un servidor configurado para notificar, no instala nada.

- **Revisa su trabajo.** Todo lo que siga pendiente, cada paquete que le pediste no tocar, cada falla crítica que tu distribución todavía no corrige y cada reinicio necesario se convierte en un pendiente abierto.

- **Te avisa.** Los pendientes aparecen en el aviso de inicio de sesión, en un correo (solo cuando la lista cambia, para que dos revisiones al día no se vuelvan spam) y en un trap que tu herramienta de monitoreo puede convertir en alerta. Cuando todo queda resuelto, el aviso desaparece y te llega un solo correo de “todo en orden”.

## Parcha, o solo avísame

Parchar automáticamente tiene sus riesgos. Una actualización puede reiniciar una base de datos en el peor momento. Por eso la decisión es una sola línea por servidor: `action = patch` o `action = notify`. El instalador te lo pregunta cuando lo configuras. En un servidor que solo notifica, quien lea el aviso ejecuta `sudo hekim apply` y listo.

Mi regla: deja que parche solo las máquinas que puedes reconstruir en minutos, y deja a una persona pendiente de todo lo que guarda datos o mueve tráfico. Los valores por defecto también son prudentes: instala solo actualizaciones de seguridad, nunca reinicia a menos que lo permitas dentro de una ventana que tú eliges, y respeta tus archivos de configuración.

## Actualización: seguro por defecto (versión 1.3)

Unas horas después de publicar esto cambié los valores por defecto. **Recién instalado, Hekim ya no cambia nada.** Revisa las fuentes y te cuenta lo que encuentra. El parcheo automático, los reinicios automáticos y las nuevas mitigaciones quedan apagados hasta que tú los enciendas, y el instalador te pide escribir “yes” antes de parchar por su cuenta.

**Mitigaciones, para el tiempo en que todavía no hay corrección.** Si una falla se está explotando y tu distribución aún no tiene la corrección, Hekim puede cambiar un ajuste, cerrar un puerto a todos menos a tus propias redes, detener un servicio o ejecutar un comando que tú escribiste. Solo usa reglas que un usuario root escribió en ese servidor, nunca lo que diga una fuente. Nunca detiene SSH, bases de datos, DNS, enrutamiento ni servidores web, nunca bloquea el puerto 22 y nunca sobrescribe un archivo que no haya creado. Cada cambio se deshace solo cuando la distribución publica la corrección. Hay [reglas de ejemplo](https://github.com/mhmtkcn/hekim/tree/main/packaging/mitigations.d.example) para empezar.

**Correcciones que ya existen en el proyecto original pero no en tu distribución.** Hekim muestra el aviso o el parche del fabricante y la acción que recomienda CISA, pero sigue sin descargar código de fuera de tu gestor de paquetes. Si agregas el repositorio propio del fabricante, Hekim lo usa como cualquier otro.

Hekim es software gratuito, entregado tal cual, sin ninguna garantía. Si activas algo automático, lo haces bajo tu propio riesgo. Lee primero el [descargo de responsabilidad](https://github.com/mhmtkcn/hekim/blob/main/DISCLAIMER.md).

## ¿Está listo para las computadoras cuánticas?

Sí, en todo lo que depende de Hekim, y viene activado por defecto. Solo se comunica con las fuentes de CVE y con tu servidor de correo por TLS 1.3 con el intercambio de claves híbrido X25519 + ML-KEM-768, así que el tráfico que alguien grabe hoy no se podrá descifrar mañana. Si un servidor no lo soporta, Hekim rechaza la conexión y te avisa, en vez de volver en silencio a lo clásico. Antes revisé las dos fuentes con [PQ Ready](https://pq.akcin.net) y ambas lo soportan. Los traps SNMP salen por SNMPv3, firmados con SHA-512 y cifrados con AES-256. Son algoritmos simétricos, que las computadoras cuánticas no rompen.

Hay dos cosas que todavía faltan y ninguna está en manos de Hekim. Los servidores siguen demostrando quiénes son con certificados clásicos hasta que las autoridades de certificación emitan certificados post-cuánticos. Y tu distribución todavía firma sus paquetes con claves clásicas.

## Pruébalo

```
git clone https://github.com/mhmtkcn/hekim
cd hekim && make && sudo make install
sudo hekim -dry-run run
```

La última línea muestra todo lo que haría sin cambiar nada. Tiene licencia BSD y está en [github.com/mhmtkcn/hekim](https://github.com/mhmtkcn/hekim). Lo probé de punta a punta en Ubuntu. Si lo corres en RHEL, SUSE, Alpine o Arch, me encantaría saber cómo te fue. Abre un issue o escríbeme por [X](https://x.com/mhmdatx) o [LinkedIn](https://www.linkedin.com/in/mehmet).

## Fuentes

1. [Hekim on GitHub](https://github.com/mhmtkcn/hekim)
2. [cve.now, a merged feed of CVE, NVD, GitHub, OSV, CISA KEV and EPSS data](https://cve.now)
3. [PQ Ready, a post-quantum readiness checker](https://pq.akcin.net)
4. [CISA, Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
5. [Vuls, an agentless vulnerability scanner](https://github.com/future-architect/vuls)
