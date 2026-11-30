# ADR-0027: Mostrar los juegos del catálogo local sin precios cuando Steam falla sin copia

- **Estado:** Aceptado
- **Fecha:** 2026-11-29
- **Decisores:** Equipo de desarrollo de DRIFT
- **Modifica a:** [ADR-0008](0008-persistencia-ejecucion-y-degradacion-de-fuentes.md), solo en lo que entrega el catálogo local de respaldo de Steam (`InMemoryGameRepository`). La ejecución síncrona y la degradación controlada de las fuentes siguen vigentes.
- **Relacionado con:** [ADR-0015](0015-copia-de-respaldo-de-las-fuentes.md) (copia de respaldo de cada fuente), [ADR-0014](0014-postgresql-como-persistencia.md) (PostgreSQL y memoria) y [ADR-0024](0024-precios-de-colombia-y-de-referencia.md) (qué precios se presentan como comparables)
- **Origen:** pregunta 2 de la sustentación en la revisión S16 del docente (fila R02 de la [matriz de cierre](../cierre/matriz-retroalimentacion.md))

## Contexto

El docente preguntó: *si una tienda agota el plazo y PostgreSQL cae al mismo tiempo, ¿qué se conserva, qué se marca degradado y qué no debería inventarse?*

Para responder con pruebas y no de memoria, se armó la misma composición de fuentes de `app/main.py` con PostgreSQL caído y Steam sin responder. Así apareció un defecto:

- Si Steam falla y no hay copia de esa búsqueda (por ejemplo, porque PostgreSQL está caído y el proceso se acaba de reiniciar), `ResilientGameRepository` responde con el catálogo local `InMemoryGameRepository`.
- Ese catálogo tiene cuatro juegos con **precios escritos a mano en S4** (por ejemplo, Minecraft a 119.900 en Steam y a 79.900 en Xbox). Esos precios no tienen fecha ni fuente.
- La respuesta mostraba esos precios **junto al aviso «Steam no respondió»**. La persona veía un precio de Steam presentado como actual justo cuando Steam no había entregado ninguno.
- Una prueba existente (`test_search_uses_fallback_when_steam_is_unavailable`) exigía ese comportamiento: con todas las fuentes caídas esperaba el precio de Xbox de 79.900.

Esto contradice dos decisiones posteriores. ADR-0015 dice que una copia sin datos no se presenta como dato guardado. ADR-0024 dice que solo se compara un precio con fuente conocida.

## Alternativas

1. **Conservar la identidad del juego y quitar sus precios, enlaces y descuentos.** El juego sigue apareciendo, con Steam en `unavailable_sources`, y solo lleva precios de fuentes que sí respondieron o de su copia fechada.
2. **Eliminar el catálogo local.** Sin copia de Steam, la búsqueda devolvería solo lo de las demás tiendas. Pero si ninguna responde, la respuesta queda vacía y sin ningún aviso, que es el problema de S14-R3 (respuestas vacías sin aviso), y ese caso empeoraría.
3. **Dejar los precios y marcarlos como «de referencia».** Seguiría mostrando cifras inventadas; ADR-0024 reserva «de referencia» para precios reales de tiendas fuera de Colombia.
4. **Mantener el comportamiento.** Es la respuesta incorrecta a la pregunta: DRIFT inventaría precios en el peor momento.

## Decisión

Se adopta la **alternativa 1**. Cuando Steam falla y no hay copia, `ResilientGameRepository` devuelve los juegos del catálogo local **sin precios, enlaces ni descuentos**, con `unavailable_sources = ["Steam"]`. Los precios que se muestren vienen de las demás fuentes que respondieron o de su copia de respaldo, que lleva fecha en `cached_sources`.

Para que el estado degradado del almacén de copias se pueda ver, `GET /metrics` añade `snapshot_store`, con dos campos:

- `durable`: si las copias van a PostgreSQL.
- `degraded`: si PostgreSQL está en pausa por un fallo y las copias quedan solo en memoria.

`ResilientSourceSnapshotStore.is_degraded()` ya existía, pero nada lo exponía. Contrato 1.10.0.

### Respuesta a la pregunta, comprobada

| Pregunta | Respuesta | Prueba |
|---|---|---|
| ¿Qué se conserva? | Los precios de las tiendas que respondieron a tiempo. Si la tienda caída tiene copia en la memoria del proceso (de menos de 72 h), su último precio, con la hora en `cached_sources`. La búsqueda responde 200. | `test_with_a_copy_in_memory_the_failed_store_answers_from_it_with_its_date` |
| ¿Qué se marca degradado? | La tienda sin respuesta ni copia, en `unavailable_sources`. El almacén de copias, en `/metrics` (`snapshot_store.degraded`). La base caída no se vuelve a consultar durante 30 s, así que su espera no se suma a cada búsqueda. | `test_without_any_copy_the_failed_store_has_no_price_and_is_flagged`, `test_metrics_report_whether_the_snapshot_store_is_degraded` |
| ¿Qué no se inventa? | Ningún precio de la tienda caída: ni uno que no llegó ni el del catálogo local de S4. | La misma prueba. Falla con el código anterior: mostraba Steam a 119.900. |
| Límite asumido | La copia en memoria no sobrevive a un reinicio mientras PostgreSQL está caído. | `test_a_copy_is_lost_on_restart_while_the_database_is_down` |

Las cuentas, los favoritos y las alertas sí dependen de PostgreSQL. Con la base caída responden 503 y no hay copia en memoria (ADR-0017): eso no cambia.

## Consecuencias

**A favor**

- DRIFT no presenta como real un precio que no salió de ninguna tienda.
- La respuesta a la pregunta queda en pruebas que se ejecutan en CI, no solo en la sustentación.
- Quien opera el laboratorio ve en `/metrics` si las copias están cayendo solo a memoria.

**En contra**

- Con todas las fuentes caídas y sin copia, Minecraft, Cyberpunk 2077, Elden Ring y Red Dead Redemption 2 salen sin precio. Es la respuesta honesta, pero se ve vacía.
- Cambia el comportamiento público de la búsqueda (se registra en el contrato 1.10.0). El frontend ya maneja un juego sin precios: no muestra «mejor precio», `PurchaseOptions` dice «No hay precios disponibles en este momento» y debajo «No se pudo consultar: Steam».
- El catálogo local sigue en el código solo para conservar el nombre del juego. Si el caso no aparece en los registros (`source_unavailable` con Steam y sin `source_served_from_backup`), conviene retirarlo.

## Cuándo revisar esta decisión

- Si se agrega otra fuente principal además de Steam, el catálogo local deja de tener sentido y se retira.
- Si se resuelve S14-R3 (avisar en una respuesta vacía que una fuente falló), la alternativa 2 pasa a ser viable.

## Trazabilidad

- **Código:** [`resilient_game_repository.py`](../../backend/app/infrastructure/persistence/resilient_game_repository.py), y `snapshot_store_status` en [`main.py`](../../backend/app/main.py).
- **Pruebas:** [`test_s17_tienda_y_base_caidas.py`](../../backend/tests/test_s17_tienda_y_base_caidas.py) y [`test_search_games.py`](../../backend/tests/test_search_games.py), cuya aserción se invirtió.
- **Contrato:** [`openapi.yaml`](../api/drift/openapi.yaml) 1.10.0 e [historial](../api/drift/contrato_API_DRIFT.md).
- **arc42:** [§6](../arc42/arc42_6_Vista_Ejecucion.md) (escenario de degradación doble) y [§11.13](../arc42/arc42-11-riesgos-y-deuda-tecnica.md).
- **Matriz de cierre:** fila R02.
