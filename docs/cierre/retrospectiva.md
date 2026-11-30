# Retrospectiva del proyecto DRIFT

**Equipo:** Jerry Daniel Buelvas Mejía (`JerryDBM`, que firma en local como `Sherry`), Mauricio Andrés Fernández Espinosa (`maufern4ndez`), Luis Mario Pérez Díaz (`lmpdiaz12`) y Joshua David Reyes Leones (`JoshuaR01`).
**Fecha:** 29 de noviembre de 2026 · **Periodo:** del 9 de agosto (primer commit) al cierre S17.

Esta retrospectiva parte de hechos que se pueden comprobar en el historial y en la retroalimentación, no de impresiones. Cada afirmación remite a un commit, un PR o una revisión. Lo que salió mal se cuenta con el mismo detalle que lo que salió bien.

## 1. Qué funcionó

1. **La arquitectura hexagonal pagó lo que prometía.** CheapShark (S10), IsThereAnyDeal, Xbox y PostgreSQL (S14) entraron como adaptadores nuevos sin tocar el caso de uso `SearchGames` ni el dominio. Lo garantiza `test_architecture.py`, que falla si el dominio importa infraestructura. Eso es E2 cumplido con una prueba, no con una afirmación.
2. **Medir contra el umbral sin moverlo.** En S14 E1 dio 9,05 s frente a 3 s en el despliegue, y el equipo lo registró como **no cumple** en lugar de cambiar el umbral o quedarse con la cifra local (0,63 s). Esa honestidad es la que permitió en S17 buscar la causa en el código y encontrarla.
3. **Las copias de respaldo con fecha (ADR-0015).** Responder con el último precio, diciendo cuándo se tomó, es el mecanismo que mejor resistió las preguntas de la sustentación: la doble falla de la pregunta 2 se responde casi entera con él.
4. **Automatizar lo que el docente revisaba a mano.** `scripts/validar_docs.py` (S16), ejecutado en el CI, terminó con varias semanas de retroalimentación por enlaces rotos y ADR mal nombrados (S5, S6, S8). En S17 hicimos lo mismo con el historial de ADR (`scripts/auditar_adr.py`).
5. **Escribir la retroalimentación en el repositorio.** `correcciones.md` y arc42 §11.8 a §11.13 dejan un rastro de cada observación y de su estado. Por eso el cierre se pudo armar a partir de lo que ya estaba escrito.

## 2. Qué no funcionó

1. **Medimos E1 en el entorno real 12 semanas tarde.** E1 se declaró en S2, pero la primera medición en el despliegue fue en S14. Hasta entonces las mediciones eran locales y con fuentes simuladas sin TLS, y daban siempre bien. La causa más probable de los 9,05 s ya estaba en el código desde octubre: `resilient_http` creaba una conexión TLS nueva por llamada. Con 10 a 15 llamadas por búsqueda en 0,5 CPU, eso se ve en el primer minuto de una medición real. Lo corregimos en S17 ([ADR-0026](../adr/0026-cliente-http-compartido-para-las-fuentes.md)). Si lo hubiéramos medido en S8, cuando ya existía el despliegue, habría sido un ajuste de una semana y no una deuda del proyecto final.
2. **Una prueba protegía un defecto.** `test_search_uses_fallback_when_steam_is_unavailable` exigía, desde S4, que con todas las fuentes caídas DRIFT mostrara Minecraft a 79.900 en Xbox, un precio escrito a mano. La prueba estaba en verde y el defecto vivió 13 semanas. Lo encontramos solo porque una pregunta del docente («¿qué no debería inventarse?») nos obligó a escribir la prueba desde el requisito y no desde lo que el código ya hacía ([ADR-0027](../adr/0027-catalogo-local-sin-precios.md)).
3. **Un pipeline verde que no probaba casi nada.** Desde S13 el limitador de tasa hacía que schemathesis recibiera casi solo 401 y 429, y el contrato seguía «en verde». El docente lo señaló el 1 y el 2 de noviembre, y tardamos cuatro semanas en actuar. Cuando lo corregimos (S17), el contrato encontró en el primer intento un 422 indebido en compatibilidad. Aprendimos que mirar solo si el CI está en verde no basta: también hay que mirar qué respuestas recibió.
4. **La revisión entre pares no ocurrió y no lo escalamos.** arc42 §11.10 dijo «pendiente» en S14, S15 y S16. Nadie del equipo pidió la revisión ni avisó al docente de que no llegaba. El jurado tampoco entregó su formulario, y tampoco lo pedimos antes de la semana de cierre. El insumo de esta entrega es entonces solo la retroalimentación del docente. Es un error de proceso nuestro, no de la ficha.
5. **Un PR gigante dejó la documentación atrás.** El PR #62 (`cdb2486`) metió a la vez cuentas, favoritos, alertas, Xbox, IsThereAnyDeal, PostgreSQL y la página Explorar. Los diez ADR de esas decisiones quedaron «Propuesto» durante diez días, hasta el PR #72. Privacidad siguió diciendo que no había cuentas ni base de datos hasta que el docente lo marcó (S15-2). Un PR por decisión habría llevado cada ADR y su documentación junto con su código.
6. **Dos plataformas de despliegue que no se usaron.** Azure y Vercel (S8, ADR-0005 y ADR-0006) se mantuvieron unas cinco semanas junto al laboratorio y terminaron sirviendo una versión sin base de datos ni cuentas (S14-P11). Se retiraron en S14 (ADR-0022). Fue esfuerzo y confusión sobre «qué está desplegado» que una decisión temprana por el laboratorio habría evitado.
7. **El trabajo se concentró y no lo redistribuimos.** Entre S10 y el corte final hubo 47 commits propios, sin contar fusiones: 27 de Jerry, 9 de Mauricio, 8 de Luis Mario y 3 de Joshua. Los de Joshua terminan el 18 de octubre. No reasignamos tareas cuando la participación se desequilibró, y eso cargó en una sola persona los cambios más grandes de noviembre, justo los que llegaron con menos revisión.
8. **Editamos un ADR aceptado.** La auditoría de S17 encontró que ADR-0009 cambió 2 líneas de su validación dos días después de aceptarse (`02b9437`). La decisión no cambió, pero la regla del curso es clara, y ya nos la habían señalado en S8.
9. **Confiamos de más en el código generado con IA.** Buena parte del código de S12 a S14 se escribió con asistentes de IA ([registro de IA](../ia.md)). Los tres defectos que encontró el cierre estaban en código que funcionaba y tenía pruebas, pero que nadie había leído preguntándose cuándo debería fallar: los precios inventados, el 422 con identificadores de otras tiendas y la IP que no se olvidaba a los 60 s.

## 3. Qué haríamos distinto

| Problema | Qué haríamos | Cómo sabríamos que funciona |
|---|---|---|
| Medir tarde en el entorno real | Medir cada escenario con umbral en el despliegue en la misma semana en que existe el despliegue. Las mediciones locales solo sirven para comparar dos versiones | Un run de k6 contra el despliegue en cada corte, con el commit servido identificado |
| Pruebas que protegen el comportamiento actual | Escribir primero la prueba desde el requisito («no se muestra un precio sin fuente») y comprobar que falla con el código actual antes de corregirlo | Cada prueba nueva de S17 se ejecutó contra el código anterior y falló |
| CI verde sin cobertura real | Revisar en cada corte la distribución de códigos de estado del contrato, no solo si pasa | Las advertencias de schemathesis («solo 401/403») en el resumen del PR |
| Revisión entre pares y jurado | Pedir el insumo externo con fecha y escalarlo al docente si no llega en una semana | Un issue con fecha para cada insumo pendiente |
| PR gigantes | Un PR por decisión, con su ADR en «Aceptado» y la documentación afectada | Ningún ADR en «Propuesto» con su código ya en `master` |
| Participación desigual | Revisar cada dos semanas quién tiene qué tarea y redistribuir antes de que se acumule | Revisión cruzada obligatoria: ningún PR lo integra quien lo escribió |

## 4. Lecciones por integrante

Cuatro integrantes, cuatro lecciones. Cada una sale de algo que esa persona hizo en el proyecto, para bien o para mal.

### Jerry Daniel Buelvas Mejía

**Lección: cambiar un identificador público obliga a revisar todas las rutas que lo reciben, y un PR por decisión evita que la documentación se quede atrás.**

En el contrato 1.6.0 (PR #62) la búsqueda empezó a devolver identificadores de texto de Xbox, PlayStation y otras tiendas, pero `POST /games/{id}/compatibility` siguió aceptando solo enteros. Ninguna prueba lo detectó durante más de dos semanas, hasta que el contrato con estado de S17 encadenó la búsqueda con la compatibilidad y recibió un 422. ADR-0010 ya decía que el modelo público del juego es la decisión más cara de revertir, y aun así lo cambié dentro de un PR con otras seis funciones. Ese mismo PR dejó diez ADR en «Propuesto» y la privacidad desactualizada. La próxima vez, un cambio del contrato público va solo, con su prueba de contrato encadenada.

### Mauricio Andrés Fernández Espinosa

**Lección: las reglas de la documentación se automatizan desde la primera semana, y la evidencia nueva de un ADR aceptado va en un documento nuevo, no en el ADR.**

El validador de documentación (`scripts/validar_docs.py`, S16) eliminó de un golpe los enlaces rotos y los ADR mal nombrados que se repitieron en la retroalimentación desde S5. Llegó en la semana 16: el 11 de octubre, ADR-0008 pasó por cinco commits de crear, renombrar y borrar en un solo día, y esos errores los encontraba el docente y no el CI. El 20 de octubre actualicé la validación de ADR-0009 dentro del propio ADR ya aceptado (`02b9437`), que es justo lo que la regla prohíbe. Era evidencia nueva y debía ir en `docs/evidencias/`.

### Luis Mario Pérez Díaz

**Lección: una medición local con fuentes simuladas no es evidencia de rendimiento en producción; hay que medir primero donde corre el sistema.**

Mi medición de E1 en el despliegue (S14, `b2e489e`) fue la evidencia más incómoda del proyecto y la más útil: 9,05 s frente a 3 s. Pero llegó en la semana 14, y la comparé con una medición local de 0,63 s que excluía TLS a propósito, el costo que resultó ser la causa más probable. Con la integración de SonarCloud me pasó algo parecido: la revertí tres veces el 4 de octubre, y el docente la siguió marcando como faltante de S6 a S10. En los dos casos, conectar desde el principio con el entorno real habría ahorrado semanas de retroalimentación repetida.

### Joshua David Reyes Leones

**Lección: el tipo de un identificador es una decisión de contrato, no un detalle de implementación, y se decide una vez en el ADR y en el OpenAPI antes de tocar el código.**

El 28 de septiembre cambié el `game_id` de compatibilidad de `str` a `int` y de vuelta, en dos commits con diez minutos de diferencia (`84af301`, `3af8d26`). Quedó como entero sin un ADR ni una prueba que explicara por qué. Ese entero es el mismo que en S17 hizo fallar el contrato con los identificadores de otras tiendas. También preparé el despliegue en Azure y su estimación de costos (S8), que se retiró en S14 porque el laboratorio ya cubría lo necesario. Elegir la plataforma con el criterio de ADR-0022 desde el principio habría evitado mantener dos despliegues. Como equipo, además, no sostuvimos mi participación después del 18 de octubre (punto 7 de §2).

## 5. Recuento

| Integrante | Lecciones | ¿Específica del proyecto? | Evidencia citada |
|---|---:|---|---|
| Jerry Daniel Buelvas Mejía | 1 | Sí: contrato 1.6.0 y compatibilidad, PR #62 | PR #62, `324555f`, ADR-0010 |
| Mauricio Andrés Fernández Espinosa | 1 | Sí: validador y ADR-0009 | `scripts/validar_docs.py`, `02b9437` |
| Luis Mario Pérez Díaz | 1 | Sí: E1 en el despliegue y SonarCloud | `b2e489e`, reversiones del 4 de octubre |
| Joshua David Reyes Leones | 1 | Sí: tipo de `game_id` y Azure | `84af301`, `3af8d26`, ADR-0022 |
| **Total** | **4 de 4** | | |
