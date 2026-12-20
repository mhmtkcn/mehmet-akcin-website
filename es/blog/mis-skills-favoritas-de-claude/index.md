---
title: "Mis skills favoritas de Claude como ingeniero y CEO"
author: Mehmet Akcin
language: es-CO
published: 2026-12-20
updated: 2026-12-20
canonical: https://mehmet.akcin.net/es/blog/mis-skills-favoritas-de-claude/
---

# Mis skills favoritas de Claude como ingeniero y CEO

Desde elegir una ciudad para instalar un clúster de GPU hasta revisar una web antes de publicarla, estas son las cinco skills que elegiría para Claude.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-20

Como muchos de ustedes, voy de Claude a ChatGPT, Gemini y Grok. A veces varias veces al día. Disfruto usando los cuatro. Cada pocas semanas aparece algo que me hace replantear cómo los uso.

Dejé de preguntarme cuál es el mejor. Me interesa mucho más cómo sacar lo mejor de cada uno.

A principios de mes escribí sobre [Los 5 skills de IA que uso cada semana](https://mehmet.akcin.net/es/blog/skills-de-ia-que-uso/). Ahora quiero compartir mis favoritas para cada plataforma. Empiezo con Claude.

## 1. Skill Creator

Si van a instalar una sola skill, empiecen por esta.

Cuando me encuentro explicándole lo mismo por tercera vez a un asistente de IA, me pregunto si convendría convertirlo en una skill. Cómo evalúo una propuesta comercial, qué espero de una revisión de código o incluso cómo me gusta redactar mis correos.

[Skill Creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator) me ayuda a reutilizar esas instrucciones. Después de más de dos décadas en ingeniería, me hace gracia estar escribiendo la documentación de mi propio cerebro.

## 2. Mi consejo asesor personal

Esta la creé para mí. Dirigir una empresa puede ser solitario. Quienes te rodean pueden tener muy buenas razones para ver las cosas de otra manera y a veces decides sin haber escuchado todas las perspectivas.

Así que creé seis asesores virtuales, cada uno con su propio encargo.

- Benjamin Graham cuestiona mis supuestos financieros.

- Mimar Sinan analiza los límites de la ingeniería.

- San Martín busca oportunidades de expansión.

- Inca Garcilaso se pone en el lugar del cliente.

- Juscelino Kubitschek pregunta cómo vamos a llevarlo a cabo.

- Santander piensa en las personas, la cultura y la confianza.

Elegí a propósito figuras de distintas épocas, disciplinas y regiones del mundo. Discrepan entre sí. A veces todos discrepan conmigo. Esas suelen ser las conversaciones que más me interesan.

## 3. Primeros principios

Paso mucho tiempo pensando en redes, centros de datos y cada vez más en la inferencia de IA. En casi todas las conversaciones sobre infraestructura aparecen supuestos que alguien formuló hace años y que los demás heredamos.

> ¿Dónde deberíamos instalar nuestro próximo clúster de GPU en América Latina?

Antes de hablar de ciudades quiero saber de dónde viene la demanda, cuántos milisegundos importan de verdad, qué potencia eléctrica hay disponible, cuánto cuesta la conectividad y quién pagará por la capacidad.

Esta skill me obliga a separar lo que sé de lo que creo. Una de mis instrucciones favoritas es muy sencilla.

> Si no encuentras pruebas de que algo ocurrió, dime que no encontraste pruebas. No concluyas que nunca ocurrió.

Esa distinción importa muchísimo cuando diriges una empresa.

## 4. Web App Testing

He vuelto a dedicar más tiempo a programar. Proyectos como [Piri](https://piri.akcin.net/) y [Menzil](https://miami.akcin.net/mtr/) me recordaron cuánto disfruto creando cosas. También lo poco que me gusta descubrir que algo funciona perfectamente en mi computadora y falla en la de otra persona.

A quien desarrolle una aplicación web le recomiendo echar un vistazo a [Web App Testing](https://github.com/anthropics/skills/tree/main/skills/webapp-testing) de Anthropic. Usa Playwright para interactuar con una aplicación local. Antes de publicar le pediría que comprobara lo siguiente.

- ¿Se puede navegar en una pantalla pequeña?

- ¿Qué pasa si una API tarda 15 segundos en responder?

- ¿Se puede usar la aplicación sin ratón?

- ¿Qué aparece cuando no hay datos?

- ¿El botón de volver del navegador funciona como se espera?

La IA ha acelerado mucho la programación. Quiero que las pruebas avancen al mismo ritmo.

## 5. Website Security Check

Con esta soy un poco parcial porque la desarrollé yo.

Veo a gente crear y publicar sitios web en una tarde. Es fantástico. Alguien con una idea puede tener un producto funcionando antes de cenar. Pero ¿quién revisa la seguridad antes de publicarlo?

Esa pregunta me llevó a crear [Website Security Check](https://github.com/mhmtkcn/site-launch-check), una skill gratuita y de código abierto. Ayuda a revisar cabeceras de seguridad, configuración de cookies, páginas privadas y prácticas de despliegue.

Quería que explicara cómo corregir el problema, qué podría dejar de funcionar y cómo comprobar el resultado. Decirle a alguien que tiene un problema es la parte fácil.

Preparé versiones para Claude y OpenAI. El verificador de cabeceras funciona en local y no requiere claves de API. [Descargar la skill para Claude (ZIP)](https://github.com/mhmtkcn/site-launch-check/raw/main/website-security-check-claude.zip)

## Algo que les recomiendo probar

Creen al menos una skill propia.

Piensen en algo que tardaron diez o veinte años en aprender a hacer bien y que hoy hacen casi por instinto. Intenten escribir exactamente cómo lo hacen.

Probablemente descubran que saben mucho más de lo que pensaban y que vale la pena revisar algunos de sus propios supuestos.

Empecé a escribir skills para enseñarle a un asistente de IA cómo pienso. Por el camino aprendí bastante sobre mi propia forma de pensar.

En la próxima entrega compartiré mis skills favoritas de ChatGPT. Si crearon una para Claude que usan de verdad todos los días, me encantaría conocerla. Me encuentran en [X](https://x.com/mhmdatx) o [LinkedIn](https://www.linkedin.com/in/mehmet).

## Fuentes

1. [Skill Creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator)
2. [Web App Testing](https://github.com/anthropics/skills/tree/main/skills/webapp-testing)
3. [Website Security Check](https://github.com/mhmtkcn/site-launch-check)
