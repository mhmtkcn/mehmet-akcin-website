---
title: "Kalkan y la caja de herramientas que he guardado por años"
author: Mehmet Akcin
language: es-CO
published: 2026-12-12
updated: 2026-12-12
canonical: https://mehmet.akcin.net/es/blog/kalkan-endurecimiento-de-servidores/
---

# Kalkan y la caja de herramientas que he guardado por años

Estoy publicando los scripts y las herramientas pequeñas que he usado por años en mis propios servidores. La más nueva es Kalkan, una herramienta cuidadosa que revisa el SSH y el firewall, arma un plan y no cambia nada hasta que lo apruebes desde la consola.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-12

## En resumen

- **Por qué existen estas herramientas.** Hace años guardo una carpeta de scripts y programas pequeños que corro en mis propios servidores. Los estoy organizando y publicando, gratis y de código abierto, para que nadie más tenga que escribirlos desde cero.

- **La más nueva es Kalkan,** una herramienta cuidadosa para endurecer servidores Linux y BSD. Revisa tu configuración de SSH y de firewall, arma un plan y no cambia nada hasta que lo apruebes desde la consola.

- **Ya son ocho,** cada una hace un solo trabajo y cada una lleva un nombre de la historia otomana. En mi [página principal](https://mehmet.akcin.net/es/) puedes ver dónde va cada una en el camino de una solicitud.

- **Kalkan está empezando.** La versión 0.1 es experimental. Pruébala en una máquina de pruebas antes de usarla en algo importante.

Todo el que ha administrado servidores por un tiempo tiene esa carpeta: los scripts que copias en cada máquina nueva antes de confiar en ella. La mía ha crecido durante muchos años de operar redes y servidores. Algo es ingenioso, casi todo es aburrido, y cada pieza existe porque algo se dañó alguna vez.

Una carpeta de scripts solo le sirve a quien la escribió. Últimamente he estado convirtiendo los míos en herramientas de verdad: un programa cada una, documentada, probada y con licencia, para que cualquiera la pueda usar. Ferman y Peyk se encargan del DNS, Zamantp lleva la hora, Sancak anuncia las rutas, Menzil dibuja el camino, PQ Ready revisa el candado, Hekim mantiene los servidores al día y Bekchi vigila la red de la casa. Kalkan es la más nueva.

## Por qué el nombre

*Kalkan* significa escudo en turco. Un escudo no gana nada por sí solo. Recibe el primer golpe para que la persona que está detrás pueda seguir trabajando. Ese es el trabajo: cerrar las puertas fáciles de un servidor antes de que alguien intente abrirlas.

## Qué hace

- **Mira.** `kalkan audit` lee la configuración que tu servidor SSH está usando de verdad, revisa si hay un firewall activo y te dice qué necesita atención. Solo lee y no cambia nada.

- **Planea.** Eliges un perfil: balanceado, estricto o tu propia configuración en un archivo JSON pequeño. Kalkan escribe exactamente qué cambiaría. Si le das las redes desde las que administras tus servidores, el plan incluye una regla de firewall para que solo esas redes lleguen al SSH.

- **Solo cambia cosas cuando estás en la consola.** Para aplicar necesita root, una aprobación explícita y tu confirmación de que tienes una consola que no depende de SSH. Kalkan hace copia de la configuración de SSH, revisa la nueva con `sshd` antes de escribirla y nunca reinicia SSH por ti. Revertir es un solo comando.

## Por qué es tan cuidadosa

La forma más rápida de perder un servidor es endurecer el SSH desde una sesión de SSH. Es un error clásico, y una herramienta de endurecimiento que lo facilite es peor que no tener ninguna. Por eso Kalkan está pensada para no dejarte por fuera. No toca el inicio de sesión keyboard-interactive, porque muchas veces así funciona la autenticación multifactor. Guarda su configuración en un solo bloque bien marcado al inicio del archivo, para que puedas verla y quitarla. Y te dice claramente qué no revisa, en vez de darte un puntaje que parece más seguro de lo que es.

La regla de firewall funciona igual. Va en su propia tabla, no toca tus reglas actuales, dura hasta el próximo reinicio y solo el propio recibo de Kalkan permite quitar esa tabla.

## ¿Está lista para los computadores cuánticos?

Kalkan no hace criptografía ni abre conexiones de red, así que no tiene nada que un computador cuántico pueda romper. Lo que todavía no hace es revisar si tu servidor SSH ofrece intercambio de claves post-cuántico, como `mlkem768x25519-sha256` en las versiones recientes de OpenSSH. Ese es el próximo chequeo que voy a agregar.

## Pruébala

```
git clone https://github.com/mhmtkcn/kalkan
cd kalkan && go build -trimpath -o kalkan ./cmd/kalkan
sudo ./kalkan audit
```

La última línea solo lee. Kalkan está pensada para Ubuntu, Debian, RHEL, Rocky Linux, AlmaLinux, FreeBSD y OpenBSD, y tiene licencia Apache-2.0 en [github.com/mhmtkcn/kalkan](https://github.com/mhmtkcn/kalkan). La versión 0.1 es experimental y todavía no ha pasado una prueba completa en todos esos sistemas, así que córrela primero en una copia de un servidor.

Esa es la idea de publicar todo esto. Si alguna te ahorra un fin de semana, valió la pena. Si algo se daña, o tienes un script propio que merece ser una herramienta, abre un issue o búscame en [X](https://x.com/mhmdatx) o en [LinkedIn](https://www.linkedin.com/in/mehmet).

## Fuentes

1. [Kalkan on GitHub](https://github.com/mhmtkcn/kalkan)
2. [OpenBSD manual: sshd_config, including Match blocks and authentication options](https://man.openbsd.org/sshd_config)
3. [nftables, the Linux packet filtering framework](https://netfilter.org/projects/nftables/)
4. [OpenBSD manual: pf.conf](https://man.openbsd.org/pf.conf)
5. [CIS Benchmarks, OS-specific hardening guidance](https://www.cisecurity.org/cis-benchmarks)
6. [PQ Ready, a post-quantum readiness checker](https://pq.akcin.net)
