# 11. Riesgos y deuda técnica

## 11.1. Propósito

Esta sección identifica los principales riesgos técnicos y arquitectónicos de DRIFT, así como la deuda técnica que puede afectar su mantenibilidad, confiabilidad y evolución. Para cada riesgo se describe su posible impacto y las acciones necesarias para reducirlo.

Los riesgos descritos se deben revisar periódicamente y actualizar conforme evolucione la implementación del sistema.

## 11.2. Riesgos arquitectónicos y técnicos

| ID | Riesgo | Impacto | Estrategia de mitigación |
|---|---|---|---|
| R-01 | Indisponibilidad o cambios en las fuentes externas de videojuegos. | La búsqueda puede fallar o devolver información incompleta. | Encapsular las integraciones mediante puertos y adaptadores, validar las respuestas y manejar errores y tiempos de espera. |
| R-02 | Diferencias entre la arquitectura documentada y la implementación real. | Dificulta la comprensión, el mantenimiento y la evolución del sistema. | Mantener sincronizados los ADR, los diagramas C4, arc42 y el código fuente. Registrar formalmente los cambios arquitectónicos. |
| R-03 | Pérdida de información si el catálogo depende de almacenamiento en memoria. | Los datos pueden desaparecer al reiniciar el proceso y no compartirse entre instancias. | Verificar el mecanismo de persistencia actual y determinar si los requisitos requieren almacenamiento persistente. |
| R-04 | Cobertura insuficiente de pruebas del flujo principal de búsqueda. | Los errores funcionales pueden llegar a la rama principal sin detectarse. | Probar el endpoint de búsqueda, los casos de uso y la interacción con las fuentes externas mediante dependencias controladas. |
| R-05 | Falta de observabilidad del sistema desplegado. | Dificulta identificar errores y diagnosticar problemas en producción. | Incorporar logs útiles, comprobaciones de salud y métricas adecuadas al alcance del proyecto. |
| R-06 | Regresiones causadas por cambios en frontend, backend o infraestructura. | Puede afectar funcionalidades existentes y generar incompatibilidades. | Ejecutar pruebas automatizadas en CI y revisar los cambios antes de integrarlos. |
| R-07 | Configuración incorrecta o exposición de secretos. | Puede impedir el despliegue o comprometer las credenciales de servicios externos. | Gestionar la configuración mediante variables de entorno, proteger los secretos y evitar versionar credenciales. |

Los niveles de impacto anteriores son valoraciones cualitativas iniciales. Deben revisarse según la evidencia obtenida durante las pruebas y el despliegue.

## 11.3. Deuda técnica

La deuda técnica comprende decisiones o implementaciones que pueden facilitar el desarrollo inicial, pero que incrementan el costo de mantenimiento o limitan la evolución futura del sistema.

| ID | Elemento | Consecuencia potencial | Acción propuesta |
|---|---|---|---|
| DT-01 | Desactualización de los ADR y diagramas respecto al código. | La documentación puede describir decisiones o componentes que no corresponden con la implementación. | Revisar las decisiones arquitectónicas y actualizar la documentación o el código para mantener su coherencia. |
| DT-02 | Uso de almacenamiento en memoria, si continúa siendo el mecanismo principal. | Pérdida de datos entre reinicios y limitaciones para escalar la aplicación. | Definir los requisitos de persistencia y adoptar una solución persistente cuando el alcance lo requiera. |
| DT-03 | Manejo incompleto de errores de las fuentes externas. | Respuestas inestables y dificultades para diagnosticar fallos. | Estandarizar el manejo de errores y agregar pruebas para respuestas inválidas, vacías y fallos de conexión. |
| DT-04 | Cobertura insuficiente del flujo completo de búsqueda. | Las regresiones pueden pasar inadvertidas durante la integración. | Incorporar pruebas del flujo principal al pipeline de integración continua. |
| DT-05 | Evidencias de calidad y operación incompletas. | Dificultad para demostrar el cumplimiento de los requisitos de calidad. | Conservar resultados verificables de pruebas, análisis de calidad y comprobaciones del despliegue. |

Los elementos que dependan de una condición específica deben verificarse contra la versión actual del repositorio antes de considerarse deuda técnica confirmada.

## 11.4. Estrategia de seguimiento

La gestión de riesgos y deuda técnica se realizará mediante las siguientes actividades:

1. **Verificación:** contrastar cada riesgo con el código, las pruebas, la configuración y la infraestructura existentes.
2. **Priorización:** atender primero los riesgos que puedan afectar el funcionamiento de la búsqueda, la coherencia arquitectónica o la seguridad.
3. **Asignación:** asociar cada acción correctiva con una tarea y un responsable del equipo.
4. **Implementación:** realizar los cambios necesarios en el código, las pruebas o la documentación.
5. **Validación:** comprobar los resultados mediante pruebas reproducibles y conservar la evidencia correspondiente.
6. **Actualización:** revisar esta sección cuando cambie una decisión arquitectónica, se cierre una deuda técnica o aparezca un riesgo nuevo.

## 11.5. Relación con otras secciones de arc42

- **Sección 4 — Estrategia de solución:** relaciona los riesgos con los principios arquitectónicos de DRIFT.
- **Sección 5 — Vista de bloques:** identifica los componentes afectados por cada riesgo.
- **Sección 6 — Vista de ejecución:** permite analizar los escenarios de búsqueda y manejo de errores.
- **Sección 7 — Vista de despliegue:** describe los riesgos asociados a configuración, disponibilidad y operación.
- **Sección 8 — Conceptos transversales:** documenta mecanismos compartidos de validación, manejo de errores, logging y pruebas.
- **Sección 9 — Decisiones arquitectónicas:** registra las decisiones que justifican las soluciones adoptadas.
- **Sección 10 — Requisitos de calidad:** relaciona los riesgos con atributos como mantenibilidad, confiabilidad y capacidad de prueba.
- **Sección 12 — Glosario:** define los términos técnicos necesarios para interpretar esta sección.

## 11.6. Estado y mantenimiento de la sección

Esta sección constituye un registro inicial de riesgos y deuda técnica. Las valoraciones y los elementos pendientes de verificación deben ajustarse con base en la implementación real y en las evidencias obtenidas por el equipo.

La sección se considerará actualizada cuando los riesgos estén evaluados, las acciones prioritarias tengan responsables y los elementos cerrados cuenten con evidencia de validación.

## 11.7. Riesgos y deuda confirmados por el experimento E6

Verificados contra el código y las mediciones de [E6](../evidencias/e6-degradacion-bajo-carga.md) (octubre de 2026):

| Riesgo o deuda | Estado | Evidencia o mitigación |
|---|---|---|
| Una fuente lenta retenía la búsqueda y las respuestas sin esa fuente no lo avisaban. | Mitigado | Plazo por fuente de 3 s y aviso en `unavailable_sources` ([ADR-0008](../adr/0008-persistencia-ejecucion-y-degradacion-de-fuentes.md)); `backend/tests/test_source_degradation.py`. |
| Los adaptadores de Steam y CheapShark mantenían un lock durante la llamada HTTP y serializaban las búsquedas con caché fría. | Mitigado | `SingleFlightCache`: el lock protege solo el diccionario. |
| Si la búsqueda no devuelve ningún juego, no hay resultado donde llevar el aviso de la fuente faltante. | Abierto | La respuesta es una lista de juegos; llevar el aviso fuera de ellos cambia el contrato `GET /games/search`. Queda visible en los logs `source_unavailable` y `external_request_failed`; la métrica `drift_source_unavailable_total` no lo cuenta porque se calcula a partir de los resultados devueltos. Ver S11-F13. |
| Cada llamada `httpx.get` crea un cliente y su contexto TLS. En el equipo de medición cuesta cerca de 0,5 s de CPU por cliente. | Abierto | Medido al preparar E6 y excluido del experimento (ver límites de validez). La corrección es un cliente HTTP compartido por adaptador. |
| La fuente primaria (Steam) no tiene plazo propio. | Mitigado en S11 | Timeout explícito (3 s por defecto, configurable) y un reintento acotado en el adaptador; antes dependía del timeout por defecto de `httpx`. Ver §11.8. |
| No hay circuito de corte: la fuente que vence se vuelve a consultar en la siguiente búsqueda. | Aceptado | Descartado en ADR-0008 por añadir dependencias; revisar si la degradación se vuelve sostenida. |
| El hilo de una consulta abandonada sigue vivo hasta su timeout HTTP (5 s). | Aceptado | Acotado por ese timeout; con degradación sostenida puede acumular hilos. |
| Catálogo y cachés en memoria: se pierden al reiniciar y no se comparten entre réplicas. | Aceptado | Decisión 1 de ADR-0008. |

## 11.8. Modos de fallo de la integración con Steam (evidencia S11)

Alcance: la ruta `GET /games/search` → `SearchGames` → `CombinedGameRepository` → `ResilientGameRepository` → `SteamGameRepository` (`backend/app/infrastructure/external/steam/steam_game_repository.py`). El resto de adaptadores (CheapShark, PlayStation, requisitos de Steam) no se modificó y solo se menciona donde un fallo los afecta.

**Cómo leer la tabla.** Ningún modo de fallo está confirmado como ocurrido en producción: el repositorio no contiene registros de incidentes reales, y E6 usó fuentes simuladas. Todos son riesgos potenciales derivados del código. La columna «Exposición» es una valoración cualitativa del equipo, no una medición. Los intentos se cuentan como totales: 2 significa una llamada inicial y un reintento.

Los tres casos de la semana están en estas filas: Steam **no responde** (F01, F04 y F10), **responde tarde** (F02 y F12) y **responde dos veces** (F14). La repetición iniciada por el cliente es otro caso y está en F07.

| ID | Modo de fallo | Causa | Consecuencia para DRIFT | Exposición (cualitativa) | Impacto | Mitigación | Estado | Evidencia |
|---|---|---|---|---|---|---|---|---|
| S11-F01 | Steam no responde | Caída, DNS o conexión rechazada | Sin precios de Steam en la búsqueda | Media | Medio | Un reintento con backoff y jitter; si persiste, respaldo local y aviso en `unavailable_sources` | Implementada | `backend/tests/test_steam_resilience.py`: `test_transient_failure_is_retried_and_recovers`, `test_endpoint_reports_a_steam_failure_instead_of_a_silent_empty_search`; `test_search_games.py::test_search_uses_fallback_when_steam_is_unavailable` |
| S11-F02 | Steam responde después del tiempo límite | Latencia alta de Steam o de la red | Búsqueda lenta; antes dependía del timeout por defecto de `httpx` (5 s) | Media | Medio | Timeout explícito de 3 s por defecto (`DRIFT_STEAM_TIMEOUT_SECONDS`), un reintento y respaldo | Implementada, con límite: `httpx` aplica el timeout por fase (conexión, lectura, escritura), no como plazo total | `test_timeout_is_explicit_and_exhausts_the_attempts` |
| S11-F03 | Steam devuelve HTTP 429 | Exceso de peticiones desde la IP de la API | Sin precios de Steam; presión adicional si se insiste | Baja a media (cada búsqueda lanza hasta 6 llamadas) | Medio | Se respeta `Retry-After` en segundos si es ≤ `DRIFT_STEAM_MAX_RETRY_AFTER_SECONDS` (2 s); si pide más, se falla rápido y se degrada; sin la cabecera, backoff | Parcial: no se interpreta `Retry-After` en formato de fecha HTTP | `test_429_waits_for_retry_after_when_it_is_tolerable`, `test_429_with_excessive_retry_after_fails_fast`, `test_429_without_retry_after_uses_backoff` |
| S11-F04 | Steam devuelve HTTP 5xx | Fallo interno o mantenimiento de Steam | Igual que F01 | Media | Medio | Un reintento con backoff; después, respaldo y aviso | Implementada | `test_transient_failure_is_retried_and_recovers[500/503]`, `test_persistent_5xx_ends_as_controlled_error` |
| S11-F05 | Steam devuelve HTTP 4xx no transitorio | Petición rechazada o bloqueo (por ejemplo 403) | Reintentar no ayuda y agrava un posible bloqueo | Baja | Medio | Sin reintentos; respaldo y aviso | Implementada | `test_permanent_4xx_is_never_retried`, `test_endpoint_does_not_retry_a_permanent_4xx` |
| S11-F06 | JSON inválido o datos incompletos | Página HTML de error, cambio de formato o respuesta truncada | Antes (por lectura del código, sin prueba): `ValueError` o `KeyError` sin controlar y la API respondía 500 | Baja | Alto antes, medio ahora | Validación de la estructura: respuesta inválida se eleva como `ExternalSourceError` (respaldo y aviso); ítems sin `id` o `name` se descartan y, si todos son inválidos, se trata como fallo; un juego sin precio o con importe no numérico es un dato válido y queda sin precio | Implementada en el adaptador de Steam de búsqueda | `test_invalid_json_is_a_controlled_error_without_retry`, `test_malformed_search_payload_is_an_error_not_an_empty_result`, `test_incomplete_details_yield_a_game_without_price` |
| S11-F07 | El cliente repite la misma búsqueda | Reintento del usuario o del frontend | Ninguno: `GET /games/search` es una lectura sin efectos de negocio | Alta | Bajo | Caché en memoria de 60 s por consulta; análisis en arc42 §8.12 | Implementada (comportamiento previo) | `test_repeating_a_search_is_a_side_effect_free_read` |
| S11-F08 | Solicitudes concurrentes de búsqueda | Varios usuarios consultan lo mismo a la vez | Llamadas duplicadas a Steam | Media | Bajo a medio | `SingleFlightCache`: una carga en vuelo por clave | Parcial: consultas distintas simultáneas no tienen límite global de concurrencia hacia Steam | `test_source_degradation.py::test_single_flight_cache_loads_each_key_once_under_concurrency` |
| S11-F09 | Dependencia indisponible durante varias solicitudes | Caída sostenida de Steam | Cada búsqueda vuelve a pagar el intento fallido y su reintento | Baja | Medio | Circuit breaker evaluado y diferido, con criterios de revisión en ADR-0009 | Pendiente (decisión de posponer) | [ADR-0009](../adr/0009-decision-extraccion-integracion-steam.md) |
| S11-F10 | Conexión interrumpida durante la llamada | Corte de red o cierre remoto | Igual que F01 | Baja | Medio | Se trata como error de conexión: un reintento y respaldo | Implementada | `test_transient_failure_is_retried_and_recovers[RemoteProtocolError]` |
| S11-F11 | Respuesta inválida de una fuente secundaria (CheapShark, PlayStation) | Cuerpo no JSON o formato inesperado | Por lectura del código: `CombinedGameRepository` solo captura `httpx.HTTPError`; un `ValueError` de esas fuentes podría llegar al endpoint como 500. No verificado con una prueba | Baja | Alto | Reutilizar `get_json` en esos adaptadores y capturar `ExternalSourceError` | Pendiente (fuera del alcance S11) | Sin prueba |
| S11-F12 | La latencia acumulada por reintentos supera el umbral de E6 | Timeout de 3 s por intento, 2 intentos y espera de hasta 0,25 s | En el peor caso, cada fase (búsqueda y detalles) puede tardar cerca de 6,25 s antes del respaldo, frente al umbral p95 ≤ 5 s de E6. No medido | Baja | Medio | Los valores son configurables; falta un plazo total por búsqueda y medirlo con fuentes degradadas | Parcial | Cálculo por configuración; sin medición |
| S11-F13 | Steam cae y el respaldo no tiene el juego | Falla de Steam con una consulta que `InMemoryGameRepository` no contiene | La respuesta es una lista vacía con 200 y no se distingue de «sin resultados» | Media | Medio | Llevar el aviso fuera de la lista cambia el contrato; por ahora queda en el log `external_request_failed` (fuente, motivo, intentos, latencia) | Parcial: observable en logs, no en la respuesta ni en la métrica | Log verificado en `test_logs_report_retries_and_failures_without_the_user_query` |
| S11-F14 | Steam responde dos veces | (a) El mismo juego aparece dos veces en una misma respuesta de búsqueda. (b) Un reintento se lanza mientras la respuesta del primer intento todavía llega tarde | (a) Antes, verificado con prueba: el juego salía repetido en los resultados y sus detalles se pedían dos veces. (b) Ninguno: al vencer el plazo, el primer intento se abandona y su respuesta se descarta; la consulta es una lectura, así que Steam atiende dos lecturas sin efecto de negocio | Baja | Bajo | (a) Se conserva la primera aparición de cada juego por su id. (b) Solo se reintentan lecturas, que son idempotentes (§8.12) | Implementada | (a) `test_a_game_repeated_in_the_response_is_returned_once`; (b) `test_timeout_is_explicit_and_exhausts_the_attempts` |

### Mitigaciones implementadas y pendientes

Implementadas (`backend/app/infrastructure/external/resilient_http.py` y `SteamGameRepository`): timeout explícito y configurable, reintentos limitados a fallos transitorios, backoff exponencial con jitter completo, respeto de `Retry-After` en segundos, validación de la estructura de las respuestas, error controlado `ExternalSourceError` que `ResilientGameRepository` convierte en respaldo con aviso, y registros `external_retry` y `external_request_failed` sin la consulta del usuario.

Pendientes: circuit breaker (ADR-0009), plazo total por búsqueda, `Retry-After` en formato fecha, límite global de concurrencia hacia Steam, cliente HTTP compartido, extender el cliente resiliente a CheapShark, PlayStation y requisitos de Steam, y aviso en la respuesta cuando no hay resultados (requiere cambio de contrato).

Observabilidad: solo hay registros JSON. Los reintentos no tienen contador en `/metrics`, por lo que no existen métricas persistentes de reintentos; las existentes se reinician con el proceso.

### Actualización S12: estado de las filas que dependían de esta evidencia

Las filas de S11 no se reescriben; esta tabla indica qué cambió. Las pruebas de S12 están en `backend/tests/test_s12_*.py`; la medición, en [S12](../evidencias/s12-steam-degradado.md).

| ID | Estado en S11 | Estado tras S12 | Evidencia |
|---|---|---|---|
| S11-F11 | Respuesta inválida de una fuente secundaria: riesgo de 500, no verificado | **Mitigada.** CheapShark, PlayStation y los requisitos de Steam pasan por `get_json`; una respuesta inválida se eleva como `ExternalSourceError` y `CombinedGameRepository` la traduce a `unavailable_sources`. Una respuesta de otra forma ya no se cachea como «sin ofertas» | `test_cheapshark_unexpected_shape_is_a_failure_and_is_not_cached`, `test_combined_search_reports_a_typed_source_failure_without_failing` |
| S11-F12 | Latencia acumulada por reintentos: «no medido» | **Medida y mitigada con una hipótesis de laboratorio.** Con Steam sin responder, S11 tarda 6,24 s en el p95 (0 % de las búsquedas cumple 5 s); con un plazo total de 4 s el máximo observado es 4,03 s. Costo: con Steam lento (2,0–3,6 s por llamada), el 100 % de las búsquedas usa el respaldo. Corrida en un sandbox con un reemplazo de `httpx`: pendiente repetirla con las dependencias del proyecto | [S12](../evidencias/s12-steam-degradado.md), `test_s12_plazo_total.py` |
| S11-F09 | Circuit breaker diferido | **Sin cambios.** La medición muestra que con Steam caído cada búsqueda sigue gastando dos solicitudes (200 para 100 búsquedas), pero acotadas a 4 s. Se mantiene la decisión de ADR-0009; el dato se añade a sus condiciones de revisión | `steam-degradado-sandbox-shim.json` |
| S11-F13 | Steam cae y el respaldo no tiene el juego: respuesta vacía sin aviso | **Sin cambios.** Requiere un cambio de contrato | — |

Mejoras de S12 no previstas en la tabla de S11, encontradas al construir la matriz de consistencia ([arc42 §8.14](arc42_8_conceptos_transversales.md)): la sincronización de PlayStation ya no vacía el catálogo ante una respuesta sin juegos; la tasa de cambio no se vuelve a consultar de inmediato tras un fallo; CheapShark conserva la lista de tiendas anterior si falla su refresco.

Pendiente tras S12: circuit breaker (ADR-0009), `Retry-After` en formato fecha, límite global de concurrencia hacia Steam, cliente HTTP compartido, aviso en la respuesta cuando no hay resultados, y la tasa de cambio vencida servida sin aviso con la fuente caída. El cliente resiliente ya se extendió a CheapShark, PlayStation, requisitos de Steam y tasa de cambio; los catálogos de hardware conservan su propia política.

## 11.9 Amenazas aceptadas (evidencia S13)

Resultado del [modelo de amenazas](../seguridad/modelo-amenazas.md). Una amenaza aceptada no se mitiga más por ahora: se deja escrito el motivo y la condición que obligaría a revisarla. El riesgo R-07 de §11.2 (configuración o exposición de secretos) se concreta en A6 y A8.

| ID | Amenaza aceptada | Prioridad | Por qué se acepta | Se revisa si… | Dueño |
|---|---|---|---|---|---|
| A4 | Una fuente externa devuelve enlaces manipulados hacia sitios maliciosos | 2 Baja (P1 × I2) | Las fuentes son tiendas reconocidas por HTTPS. Los enlaces se abren con `rel="noopener noreferrer"` y React 19 bloquea las URLs `javascript:`. Validar dominios por tienda obliga a mantener una lista que cambia cada vez que CheapShark añade una tienda. | Se añade una fuente nueva menos confiable o aparece un enlace inesperado en los registros | JerryDBM |
| A6 | Se filtran las URLs privadas (gist secreto) de los puntajes de hardware | 1 Baja (P1 × I1) | Los puntajes se derivan de benchmarks públicos; una filtración no expone datos de usuarios ni credenciales. Las URLs no están en el repositorio, solo en Dokploy. | Esas copias pasan a contener datos propios o no públicos | JerryDBM |
| S13-R1 | El backend serverless de Vercel no tenía el limitador de tasa | Media | **Cerrado el 13 de noviembre de 2026:** el despliegue en Vercel se retiró ([ADR-0022](../adr/0022-desplegar-solo-en-el-laboratorio.md)); la única API pública es la del laboratorio, que sí lo tiene. | Se vuelve a publicar una API fuera del laboratorio | JerryDBM |
| S13-R2 | El límite de tasa y el token son por proceso y compartidos (ADR-0011, ADR-0012) | Baja | Hay una instancia por entorno; un almacén compartido (Redis) lo descarta ADR-0010. El token no distingue al integrante del equipo, pero el registro guarda la IP de origen. | Se escala a varias instancias o el equipo crece | JerryDBM |
| S13-R3 | La IP que guarda el registro de acceso de uvicorn se puede falsificar | Baja | `backend/Dockerfile` arranca uvicorn con `--forwarded-allow-ips "*"`, que toma la **primera** IP de `X-Forwarded-For`, la que escribe el cliente. Solo afecta al registro de acceso: el limitador y el evento administrativo usan la última IP, la que agrega el proxy. La IP de la red interna de Traefik en el laboratorio no es fija. | Se necesita usar el registro de acceso como evidencia de auditoría | JerryDBM |
| S13-R4 | El proxy del laboratorio (Traefik) registra la IP y la URL con la consulta | Baja | Es propio del alojamiento y no se puede desactivar del todo desde DRIFT. Se declara en [privacidad](../seguridad/privacidad.md); los pendientes P1 y P2 de ese documento lo reducen. | Cambia la normativa aplicable o se publica el sitio fuera del ámbito académico | JerryDBM |

**Riesgos que no se aceptan:** las amenazas de prioridad Alta (A1, A2 y A3) se mitigaron antes de cerrar la actividad. Su estado está en la tabla del modelo de amenazas.

## 11.10 Revisión entre pares y medición de E1 (evidencia S14)

### Lo que señaló la revisión entre pares

**Estado al cierre (29 de noviembre de 2026): no hubo revisión entre pares de DRIFT.** Nadie revisó el proyecto en la actividad de S14 y el equipo no recibió ningún señalamiento: no hay texto en los issues, en los pull requests ni en ningún documento entregado al equipo. La tabla queda vacía a propósito, para no atribuir a los pares algo que no dijeron.

Es una falla del equipo. La sección quedó «pendiente» tres semanas (S14, S15-1 y S16) sin que nadie pidiera la revisión ni escalara su ausencia. La [retrospectiva](../cierre/retrospectiva.md) lo analiza. En el cierre, el insumo externo es la retroalimentación del docente ([matriz de cierre](../cierre/matriz-retroalimentacion.md)).

*Texto original de S14:* los señalamientos de los pares todavía no están en el repositorio: no aparecen en sus issues ni en sus pull requests. No se registra ninguno hasta tener el texto real, para no atribuir a los pares algo que no dijeron.

Cuando el equipo los aporte, se anotarán **todos** en esta tabla, se vayan a corregir o no, con uno de estos estados:

- **Corregido:** el cambio está en el repositorio y la columna de evidencia lo enlaza.
- **Asumido:** el equipo conoce el problema y decide no corregirlo por ahora. Se escribe el motivo y la condición que obligaría a revisarlo.
- **Pendiente:** se va a corregir, pero todavía no está hecho.

| ID | Señalamiento de los pares | Dónde aplica | Estado | Evidencia o motivo |
|---|---|---|---|---|
| — | Ninguno: no hubo revisión entre pares | — | Cerrado sin señalamientos | Ver la retrospectiva del cierre |

### Riesgos y deuda que dejó la medición de E1

- **Medición vigente:** [en el despliegue](../evidencias/s14-e1-medicion.md). Con búsquedas distintas, p95 mediano de 9,05 s frente a ≤ 3 s: no cumple.
- **Complemento:** [en local, con fuentes simuladas](../evidencias/s14-medicion-e1.md). P95 mediano de 0,63 s: no describe el sistema desplegado.

| ID | Riesgo o deuda | Estado | Evidencia | Siguiente paso o motivo |
|---|---|---|---|---|
| S14-R1 | Con 50 usuarios y búsquedas distintas, E1 no cumple: p95 de 9,05 s frente a 3 s, en 3 de 3 corridas. | Pendiente | [Medición S14](../evidencias/s14-e1-medicion.md) | Revisar los registros y `/metrics` del despliegue para confirmar la causa. Luego evaluar el cliente HTTP compartido (§11.7) y volver a medir. |
| S14-R2 | Bajo esa carga, cerca del 30 % de las búsquedas responde sin CheapShark. El aviso funciona, pero el usuario ve menos precios. | Pendiente | Mismas corridas: 14 a 15 de 50 | Confirmar si vence el plazo de 3 s por la carga o por la fuente. |
| S14-R3 | Con los mismos títulos, de 1 a 6 de 50 respuestas llegan vacías y sin aviso. Puede ser un fallo oculto de una fuente. | Pendiente | Mismas corridas. Relacionado con S11-F13 | Cruzar con `source_unavailable` y `external_request_failed`. Corregirlo requiere cambiar el contrato. |
| S14-R4 | La corrida `misma-3` tuvo una solicitud fallida y un p95 de 5,86 s, sin causa identificada. | Pendiente | `s14-resultados/misma-3.json` | Revisar si se repite al volver a medir. |
| S14-R5 | La medición local excluye el costo TLS de crear un cliente `httpx` por llamada (§11.7) y el límite de 0,5 CPU del despliegue. | Asumido | [Medición local](../evidencias/s14-medicion-e1.md) | Se excluye el TLS a propósito para no tocar servicios reales. Se revisa al implementar el cliente HTTP compartido. |
| S14-R6 | Con el límite por defecto (60 por minuto por IP, ADR-0012), los usuarios detrás de una misma IP reciben 429 si entre todos superan 60 búsquedas por minuto. Con 50 búsquedas por corrida no se superó: hubo 0 respuestas 429. | Asumido | [Medición S14](../evidencias/s14-e1-medicion.md) | Es el comportamiento elegido en ADR-0012 contra el abuso. Se revisa si aparecen 429 legítimos en los registros. |
| S14-R7 | Con una fuente lenta, E1 tampoco se cumple: el p95 fue de 3,61 s en E6 (local, con fuentes simuladas) y de 4,01 s en S12 con Steam sin responder. | Asumido | [E6](../evidencias/e6-degradacion-bajo-carga.md) y [S12](../evidencias/s12-steam-degradado.md) | E1 declara «operación normal». La degradación la cubren E5 y E6 con su propio umbral de 5 s. |
| S14-D1 | El plazo total de Steam era de 5 s en el código y de 4 s en `deploy/.env.example`, §8.13 a §8.15 y la evidencia S12. | Corregido | [ADR-0013](../adr/0013-plazo-total-en-la-busqueda-de-steam.md) y `steam_game_repository.py` | El código pasó a 4 s. Falta aceptar el ADR, desplegar y medir: la medición en el despliegue se hizo con el código anterior. |
| S14-D2 | No se puede saber qué commit está desplegado: la API no lo expone. | Pendiente | Entorno de la [medición S14](../evidencias/s14-e1-medicion.md) | Evaluar exponer la versión en `/health`. |

El umbral de E1 no se cambió para hacerlo cumplir.

**Cambio de numeración:** los riesgos S14-R2, S14-R3 y S14-R4 del PR #60 son ahora S14-R5, S14-R6 y S14-R7. Su S14-R1 («E1 no está medido sobre el entorno desplegado») quedó cerrado con la medición vigente.

## 11.11 Verificaciones pendientes tras las cuentas, favoritos y Xbox (13 de noviembre de 2026)

Revisión de lo que quedó sin verificar al añadir el inicio de sesión, los favoritos con alertas, la tienda de Xbox y la copia de respaldo en PostgreSQL.

| ID | Pendiente | Estado | Evidencia o motivo |
|---|---|---|---|
| S14-P1 | Las rutas de cuentas, dispositivos, favoritos, alertas, recomendación, portada, tiendas, `/health`, `/metrics` y la recarga de puntajes no estaban en `openapi.yaml`. | Resuelto | Contrato 1.7.0 (1.8.0 con `/games/explore`). schemathesis cubre las 28 operaciones sin fallos (1.035 casos, semilla 42) con las versiones de `requirements.txt` (FastAPI 0.162, Starlette 1.10). Al documentarlas aparecieron dos defectos, corregidos: el `Allow` de las respuestas 405 omitía métodos y `PUT /favorites/alerts` guardaba un favorito llamado «alerts». |
| S14-P2 | Los diagramas Mermaid nuevos de C4 y arc42 no se habían renderizado. | Resuelto | Los 17 diagramas de `docs/c4/` y de arc42 §5, §6 y §8 renderizan sin errores con Mermaid 11.4.1. |
| S14-P3 | E1 y E6 no se habían vuelto a medir tras los cambios de búsqueda. | Resuelto en local | [Nueva medición](../evidencias/s14-remedicion-e1-e6.md): E1 con p95 mediano de 955 ms y E6 de 3,41 s; ambos cumplen. No es comparable con las cifras anteriores (otro equipo) ni cambia el resultado del despliegue (S14-R1). |
| S14-P4 | La búsqueda de Portal 2 mostraba un precio de PlayStation unido por nombre. | Resuelto | Era el mismo juego, pero la versión de **PS3**, que no corre en PS4 ni PS5. El adaptador de PlayStation ahora descarta los productos que solo corren en PS3 o PS Vita. Se quitó el mapeo fijo de ese producto a Steam. |
| S14-P5 | Una edición de consola con nombre propio no se une al juego de PC. | Abierto | Ejemplo: «Hollow Knight Edición Corazón Vacío» (PS5) no se une a «Hollow Knight». La normalización solo quita «edición estándar, deluxe, digital o ultimate». Ampliarla sin datos podría unir juegos distintos. |
| S14-P6 | Las alertas de precio no avisan si la persona no entra a DRIFT. | Aceptado | Decisión de [ADR-0021](../adr/0021-alertas-de-precio.md) (sin correo ni procesos en segundo plano). Se revisa si las personas piden avisos sin entrar; el diseño con outbox está en §8.12. |
| S14-P7 | El inicio de sesión con una cuenta real de Google no se ha probado. | Verificado en local | El 13 de noviembre de 2026 una persona del equipo inició sesión con su cuenta de Google en `http://localhost:3000` y funcionó. Falta repetirlo en el laboratorio (pasos G9 y G10 de la [guía de verificación](../evidencias/verificaciones-pendientes-google-y-laboratorio.md)). |
| S14-P8 | `deploy/compose.lab.yaml` con PostgreSQL no se ha levantado con Docker. | Pendiente | El adaptador y las migraciones sí se prueban en CI contra PostgreSQL 17. Pasos en la misma guía. |
| S14-P9 | Algunas carátulas de la portada no cargaban (Call of Duty: Modern Warfare 4, AION 2, Phantom Blade Zero, entre otras). | Resuelto | En los juegos recientes Steam guarda las imágenes en carpetas con un código; la ruta armada con el identificador daba 404 (7 de 12 de los más vendidos). La portada pide ahora las rutas reales a `IStoreBrowseService/GetItems`. Si ese servicio falla, usa las armadas como antes. En el navegador, las 106 imágenes de la portada y de «Explorar» cargaron. |
| S14-P10 | Antes de esta revisión, las pruebas y schemathesis se corrieron en local con FastAPI 0.135, no con la 0.162 de `requirements.txt`. | Resuelto | Con la 0.162, la corrección del `Allow` de los 405 no veía las rutas de cuentas (el router incluido se guarda como `_IncludedRouter`). Se corrigió y todo se volvió a correr con las versiones del proyecto: 454 pruebas y el contrato completo. |
| S14-P11 | Azure y Vercel seguían desplegando una versión sin base de datos ni cuentas. | Resuelto | Se retiraron del repositorio ([ADR-0022](../adr/0022-desplegar-solo-en-el-laboratorio.md)): workflow, `infra/azure/`, `backend/startup.sh` y `deployment/vercel/`. Quedan por borrar a mano los secretos `AZUREAPPSERVICE_*` de GitHub, los recursos de Azure y los proyectos de Vercel. |

## 11.12 Seguimiento de la evaluación del 17 de noviembre de 2026

| ID | Señalamiento o hallazgo | Estado | Evidencia o motivo |
|---|---|---|---|
| S15-1 | Faltan los señalamientos de la revisión entre pares | **Pendiente** | §11.10 sigue vacía: no se registra ninguno hasta tener su texto real |
| S15-2 | La privacidad afirmaba que no había cuentas ni base de datos | Resuelto | [Privacidad](../seguridad/privacidad.md) reescrita sobre `a0e18f9` |
| S15-3 | El modelo de amenazas no integraba cuentas, favoritos ni alertas | Resuelto | [Modelo de amenazas](../seguridad/modelo-amenazas.md), sección 6, A12 a A25 |
| S15-4 | E1 debe repetirse sobre un commit desplegado identificable | **Pendiente de desplegar** | `/health` publica la huella del código y `scripts/verificar_despliegue.py` la traduce a un commit. La medición se repite después de desplegar |
| S15-5 | Falta evidencia pública del Quality Gate | Resuelto para `a0e18f9` | [Evidencia de SonarCloud](../evidencias/calidad-sonarcloud.md); actualizar con el commit final |
| S15-6 | ADR-0013 a ADR-0022 seguían como propuestos | **Resuelto** (2026-11-23) | Los ADR-0013 a ADR-0025 pasaron a Aceptado; [ADR-0023](../adr/0023-ratificar-decisiones-de-noviembre.md) deja el registro de la ratificación |
| S15-7 | Cadena de trazabilidad de las funciones nuevas | Resuelto | Filas F1 a F5 de [aspectos](../aspectos.md) |
| S15-8 | DRIFT recomendaba tiendas donde el juego no se activa en Colombia | Mitigado | [ADR-0024](../adr/0024-precios-de-colombia-y-de-referencia.md). GOG y Epic siguen como referencia aunque tengan precio para Colombia |
| S15-9 | Vulnerabilidad moderada en `next` 16.4.3 | Resuelto | `next` 16.4.6; `npm audit` sin hallazgos |
| S15-10 | Sin copias de seguridad de PostgreSQL | **Parcial** | Procedimiento escrito en la [guía](../evidencias/verificaciones-pendientes-google-y-laboratorio.md), sección 3; sin ejecutar |
| S15-11 | Las casillas de Google y del laboratorio siguen sin marcar | **Pendiente** | Necesitan una cuenta real y acceso al servidor |

R-03 y DT-02 quedan mitigados para los datos de usuario con PostgreSQL (ADR-0014). El catálogo de PlayStation y las cachés de 60 s siguen en memoria por decisión.

## 11.13 Cierre S17: estado tras aplicar la retroalimentación (29 de noviembre de 2026)

Cada fila remite a la [matriz de cierre](../cierre/matriz-retroalimentacion.md), que tiene el origen, la clasificación y los enlaces.

| ID | Riesgo, deuda o pendiente | Estado | Evidencia o motivo |
|---|---|---|---|
| S14-R1 | E1 no cumple en el despliegue: p95 de 9,05 s frente a 3 s | **Sigue sin cumplir: p95 4,58 s** (medido en el laboratorio el 29/11) | Causa probable: una conexión TLS nueva por llamada, en 0,5 CPU. Cambio de [ADR-0026](../adr/0026-cliente-http-compartido-para-las-fuentes.md). Medido con el mismo procedimiento sobre `8a8e44f` ([evidencia S17](../evidencias/s17-e1-y-laboratorio.md) §2): con búsquedas distintas, el p95 mediano bajó de 9,05 s a 4,58 s (peor 5,71 s), pero no llega a 3 s. Con la misma búsqueda, 0,38 s. Se sigue lo que dice ADR-0026 en «Cuándo revisar» |
| S14-R5 | La medición local excluía el costo TLS de un cliente por llamada | Cerrado | El costo ya no existe en el código: las conexiones se reutilizan |
| S14-D2 | No se sabía qué commit estaba desplegado | Cerrado (PR #66) | `/health` publica la huella y `scripts/verificar_despliegue.py` la traduce a un commit |
| S14-R3 | Respuestas vacías sin aviso de la fuente caída | **Aplazado** | Avisarlo exige cambiar `GET /games/search` de una lista a un objeto: es el contrato público, la decisión más cara de revertir según [ADR-0010](../adr/0010-costo-de-reversion-de-las-decisiones-de-datos.md). Requiere una versión 2 del contrato y migrar el frontend. Matriz, fila R13 |
| S17-1 | Sin copia de Steam, el catálogo local mostraba precios escritos a mano junto al aviso de Steam no disponible | Corregido | [ADR-0027](../adr/0027-catalogo-local-sin-precios.md), `test_s17_tienda_y_base_caidas.py` |
| S17-2 | `ResilientSourceSnapshotStore.is_degraded()` no se exponía | Corregido | `/metrics`, `snapshot_store` (contrato 1.10.0) |
| S17-3 | El contrato en CI recibía casi solo 401 y 429 | Corregido | El CI corre el contrato con token y sin límite de tasa: 29 de 29 operaciones y 1.132 casos en local. Así apareció un 422 indebido en compatibilidad con identificadores de otras tiendas, ya corregido |
| S17-4 | Las 4 operaciones con sesión no se ejercitan en el contrato | Asumido | Una sesión exige Google. Un inicio de sesión de prueba dentro de la API sería una puerta trasera en producción. Las cubren las pruebas de `test_cuentas.py` y `test_favoritos.py` |
| S17-5 | El limitador declaraba olvidar la IP a los 60 s, pero solo limpiaba al llegar a 10.000 clientes | Corregido | Limpieza una vez por ventana; [privacidad](../seguridad/privacidad.md) |
| S13-R3 | La IP del registro de acceso de uvicorn se podía falsificar | Cerrado | Ese registro está desactivado (`--no-access-log`) |
| S15-10 | Sin copias de seguridad probadas de PostgreSQL | **Verificado en el laboratorio el 29/11** | B1 a B5 se cumplen en la [evidencia S17](../evidencias/s17-e1-y-laboratorio.md) §5: la copia restaurada revive la cuenta borrada y repetir el borrado la elimina. La regla de repetir los borrados está en §8.18. Las copias no se programan: siguen siendo manuales |
| S15-11 | Google y el laboratorio sin verificar | **Verificado en el laboratorio el 29/11, salvo PostgreSQL detenido** | Token, límite de tasa, proxy, Google, favorito y sesión tras reiniciar la API: [evidencia S17](../evidencias/s17-e1-y-laboratorio.md) §3 y §4. Sin comprobar: la columna `Secure` de la cookie (sin herramientas de desarrollador). No ejecutado: PostgreSQL detenido (P1 a P3), porque Dokploy no permite al equipo detener contenedores |
| S17-6 | Hallazgos de SonarCloud abiertos sin clasificar | Corregido | Los 31 abiertos en `6220c86` (3 críticos, 22 mayores y 6 menores; 0 bugs y 0 vulnerabilidades) se corrigieron. Inventario en la matriz, fila R10 |
