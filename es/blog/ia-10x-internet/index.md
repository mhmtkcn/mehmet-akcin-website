---
title: "Si la IA avanza diez veces más rápido, ¿qué pasa con internet?"
author: Mehmet Akcin
language: es-CO
published: 2026-12-19
updated: 2026-12-19
canonical: https://mehmet.akcin.net/es/blog/ia-10x-internet/
---

# Si la IA avanza diez veces más rápido, ¿qué pasa con internet?

¿Qué cambia para las redes y los centros de datos cuando el próximo cliente es un agente de IA? Diez reflexiones tras más de dos décadas construyendo internet.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-19

Muéstrame el plano de un futuro centro de datos y dime que tiene dos proveedores de fibra. Mi primera pregunta suele ser «¿Los dos cruzan el mismo puente?».

Pensé en ese puente mientras leía [AI 10X acceleration in 2027](https://x.com/eladgil/status/2133665154470683001), de Elad Gil. Un modelo puede mejorar en unas semanas. Abrir una segunda ruta de fibra puede tomar años. Si Elad se acerca siquiera a la realidad, ¿con qué frecuencia vamos a tropezar con esa diferencia de tiempos?

Llevo más de dos décadas trabajando en DNS, anycast, distribución de contenidos y redes globales. Estas son diez cosas en las que pienso de cara a 2027.

## 1. ¿Qué pasa con la hora pico cuando tus clientes nunca duermen?

Durante buena parte de mi carrera se podía aprender mucho de una ciudad mirando la gráfica de tráfico. La gente llegaba a casa, veía un partido, jugaba un rato y se acostaba.

Ahora imagina millones de agentes investigando, escribiendo código, consultando APIs y revisando el trabajo de otros agentes durante la noche. Algunas tareas podrían aprovechar las horas más baratas. Otras podrían arrancar a la vez porque alguien dejó la medianoche como hora predeterminada.

Quiero saber qué le pasa a la hora pico. Es la hora para la que tenemos que dimensionar la red.

## 2. ¿Dónde conviene ejecutar la inferencia?

Podemos entrenar un modelo a miles de kilómetros de quienes van a usarlo. Pero intenta hablar con un asistente de voz que se demora un poco más de la cuenta después de cada frase. De pronto importa mucho dónde se procesa la solicitud.

En la distribución de contenidos resolvimos un problema parecido acercando el contenido popular a los usuarios. Un video en caché puede quedarse en disco hasta que alguien lo pida. Una solicitud de inferencia necesita capacidad de cómputo en ese instante.

Creo que veremos grandes instalaciones junto a centros regionales más pequeños. Antes de acercar una GPU al usuario, mediría cuánto de la espera corresponde a la red, cuánto a la cola y cuánto al modelo.

## 3. Dos proveedores pueden compartir un punto de falla

Volvamos al puente. Dos operadores pueden venderte circuitos distintos que pasan por el mismo ducto. Un solo corte deja ambos fuera de servicio. Incluso edificios separados por cientos de kilómetros pueden depender del mismo tramo de fibra.

Antes de comprar el terreno quiero ver las rutas reales, los puntos de llegada de los cables submarinos, los puntos de intercambio de tráfico, las redes con las que puedo hacer peering y la capacidad disponible si pierdo una ruta.

## 4. Los próximos mercados de centros de datos pueden sorprendernos

La disponibilidad de energía, la refrigeración, el terreno y el plazo para recibir electricidad cambian el atractivo de una ubicación. Veo oportunidades en América Latina, Oriente Medio, África y Asia Central.

La energía barata llama mi atención. Luego pregunto cuándo la pueden entregar, quién puede operar las instalaciones, qué tan predecibles son las reglas y qué redes llegan hasta allí.

Cada país debería preguntarse qué parte de la economía mundial de la IA está especialmente bien preparado para atender.

## 5. Puede que tu próximo cliente nunca visite tu sitio web

Imagina que un desarrollador le pide esto a un agente.

> Despliega mi aplicación en cinco países. Mantén baja la latencia, garantiza que el servicio siga si falla una sede y gasta menos de 10.000 dólares al mes.

¿Puede consultar tu inventario, comparar latencias, calcular el costo del ancho de banda y activar un servidor con el presupuesto aprobado? ¿Puede retirarlo y verificar que dejaron de cobrarle?

Llevamos décadas facilitando la navegación a las personas y la indexación a los buscadores. Hoy le daría la documentación a un agente y observaría dónde se queda atascado.

## 6. Empezaría por los primeros minutos de una interrupción

Un corte de fibra puede generar cientos de alarmas, cambios de ruta y reportes de clientes. Un asistente útil ordenaría los eventos por hora, compararía las rutas afectadas con incidentes previos y le mostraría al ingeniero en qué basa su explicación.

Lo probaría con incidentes ya resueltos. Ocultaría el informe final y le daría solo la información disponible en los primeros minutos. ¿Con qué frecuencia acierta? Y, sobre todo, ¿qué tan convincente suena cuando se equivoca?

Quisiera saberlo antes de dejarlo hacer cambios en una red en producción.

## 7. ¿Quién le dio permiso al agente?

Cada vez es más fácil producir software a un ritmo que supera nuestra capacidad de revisarlo y mantenerlo. Los agentes agregan preguntas para quien recibe la llamada a las tres de la mañana.

Si cambió una ruta, quiero saber qué identidad hizo el cambio, quién lo autorizó, qué datos usó y cómo revocar el acceso. También necesito un registro que me permita reconstruir el incidente.

## 8. La experiencia cambia las preguntas

Últimamente dedico más tiempo a programar, probar modelos y contribuir a proyectos de código abierto. Había olvidado cuánto disfruto la ingeniería.

La IA puede producir mucho código en una tarde. Un ingeniero que ha vivido un incidente de enrutamiento sabe qué falla simular. Quien opera un centro de datos sabe qué fecha cuestionar en un estudio de viabilidad. Un emprendedor sabe que un producto técnicamente impresionante puede ser un pésimo negocio.

Quizás algunos de los fundadores más interesantes de la próxima década en IA ya tengan 20 o 30 años de experiencia en otro sector.

## 9. Me estoy acostumbrando a ser principiante otra vez

Me quedó dando vueltas una idea de Elad. Quienes usan IA todos los días pueden tener una percepción muy distinta de lo que es posible frente a quienes la prueban de vez en cuando.

Cuando un modelo falla en una tarea, quiero guardar la prueba para repetirla unos meses después.

Mi plan para 2027 es sencillo. Crear algo cada semana, probarlo con usuarios reales, contribuir al código abierto, dedicar más tiempo a entender el problema y abandonar antes los experimentos que demuestren que no funcionan.

## 10. El software y la construcción llevan ritmos distintos

Un equipo puede lanzar un modelo nuevo mientras el promotor de un centro de datos sigue esperando un transformador. Tender un cable submarino, construir una línea de transmisión o conectar un gran complejo a la red eléctrica puede tomar años.

De ese desfase saldrán algunos de los retos de ingeniería más interesantes. ¿Qué cargas podemos mover? ¿Dónde sobra capacidad hoy? ¿Qué limitación física vale la pena resolver primero?

## Lo que sigue despertando mi curiosidad

Desde la expansión del sistema raíz del DNS mediante anycast hasta la distribución de contenidos y la nube, he visto cómo cada generación necesita infraestructura que pocos años antes habría sido difícil justificar.

Parte de lo que construyamos para la IA quedará sin uso. Algunos lugares que hoy pasamos por alto resultarán ser justo donde más necesitábamos capacidad.

Después de más de dos décadas en este sector, me levanto temprano para escribir código y probar cosas que hace unos meses no podía hacer. Eso ya me dice que algo importante está pasando.

**Internet puso la información al alcance del mundo. La IA tiene el potencial de hacer lo mismo con la inteligencia.**

Y en algún lugar alguien todavía tiene que encontrar una segunda forma de cruzar el río.

*Gracias a Elad Gil por escribir [AI 10X acceleration in 2027](https://x.com/eladgil/status/2133665154470683001) e inspirar estas reflexiones.*

## Fuentes

1. [Elad Gil, “AI 10X acceleration in 2027”](https://x.com/eladgil/status/2133665154470683001)
