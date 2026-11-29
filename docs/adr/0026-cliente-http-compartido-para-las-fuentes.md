# ADR-0026: Reutilizar las conexiones con un cliente HTTP compartido para las fuentes externas

- **Estado:** Aceptado
- **Fecha:** 2026-11-29
- **Decisores:** Equipo de desarrollo de DRIFT
- **Relacionado con:** [ADR-0009](0009-decision-extraccion-integracion-steam.md) (la integración con Steam sigue dentro del monolito), [ADR-0013](0013-plazo-total-en-la-busqueda-de-steam.md) (plazo total por búsqueda; no cambia), escenario E1 ([arc42 §10](../arc42/arc42_10_Requisitos_Calidad.md))
- **Origen:** revisión S16 del docente, C3 y pregunta 1 de la sustentación (fila R01 de la [matriz de cierre](../cierre/matriz-retroalimentacion.md))

## Contexto

En el despliegue, E1 dio un p95 de **9,05 s frente a un máximo de 3 s** con 50 usuarios que buscan juegos distintos ([medición S14](../evidencias/s14-e1-medicion.md)). El docente preguntó qué produce esos 9 s y qué medición comparable probaría una mejora.

Revisando el código apareció una causa concreta: `resilient_http.get_json`, por donde pasan todas las fuentes, llamaba a `httpx.get`. Esa función crea un cliente, abre una conexión TCP, negocia TLS, hace la petición y cierra todo. Una búsqueda hace de 10 a 15 llamadas (la búsqueda de Steam, hasta 10 fichas de detalle, la tienda de PC, Xbox y la tasa de cambio), así que 50 búsquedas simultáneas negocian **cientos de saludos TLS** en un contenedor limitado a **0,5 CPU** ([`compose.lab.yaml`](../../deploy/compose.lab.yaml)). Un saludo TLS gasta CPU de forma apreciable, y con esa cuota se forma una cola.

La medición local de S14 ya lo había dejado escrito como límite (S14-R5): excluía el costo TLS de crear un cliente por llamada. Con fuentes simuladas sin TLS, el p95 local fue de 0,63 s. La diferencia con los 9,05 s del despliegue apunta a la red y a TLS, no a la lógica de la búsqueda.

## Alternativas

1. **Un `httpx.Client` compartido por proceso, con pool de conexiones.** Las conexiones con cada fuente quedan abiertas (keep-alive) y se reutilizan entre búsquedas y entre hilos. Cambia un solo módulo.
2. **Pasar los adaptadores a `httpx.AsyncClient` y la API a `async`.** También reutiliza conexiones y quita los hilos, pero reescribe todos los adaptadores, los casos de uso y sus pruebas. Eso contradice la ejecución síncrona de ADR-0008, que sigue vigente.
3. **Subir la CPU del contenedor.** El laboratorio comparte 1000 MB y una CPU limitada entre todos los equipos. Además no quita el trabajo repetido, solo lo paga más rápido.
4. **Caché más larga de las búsquedas.** No ayuda al peor caso de E1 (búsquedas distintas que no comparten caché) y mostraría precios más viejos.

## Decisión

Se adopta la **alternativa 1**.

- `resilient_http.shared_http_client()` crea un único `httpx.Client` por proceso, la primera vez que se usa y protegido con un `Lock`. `get_json` envía todo por ese cliente. `httpx.Client` se puede usar desde varios hilos: su pool (httpcore) tiene sus propios bloqueos.
- **Pool:** 200 conexiones como máximo, 40 en reposo y 30 s de vida en reposo. Se puede cambiar con `DRIFT_HTTP_MAX_CONNECTIONS`, `DRIFT_HTTP_MAX_KEEPALIVE_CONNECTIONS` y `DRIFT_HTTP_KEEPALIVE_EXPIRY_SECONDS`, sin tocar el código. El máximo es alto a propósito: con 50 búsquedas y hasta 5 hilos de detalle cada una, un tope bajo haría esperar por una conexión libre (`PoolTimeout`, que se trata como `timeout`).
- **Timeouts, reintentos, plazo total y taxonomía de errores:** iguales que antes. El timeout de cada intento se pasa en cada petición.
- **Sin cambios en el dominio ni en los puertos:** el cliente vive en infraestructura (ADR-0002).
- De paso, `get_json` se dividió en funciones pequeñas (`_attempt_timeout`, `_classify`, `_retry_delay`, `_send`). Su complejidad cognitiva era de 40 (hallazgo crítico de SonarCloud) y ahora queda por debajo de 15, con el mismo comportamiento: las pruebas de S11 y S12 pasan sin cambios.
- **Fuera de este cambio:** el inicio de sesión con Google (una llamada por inicio de sesión) y la recarga administrativa de puntajes siguen con `httpx.post` y `httpx.get`. Son poco frecuentes y no participan en E1.

## Consecuencias

**A favor**

- Una búsqueda deja de abrir de 10 a 15 conexiones nuevas: solo abre la primera con cada fuente, y las siguientes la reutilizan mientras sigue abierta.
- Menos CPU por búsqueda en el contenedor de 0,5 CPU, que es el recurso más escaso del laboratorio.
- Los reintentos, que van a la misma fuente, ya no pagan otro saludo TLS.

**En contra**

- Estado compartido en el proceso: una conexión puede quedar rota del lado de la fuente. `httpx` la descarta y abre otra, pero esa petición puede fallar como `connection` y gastar el reintento.
- Las conexiones abiertas ocupan memoria y sockets. Con 40 en reposo, la memoria es despreciable frente a los 192 MB del contenedor.
- Las pruebas de cada fuente simulaban la red parcheando `httpx.get` y `httpx.post`. `tests/conftest.py` conserva ese punto de inyección y el cliente real se prueba aparte. Una prueba nueva de una fuente que no pase por `conftest` usaría el cliente real.

## Verificación

- **Prueba de reutilización** ([`test_s17_cliente_http_compartido.py`](../../backend/tests/test_s17_cliente_http_compartido.py)), con un servidor HTTP local con keep-alive que cuenta las conexiones TCP:
  - 5 llamadas seguidas usan **1 conexión**, contra 5 con `httpx.get`, que la misma prueba muestra como contraste.
  - Un reintento tras un 503 y una consulta por POST no abren otra conexión.
  - 40 llamadas en 8 hilos usan 8 conexiones como mucho.
  - El cliente es uno solo por proceso y los límites se leen del entorno.
- **Sin regresiones:** la suite completa del backend pasa, incluidas las pruebas de reintentos (S11) y de plazo total (S12).
- **En el despliegue:** E1 se vuelve a medir con el mismo procedimiento de S14 (`scripts/s14_e1_corridas.py`) sobre el commit desplegado, identificado con `scripts/verificar_despliegue.py`. El resultado y su comparación con los 9,05 s están en la [evidencia S17](../evidencias/s17-e1-y-laboratorio.md). Ese es el criterio para revisar esta decisión.

## Cuándo revisar esta decisión

- Si la nueva medición de E1 no baja de forma clara frente a 9,05 s, la causa principal está en otro lugar: el tiempo de las fuentes bajo carga o los hilos de detalle de Steam. Entonces lo siguiente es medir con `/metrics` cuánto tarda cada fuente.
- Si se pasa la API a `async` (alternativa 2), el cliente compartido se reemplaza por un `AsyncClient` con el mismo pool.
- Si aparecen errores `connection` repetidos por conexiones viejas, se baja `DRIFT_HTTP_KEEPALIVE_EXPIRY_SECONDS`.

## Trazabilidad

- **Código:** [`resilient_http.py`](../../backend/app/infrastructure/external/resilient_http.py), funciones `shared_http_client`, `close_shared_http_client`, `http_limits_from_env` y `_send`.
- **Pruebas:** [`test_s17_cliente_http_compartido.py`](../../backend/tests/test_s17_cliente_http_compartido.py) y [`conftest.py`](../../backend/tests/conftest.py).
- **C4:** [componentes, nivel 3](../c4/componentes.md) (adaptadores externos).
- **arc42:** [§8](../arc42/arc42_8_conceptos_transversales.md) (resiliencia de las integraciones) y [§11.13](../arc42/arc42-11-riesgos-y-deuda-tecnica.md).
- **Matriz de cierre:** fila R01.
