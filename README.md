# DRIFT — Comparador Inteligente de Videojuegos

Proyecto del curso **Arquitectura de Software (AS_202620)** — Universidad Tecnológica de Bolívar.

## ¿Qué es DRIFT?

**DRIFT** es una plataforma web para apoyar la decisión de compra de videojuegos. Permite buscar un juego y comparar su precio y su descuento en Steam, otras tiendas de PC, PlayStation Store y la tienda de Xbox; ver el historial de precios; filtrar por las plataformas que tiene el usuario; registrar sus dispositivos; estimar si el juego corre en su PC, y recomendar dónde comprarlo y en qué dispositivo jugarlo.

El sistema está diseñado para incorporar nuevas fuentes externas de información sin afectar el núcleo de negocio.

- [Ficha del problema](docs/ficha_problema.md)
- [Aspectos y escenarios de calidad](docs/aspectos.md)

## Equipo de desarrollo

- Mauricio Fernández Espinosa
- Jerry Buelvas Mejía
- Luis Pérez Diaz
- Joshua Reyes Leones

## Arquitectura

DRIFT adopta una **Arquitectura Hexagonal (Ports and Adapters)**.

- El backend usa **FastAPI**.
- El frontend usa **Next.js**.
- Los casos de uso dependen de puertos del dominio, no de servicios externos concretos. Cada fuente externa es un adaptador:

| Fuente | Para qué se usa | Adaptador |
|---|---|---|
| Steam | Fuente principal: búsqueda, precio en pesos, portada y requisitos de PC | `backend/app/infrastructure/external/steam/` |
| IsThereAnyDeal | Precios de otras tiendas de PC (GOG, Epic, Humble, Fanatical y más) e historial de precios. Necesita `DRIFT_ITAD_API_KEY` | `backend/app/infrastructure/external/isthereanydeal/` |
| CheapShark | Las mismas tiendas de PC cuando no hay llave de IsThereAnyDeal; sin historial | `backend/app/infrastructure/external/cheapshark/` |
| PlayStation Store Colombia | Precio de la versión de consola | `backend/app/infrastructure/external/playstation/` |
| Tienda de Xbox Colombia | Precio de la versión de Xbox, en pesos | `backend/app/infrastructure/external/xbox/` |
| open.er-api.com | Tasa de cambio de dólares a pesos | `backend/app/infrastructure/external/exchange/` |

- Las fuentes se consultan en paralelo, cada una con un plazo de 3 segundos. Si una no responde a tiempo, la búsqueda sigue con las demás y avisa cuál faltó en `unavailable_sources`.
- Steam tiene además timeout explícito, un reintento con espera creciente y validación de sus respuestas. Si falla, se usa un catálogo local de respaldo.
- Cada fuente guarda una copia de su última respuesta a cada búsqueda. Si la fuente falla o se queda sin cuota, se responde con esa copia (hasta 72 horas) y se avisa en `cached_sources` con la fecha del dato (ADR-0015).
- `backend/tests/test_architecture.py` falla si el dominio o la aplicación importan infraestructura.

Decisiones de arquitectura vigentes:

| ADR | Decisión |
|---|---|
| [ADR-0002](docs/adr/0002-adoptar-nextjs-fastapi-arquitectura-hexagonal.md) | Next.js y FastAPI sobre arquitectura hexagonal (reemplaza a [ADR-0001](docs/adr/0001-adoptar-arquitectura-hexagonal.md)) |
| [ADR-0003](docs/adr/0003-reajuste-contextos-dominio.md) | Contextos y responsabilidades del dominio |
| [ADR-0004](docs/adr/0004-estrategia-de-integracion.md) | Estrategia de integración con fuentes externas (la persistencia y la actualización asíncrona las sustituye ADR-0008) |
| [ADR-0005](docs/adr/0005-estrategia-despliegue.md) | Estrategia de despliegue |
| [ADR-0006](docs/adr/0006-despliegue-serverless-api-busqueda.md) | Despliegue serverless para la API de búsqueda |
| [ADR-0007](docs/adr/0007-evaluacion-incorporacion-componente-generativo.md) | No incorporar un componente generativo |
| [ADR-0008](docs/adr/0008-persistencia-ejecucion-y-degradacion-de-fuentes.md) | Ejecución síncrona y degradación controlada de fuentes (la persistencia la cambia ADR-0014; el catálogo de respaldo, ADR-0027) |
| [ADR-0009](docs/adr/0009-decision-extraccion-integracion-steam.md) | Mantener la integración con Steam dentro del backend, con resiliencia en el adaptador |
| [ADR-0010](docs/adr/0010-costo-de-reversion-de-las-decisiones-de-datos.md) | Costo de reversión de las decisiones de datos; mantener el modelo público del juego como decisión de alto costo de cambio |
| [ADR-0011](docs/adr/0011-autenticacion-operaciones-administrativas.md) | Token de servicio para la sincronización del catálogo y `/metrics`; registro de las operaciones administrativas |
| [ADR-0012](docs/adr/0012-limitacion-de-tasa-en-la-api.md) | Límite de tasa por cliente en búsqueda y compatibilidad; CORS acotado |
| [ADR-0013](docs/adr/0013-plazo-total-en-la-busqueda-de-steam.md) | Plazo total por búsqueda en Steam; correcciones a ADR-0009 y ADR-0010 |
| [ADR-0014](docs/adr/0014-postgresql-como-persistencia.md) | PostgreSQL como persistencia; reemplaza la persistencia en memoria de ADR-0008 |
| [ADR-0018](docs/adr/0018-puntajes-de-hardware-en-la-base-de-datos.md) | Puntajes de gráficas y procesadores en PostgreSQL, con la copia JSON como respaldo |
| [ADR-0017](docs/adr/0017-inicio-de-sesion-con-google-y-dispositivos.md) | Inicio de sesión con Google y registro de dispositivos; CORS con credenciales |
| [ADR-0016](docs/adr/0016-isthereanydeal-e-historial-de-precios.md) | IsThereAnyDeal para las tiendas de PC y el historial de precios, con control de cuota |
| [ADR-0015](docs/adr/0015-copia-de-respaldo-de-las-fuentes.md) | Copia de respaldo de cada fuente: si una falla, se responde con su último precio guardado y se avisa |
| [ADR-0019](docs/adr/0019-recomendacion-de-compra.md) | Recomendar la opción de compra con una regla explicable |
| [ADR-0020](docs/adr/0020-juegos-favoritos.md) | Juegos favoritos de quien inicia sesión |
| [ADR-0021](docs/adr/0021-alertas-de-precio.md) | Alertas de precio de los favoritos, revisadas al entrar |
| [ADR-0022](docs/adr/0022-desplegar-solo-en-el-laboratorio.md) | Desplegar solo en el servidor del laboratorio |
| [ADR-0024](docs/adr/0024-precios-de-colombia-y-de-referencia.md) | Separar los precios de Colombia de los precios de referencia |
| [ADR-0025](docs/adr/0025-pagina-de-cada-juego.md) | Página propia para cada juego con la ficha y los tráilers de Steam |
| [ADR-0026](docs/adr/0026-cliente-http-compartido-para-las-fuentes.md) | Un cliente HTTP compartido reutiliza las conexiones con las fuentes externas (E1) |
| [ADR-0027](docs/adr/0027-catalogo-local-sin-precios.md) | Si Steam falla sin copia, el catálogo local aporta el juego, no precios |

ADR-0013 a ADR-0022 se ratifican con [ADR-0023](docs/adr/0023-ratificar-decisiones-de-noviembre.md); [ADR-0024](docs/adr/0024-precios-de-colombia-y-de-referencia.md) separa los precios de Colombia de los de referencia. Índice completo y evolución en [arc42 §9](docs/arc42/arc42_9_Decisiones_Arquitectonicas.md).

## Organización del proyecto

Resumen de carpetas (el detalle por componente está en el [C4 nivel 3](docs/c4/componentes.md)):

```text
AS_202620_Drift/
├── backend/                      API FastAPI (Python 3.12)
│   ├── app/
│   │   ├── domain/               model/, ports/ (15 puertos), services/
│   │   ├── application/usecases/ casos de uso: búsqueda, compatibilidad, recomendación,
│   │   │                         historial, portada y Explorar, cuentas, alertas, sincronizaciones
│   │   ├── infrastructure/
│   │   │   ├── api/              rutas de cuentas y seguridad (límite de tasa, token)
│   │   │   ├── external/         adaptadores: steam/, isthereanydeal/, cheapshark/,
│   │   │   │                     playstation/, xbox/, google/, exchange/, resilient_http.py
│   │   │   └── persistence/      composición de fuentes, copia de respaldo, PostgreSQL y memoria
│   │   └── main.py               rutas de juegos y raíz de composición
│   ├── tests/                    pytest: unitarias, arquitectura, seguridad, PostgreSQL, contrato
│   ├── Dockerfile
│   ├── requirements.txt          versiones fijas (las instala el CI)
│   └── requirements.lock         mismas versiones con hashes (las instala la imagen)
├── frontend/                     Next.js 16
│   ├── app/                      páginas: /, /explorar, /explorar/[genero], /juego/[id]
│   ├── domain/  application/     modelo, casos de uso y puertos
│   ├── infrastructure/           http/ (adaptadores de la API) y storage/ (localStorage)
│   └── ui/components/            interfaz y raíz de composición
├── deploy/
│   ├── compose.lab.yaml          web, api y postgres en el laboratorio (Dokploy)
│   └── .env.example
├── docs/
│   ├── arc42/  c4/  adr/         arquitectura (arc42 1–12, C4 niveles 1–3, ADR 0001–0024)
│   ├── api/                      contratos OpenAPI y AsyncAPI
│   ├── seguridad/                modelo de amenazas y privacidad
│   ├── evidencias/               mediciones, experimentos y validaciones
│   ├── aspectos.md  escenarios.md  matriz.md  ia.md
├── scripts/                      arranque local, k6, experimentos, verificar_despliegue.py y validar_docs.py
├── .github/
│   ├── dependabot.yml
│   └── workflows/ci.yml
├── sonar-project.properties
├── correcciones.md
└── README.md
```

## Recreación del entorno

Para ejecutar DRIFT desde un equipo nuevo, siga los siguientes pasos.

### 1. Clonar el repositorio

Desde una terminal:

```bash
git clone https://github.com/ISCOUTB/AS_202620_Drift.git
cd AS_202620_Drift
```

### 2. Verificar los requisitos

El proyecto requiere:

- Python 3.12 o superior.
- Node.js 22 o superior.
- npm.
- Git.

Para comprobar las versiones instaladas:

```bash
python --version
node --version
npm --version
git --version
```

Para las pruebas de rendimiento se requiere adicionalmente [k6](https://grafana.com/docs/k6/latest/).

### 3. Instalar las dependencias del backend

Desde la raíz del proyecto:

```bash
python -m pip install -r backend/requirements.txt
```

Esto instala las dependencias necesarias para ejecutar la API y las pruebas del backend.

### 4. Instalar las dependencias del frontend

Desde la raíz del proyecto:

```bash
cd frontend
npm install
cd ..
```

Esto instala las dependencias definidas por el frontend.

### 5. Ejecutar DRIFT

Desde la raíz del proyecto:

```bash
python scripts/start.py
```

El script inicia automáticamente los dos componentes principales:

- Frontend: `http://localhost:3000`
- Backend: `http://localhost:8000`

La documentación interactiva de la API queda disponible en:

`http://localhost:8000/docs`

### 6. Verificar el funcionamiento

Con el proyecto en ejecución:

1. Abrir `http://localhost:3000` para acceder al frontend.
2. Verificar que la aplicación permita realizar una búsqueda de videojuegos.
3. Abrir `http://localhost:8000/docs` para comprobar que la API está disponible.
4. Si se desea validar automáticamente el backend, abrir otra terminal y ejecutar lo siguiente. Con el proyecto en marcha corren también las pruebas de contrato, que necesitan la API en el puerto 8000:

```bash
cd backend
python -m pytest tests -q
```

### 7. Detener el entorno

Para detener el frontend y el backend, regresar a la terminal donde se ejecutó:

```bash
python scripts/start.py
```

y presionar:

```text
Ctrl + C
```

## Pruebas y validación

### Pruebas del backend

Desde la carpeta `backend`:

```bash
python -m pytest tests -q
```

La suite incluye la búsqueda, la degradación de fuentes, la copia de respaldo de cada fuente (`test_copia_de_respaldo.py`), la resiliencia de Steam (no responde, responde tarde, responde dos veces, 429, 5xx y respuestas inválidas), la compatibilidad de PC, los controles de seguridad de la API (token administrativo, límite de tasa, CORS y registro, en `test_s13_seguridad_api.py`) y la regla de dependencias de la arquitectura. Ninguna de estas pruebas sale a internet.

Las pruebas de contrato (`tests/test_contract.py`) comparan la API con [`docs/api/drift/openapi.yaml`](docs/api/drift/openapi.yaml) y necesitan la API de DRIFT encendida en `http://localhost:8000`. Sin ella fallan por conexión, no por un error del código. Si otro servicio ocupa ese puerto, se prueban contra él y fallan: compruebe antes que `http://localhost:8000/health` responde con la huella de DRIFT. Para correr solo el resto:

```bash
python -m pytest tests -q --ignore=tests/test_contract.py
```

Las pruebas del adaptador de PostgreSQL (`tests/test_postgres_snapshot_store.py`) necesitan una base de datos que se pueda vaciar, indicada en `DRIFT_TEST_DATABASE_URL`. Sin esa variable se omiten; el CI las corre con un PostgreSQL de servicio.

Última validación local (29 de noviembre de 2026, cierre S17, Python 3.12 con las versiones de `requirements.txt`): **502 pruebas aprobadas y 20 omitidas** sin base de datos (las omitidas necesitan `DRIFT_TEST_DATABASE_URL` y corren en CI). Contrato con schemathesis, con token y sin límite de tasa como en el CI: **29 de 29 operaciones, 1.132 casos y 0 fallos** en unos 45 s. Para correrlo en local:

```bash
DRIFT_ADMIN_TOKEN=solo-para-ci-contrato DRIFT_RATE_LIMIT_PER_MINUTE=0 python -m uvicorn app.main:app --port 8000
schemathesis --config-file docs/api/drift/schemathesis.toml run docs/api/drift/openapi.yaml --url http://127.0.0.1:8000 --header "Authorization: Bearer solo-para-ci-contrato" --max-examples 5 --seed 42
```

### Experimento E6 (degradación de una fuente)

Reproduce la comparación antes/después con un upstream simulado (no usa servicios reales). Requiere k6. Desde la raíz del proyecto:

```bash
python scripts/e6_corrida.py backend despues-1
python scripts/resumen_e6.py
```

Procedimiento completo, versión "antes" y resultados medidos en [docs/evidencias/e6-degradacion-bajo-carga.md](docs/evidencias/e6-degradacion-bajo-carga.md).

### Compilación del frontend

Desde la carpeta `frontend`:

```bash
npm run build
```

Última validación local: compilación de producción aprobada.

### Pruebas de rendimiento

El escenario E1 pide p95 ≤ 3 s con 50 usuarios concurrentes en `GET /games/search`. Resultados de S14, sin cambiar el umbral. En S17 se corrigió la causa probable del resultado en el despliegue, una conexión TLS nueva por llamada ([ADR-0026](docs/adr/0026-cliente-http-compartido-para-las-fuentes.md)); la nueva medición está en la [evidencia S17](docs/evidencias/s17-e1-y-laboratorio.md).

| Entorno | Búsquedas | p95 (mediana de las corridas) | Estado |
|---|---|---:|---|
| Despliegue del laboratorio, S17 (`8a8e44f`, 29/11) | distintas | 4,58 s | **No cumple** (peor corrida 5,71 s; en S14 era 9,05 s) |
| Despliegue del laboratorio, S17 (`8a8e44f`, 29/11) | la misma | 0,38 s | Cumple en 3 de 3 corridas |
| Despliegue del laboratorio | distintas | 9,05 s | **No cumple** |
| Despliegue del laboratorio | la misma | 2,40 s | Cumple en 2 de 3 corridas |
| Local, fuentes simuladas | distintas | 0,63 s | Cumple; no describe el despliegue |

Detalle en [medición en el despliegue](docs/evidencias/s14-e1-medicion.md), [medición local](docs/evidencias/s14-medicion-e1.md) y [arc42 §10.3](docs/arc42/arc42_10_Requisitos_Calidad.md). La cifra de 1,24 s de la [línea base de septiembre](docs/evidencias/e1-linea-base.md) es histórica: se midió con otra versión, una sola consulta repetida y en local.

Para repetir la medición en el despliegue (requiere k6; tarda unos 30 minutos por las esperas entre corridas):

```bash
python scripts/s14_e1_corridas.py docs/evidencias/<carpeta-nueva>
```

Sin argumento, el script escribe en `docs/evidencias/s14-resultados/` y sobrescribe la evidencia de S14: indique siempre una carpeta nueva.

La evidencia completa de este y demás escenarios se encuentra en [docs/evidencias/](docs/evidencias/).

## Integración continua y calidad

El workflow de GitHub Actions se encuentra en [`.github/workflows/ci.yml`](.github/workflows/ci.yml).

El pipeline ejecuta:

1. Pruebas automatizadas del backend, incluidas las de contrato con la API levantada.
2. Smoke test entre frontend y API, con la compilación del frontend.
3. Análisis de SonarQube Cloud con el reporte de cobertura del backend.
4. Análisis de dependencias: `pip-audit` sobre `backend/requirements.lock` y `npm audit` sobre las dependencias de producción del frontend. Falla ante cualquier vulnerabilidad conocida del backend y ante las altas o críticas del frontend.
5. Validación de la documentación ([`scripts/validar_docs.py`](scripts/validar_docs.py)): enlaces relativos y anclas de todos los Markdown, convención de nombres y estados de los ADR, regla de dependencias del frontend y render de todos los diagramas Mermaid con `mermaid-cli`.

El pipeline corre en cada push a `master` y en cada pull request hacia `master`. El análisis espera el veredicto del Quality Gate y el job falla si no pasa, así que un cambio con hallazgos no se integra. La configuración está en [`sonar-project.properties`](sonar-project.properties) y usa el secreto de GitHub `SONAR_TOKEN`.

Los jobs de Python instalan desde `backend/requirements.txt`, que fija las mismas versiones que `backend/requirements.lock`, así que el CI prueba lo que se despliega. La imagen Docker instala `backend/requirements.lock`, con hashes verificados.

[Dependabot](.github/dependabot.yml) revisa cada semana las dependencias del backend, del frontend y de las acciones de GitHub, y abre un PR por grupo. Dependabot solo edita `requirements.txt`: antes de integrar uno de sus PR hay que regenerar `requirements.lock` con `pip-compile --generate-hashes` (instrucciones en la cabecera del archivo). La revisión de cada PR queda registrada en el [análisis de dependencias](docs/evidencias/s13-analisis-dependencias.md). Sus PR fallan en SonarQube mientras `SONAR_TOKEN` no esté también en los secretos de Dependabot.

## Seguridad y privacidad

- **Modelo de amenazas:** STRIDE sobre los contenedores del C4, con 11 amenazas priorizadas por probabilidad e impacto, cada una con su dueño y su estado ([modelo de amenazas](docs/seguridad/modelo-amenazas.md)).
- **Controles de la API:** token de servicio para las operaciones administrativas (ADR-0011), límite de tasa por cliente y CORS acotado (ADR-0012). Arquitectura de seguridad en [arc42 §8.16](docs/arc42/arc42_8_conceptos_transversales.md); amenazas aceptadas en [arc42 §11.9](docs/arc42/arc42-11-riesgos-y-deuda-tecnica.md).
- **Privacidad:** se puede usar sin registrarse. DRIFT trata la IP del visitante y, en los registros de acceso, sus búsquedas. Quien inicia sesión con Google deja además su nombre, su correo, su foto, los dispositivos que registre y los juegos que guarde en favoritos, y puede borrarlo todo desde «Mi cuenta» (ADR-0017). Sin sesión, el perfil del PC se queda en el navegador. Detalle y base del tratamiento (Ley 1581 de 2012) en [privacidad](docs/seguridad/privacidad.md); el aviso está en el pie de la página.
- **Secretos:** ninguno se versiona. `DRIFT_ADMIN_TOKEN` y las URL de benchmarks viven en Dokploy; `DRIFT_DB_PASSWORD`, `DRIFT_ITAD_API_KEY` y `DRIFT_GOOGLE_CLIENT_SECRET`, en Dokploy; `SONAR_TOKEN`, en los secretos de GitHub.

## Despliegue

| Entorno | Qué publica | Dirección | Cómo se despliega |
|---|---|---|---|
| Servidor del laboratorio (Dokploy) | Frontend, backend y PostgreSQL | https://drift.iscoutb.dev | Docker Compose con [`deploy/compose.lab.yaml`](deploy/compose.lab.yaml), automático en cada push a `master` |

El laboratorio es el único entorno desplegado: el 13 de noviembre de 2026 se retiraron Azure y Vercel ([ADR-0022](docs/adr/0022-desplegar-solo-en-el-laboratorio.md)). GitHub Actions prueba y analiza el código, pero no despliega.

Para probar en local la misma composición del laboratorio (requiere Docker):

```bash
docker compose -p drift --env-file deploy/.env -f deploy/compose.lab.yaml up -d --build
```

Detalle de la infraestructura en [arc42 §7](docs/arc42/arc42_7_vista_despliegue.md) y en [ADR-0005](docs/adr/0005-estrategia-despliegue.md).

## Configuración

Todas las variables son opcionales, salvo `DRIFT_DB_PASSWORD` para levantar el compose del laboratorio: sin las demás el sistema arranca con los valores por defecto. La plantilla está en [`deploy/.env.example`](deploy/.env.example); la copia con valores reales, `deploy/.env`, no se versiona.

| Variable | Por defecto | Para qué sirve |
|---|---|---|
| `CORS_ALLOWED_ORIGINS` | `http://localhost:3000` | Orígenes que pueden llamar a la API |
| `NEXT_PUBLIC_DRIFT_API_URL` | `http://localhost:8000` | Dirección de la API que usa el frontend |
| `USD_TO_COP_RATE` | `3250` | Tasa de respaldo si la API de tasa de cambio no responde |
| `DRIFT_SOURCE_TIMEOUT_SECONDS` | `3` | Plazo de cada fuente secundaria en la búsqueda (ADR-0008) |
| `DRIFT_STEAM_TIMEOUT_SECONDS` | `3.0` | Timeout de cada llamada a Steam (ADR-0009) |
| `DRIFT_STEAM_MAX_ATTEMPTS` | `2` | Intentos totales con Steam: una llamada y un reintento |
| `DRIFT_STEAM_BACKOFF_BASE_SECONDS` | `0.25` | Espera base antes de reintentar |
| `DRIFT_STEAM_BACKOFF_MAX_SECONDS` | `2.0` | Espera máxima antes de reintentar |
| `DRIFT_STEAM_MAX_RETRY_AFTER_SECONDS` | `2.0` | Máximo que se respeta del `Retry-After` de Steam |
| `DRIFT_STEAM_DETAILS_TIMEOUT_SECONDS` | `3.0` | Timeout de la ficha del juego (sinopsis y tráilers) en Steam; una sola llamada, con caché de una hora (ADR-0025) |
| `DRIFT_STEAM_TOTAL_DEADLINE_SECONDS` | `4.0` | Plazo total de una búsqueda en Steam, reintentos incluidos (ADR-0013) |
| `DRIFT_CHEAPSHARK_TIMEOUT_SECONDS`, `DRIFT_XBOX_TIMEOUT_SECONDS`, `DRIFT_EXCHANGE_TIMEOUT_SECONDS` | `3.0` | Timeout de cada llamada a CheapShark, a la tienda de Xbox y a la API de tasa de cambio |
| `DRIFT_CHEAPSHARK_TOTAL_DEADLINE_SECONDS`, `DRIFT_XBOX_TOTAL_DEADLINE_SECONDS` | `3.0` | Plazo total por búsqueda en CheapShark y en Xbox |
| `DRIFT_ADMIN_TOKEN` | vacía | **Secreta.** Token para `POST /games/sync/playstation`, `POST /hardware/benchmarks/sync` y `/metrics` (`Authorization: Bearer …`). Vacía = esas operaciones quedan deshabilitadas (ADR-0011) |
| `DRIFT_RATE_LIMIT_PER_MINUTE` | `60` | Peticiones por minuto y por cliente en las rutas que salen a fuentes externas: búsqueda, Explorar, ficha del juego, historial, compatibilidad, recomendación, regreso de Google y alertas de favoritos; `0` lo desactiva (ADR-0012) |
| `DRIFT_TRUST_FORWARDED_FOR` | `false` | Usa la última IP de `X-Forwarded-For` para el límite; solo detrás de un proxy de confianza (Traefik) |
| `DRIFT_DB_PASSWORD` | sin valor | **Secreta.** Contraseña de PostgreSQL en el compose del laboratorio. Obligatoria allí; debe ser segura para una URL (ADR-0014) |
| `DRIFT_DATABASE_URL` | vacía | **Secreta.** Conexión a PostgreSQL. El compose la arma solo. Vacía = las copias de respaldo viven en memoria |
| `DRIFT_GOOGLE_CLIENT_ID` y `DRIFT_GOOGLE_CLIENT_SECRET` | vacías | Cliente OAuth de Google; el secreto es **secreto**. Vacías = sin inicio de sesión (ADR-0017) |
| `DRIFT_GOOGLE_REDIRECT_URI` | `http://localhost:8000/auth/google/callback` | Dirección a la que Google devuelve a la persona. Debe coincidir con una URI autorizada del cliente |
| `DRIFT_FRONTEND_URL` | el primer origen de `CORS_ALLOWED_ORIGINS` | Página a la que se vuelve después de iniciar sesión |
| `DRIFT_ITAD_API_KEY` | vacía | **Secreta.** Llave de IsThereAnyDeal. Vacía = las tiendas de PC salen de CheapShark y el historial queda deshabilitado (ADR-0016) |
| `DRIFT_ITAD_QUOTA_LIMIT` | `900` | Llamadas a IsThereAnyDeal permitidas cada 5 minutos antes de responder con la copia de respaldo |
| `DRIFT_CACHE_FRESH_SECONDS` | `900` | Una copia más nueva se usa sin llamar a la fuente (ADR-0015) |
| `DRIFT_CACHE_STALE_SECONDS` | `259200` | Una copia más vieja ya no se muestra cuando la fuente falla (72 horas) |
| `DRIFT_GPU_BENCHMARKS_URL` y `DRIFT_CPU_BENCHMARKS_URL` | vacías | Direcciones privadas de los puntajes de benchmarks. Con base de datos se usan para llenarla la primera vez y al sincronizar; después los puntajes se leen de PostgreSQL (ADR-0018). Sin ellas ni archivo local, la compatibilidad compara por niveles. Son secretas y no se escriben en el repositorio |

## Observabilidad

| Ruta | Qué muestra |
|---|---|
| `/health` | Estado de la API y huella del código desplegado. `python scripts/verificar_despliegue.py` la traduce al commit de `master` |
| `POST /hardware/benchmarks/sync` | Requiere `Authorization: Bearer <DRIFT_ADMIN_TOKEN>`. Vuelve a cargar los puntajes de gráficas y procesadores desde su copia privada (ADR-0018) |
| `/metrics` | Requiere `Authorization: Bearer <DRIFT_ADMIN_TOKEN>`. Latencia de búsqueda (promedio y p95 de las últimas 100), búsquedas con una fuente no disponible y búsquedas respondidas con una copia de respaldo, por fuente, el uso de la cuota de IsThereAnyDeal y si el almacén de copias está degradado por PostgreSQL caído (`snapshot_store`) |

En el laboratorio van con el prefijo `/api`, por ejemplo https://drift.iscoutb.dev/api/metrics. Las métricas viven en memoria y se reinician con cada despliegue. Cada búsqueda deja además una línea de log en JSON.

## Documentación

| Documento | Contenido |
|---|---|
| [Aspectos de calidad](docs/aspectos.md) | Trazabilidad de E1 a E6, implementación y evidencias. |
| [Escenarios de calidad](docs/escenarios.md) | Escenarios medibles para rendimiento, mantenibilidad, usabilidad, compatibilidad y disponibilidad. |
| [Matriz arquitectónica](docs/matriz.md) | Comparación entre arquitectura en capas, hexagonal y monolito modular. |
| [C4: contexto](docs/c4/contexto.md) | Diagrama de contexto del sistema. |
| [C4: contenedores](docs/c4/contenedores.md) | Diagrama de contenedores de DRIFT. |
| [C4: componentes](docs/c4/componentes.md) | Diagrama de componentes de DRIFT. |
| [arc42](docs/arc42/) | Documentación de arquitectura basada en arc42. |
| [Uso de IA](docs/ia.md) | Registro y criterios de uso de herramientas de IA. |
| [Evidencias](docs/evidencias/) | Resultados de pruebas E1, E3, E4 y E6, y el análisis de dependencias de S13. |
| [Modelo de amenazas](docs/seguridad/modelo-amenazas.md) | STRIDE sobre el C4, con prioridad, mitigación, dueño y estado. |
| [Privacidad](docs/seguridad/privacidad.md) | Datos personales que trata DRIFT y con qué base. |
| [Contextos delimitados y propiedad de los datos](docs/contextos_delimitados_propiedad_datos.md) | Lenguaje ubicuo, mapa de contextos delimitados y propiedad de datos. |
| [Correcciones](correcciones.md) | Trazabilidad entre el feedback y las correcciones realizadas. |
| [Cierre S17](docs/cierre/README.md) | Los ocho elementos del cierre: [matriz de retroalimentación](docs/cierre/matriz-retroalimentacion.md), [retrospectiva](docs/cierre/retrospectiva.md) y estado del pipeline. |

## Alcance actual

DRIFT busca juegos en Steam, compara su precio con el de otras tiendas de PC, con PlayStation Store y con la tienda de Xbox, muestra el descuento que anuncia cada tienda y abre su página de compra en una pestaña nueva. Cada juego tiene su propia página (`/juego/<id>`), como en la tienda: arriba sus tráilers y capturas de Steam con la sinopsis, el desarrollador y los géneros; al bajar, las tiendas con sus precios, el historial y la compatibilidad con tu PC (ADR-0025). Los tráilers se descargan directamente de Steam, no a través de DRIFT. En un juego de PC se ve cómo se movió su mejor precio en los últimos 12 meses. Al abrir un juego recomienda dónde comprarlo y en cuál dispositivo jugarlo: la opción más barata entre los dispositivos del usuario, salvo que otra dé mejor experiencia por hasta 10 % más, y sin contar los PC que no alcanzan los requisitos mínimos (ADR-0019). Quien inicia sesión con Google puede registrar sus dispositivos (varios PC y consolas) y usarlos desde cualquier navegador, y guardar juegos en favoritos con un precio objetivo. Al entrar, DRIFT revisa el precio de hoy de sus favoritos en las tiendas de PC y avisa en la página cuáles llegaron a ese precio o bajaron 5 % o más (ADR-0020 y ADR-0021; no envía correos y no revisa los juegos que solo están en consola). La portada muestra los juegos más vendidos del momento en Steam, generales y por categoría; la página «Explorar» los recorre por género (más vendidos, en oferta y gratis), y la pestaña «Tiendas» lista todas las tiendas conectadas con su enlace. El usuario puede elegir las plataformas que tiene (PC, PlayStation, Xbox) y ver solo esas tiendas; la elección se recuerda en su navegador. Los juegos que solo existen en una tienda de consola también aparecen. Una fuente nueva se integra con un adaptador que cumpla el puerto `GameRepository`, sin tocar el dominio.

La compatibilidad de PC usa los requisitos reales de cada juego en Steam y el equipo que el usuario guarda en su navegador. Compara memoria, procesador, tarjeta gráfica y espacio libre; la gráfica y el procesador se comparan por benchmark cuando hay datos y por niveles cuando no.

### Estado frente a la ficha del problema

Revisión del 23 de noviembre de 2026 contra el código, punto por punto de la [propuesta de solución](docs/ficha_problema.md#propuesta-de-solución):

| La ficha pide | Estado en el código | Qué falta o queda parcial |
|---|---|---|
| Comparar precios y descuentos entre plataformas | Cumplido: Steam, IsThereAnyDeal o CheapShark (Epic, GOG, Humble y más), PlayStation y Xbox, con descuento por tienda | Las tiendas de PC distintas de Steam dan precio de Estados Unidos, solo de referencia (ADR-0024) |
| Consultar el historial de precios | Parcial | Solo tiendas de PC y solo con `DRIFT_ITAD_API_KEY`; sin historial de PlayStation ni de Xbox |
| Filtrar según las plataformas disponibles | Cumplido: PC, PlayStation y Xbox, guardado en el navegador | — |
| Registrar los dispositivos del usuario | Cumplido con sesión de Google (varios PC y consolas) | Sin sesión solo se guarda un perfil de PC en el navegador |
| Estimar el rendimiento en PC | Parcial: memoria, procesador, gráfica y espacio contra los requisitos de Steam | Da niveles (compatible, con limitaciones, no compatible), no FPS ni calidad gráfica; no aplica a juegos sin identificador de Steam |
| Recomendar la opción más conveniente | Cumplido: precio + compatibilidad + experiencia por dispositivo (ADR-0019) | Las consolas no se evalúan: se asume que el juego de su tienda corre en ellas |
| Tensión mantenibilidad vs. rendimiento | Arquitectura hexagonal con prueba de dependencias | E1 no cumplía en el despliegue (S14): p95 de 9,05 s con búsquedas distintas frente a 3 s. Su causa probable se corrigió en S17 (ADR-0026) y la medición se repite en la [evidencia S17](docs/evidencias/s17-e1-y-laboratorio.md) |
| Tensión disponibilidad vs. actualización | Copia de respaldo por fuente: 15 min sin aviso, 72 h con aviso (ADR-0015) | — |

Limitaciones conocidas:

- **Historial de precios:** cubre 12 meses y solo las tiendas de PC. Steam entra con precios de Colombia, calculados con su precio normal de hoy y el descuento de cada fecha; si ese precio normal cambió en el periodo, los valores antiguos quedan desviados. Las demás tiendas son precios de Estados Unidos convertidos a pesos con la tasa de hoy. No hay historial de consolas (ADR-0016).
- **Precios de IsThereAnyDeal y de CheapShark:** son los de Estados Unidos, convertidos a pesos. Algunas tiendas cobran otro precio en Colombia y otras no venden el juego en Colombia, así que se muestran como **referencia** y no ganan «Más barato» frente a un precio de Colombia ([ADR-0024](docs/adr/0024-precios-de-colombia-y-de-referencia.md)). Los precios de Steam y Xbox son los de Colombia, y los de PlayStation coinciden con su tienda, aunque esta cobra en dólares.
- **Persistencia:** las copias de respaldo de las fuentes se guardan en PostgreSQL en el laboratorio (ADR-0014). El catálogo de PlayStation, las cachés de 60 s y las métricas siguen en memoria y se pierden al reiniciar. Sin `DRIFT_DATABASE_URL` (desarrollo local, CI) las copias viven en memoria.
- **Copia de respaldo:** un precio puede tener hasta 15 minutos sin aviso y hasta 72 horas con aviso. Un juego que nadie ha buscado no tiene copia: si su fuente cae, se muestra como no disponible (ADR-0015).
- **Tienda de Xbox:** se consulta con los endpoints que usa la propia tienda web de Microsoft, que no tienen contrato publicado ni soporte oficial y pueden cambiar sin aviso. Se consultan a la vez sus dos buscadores, porque el de sugerencias devuelve pocos resultados y a veces solo complementos, y el de búsqueda completa rellena con juegos que no tienen que ver. No informa cuándo termina una oferta. Un juego que se vende a la vez para Xbox y para PC queda solo como Xbox.
- **Ofertas de PlayStation:** el precio de oferta se lee del campo `rewards` de la tienda. No se pudo comprobar con datos reales porque el 12 de noviembre de 2026 ninguno de los juegos consultados estaba en oferta.
- **Compatibilidad:** solo se estima para juegos con identificador de Steam. Un juego que solo aparece en una tienda de consola, o en otra tienda de PC sin equivalente en Steam, no tiene estimación.
- **Pruebas del frontend:** no hay pruebas automatizadas del frontend.
- **Cuentas:** el inicio de sesión solo funciona donde la página y la API están en el mismo sitio (el laboratorio y `localhost`). El inicio de sesión con una cuenta real de Google funcionó en `localhost` y en el laboratorio (29/11, [evidencia S17](docs/evidencias/s17-e1-y-laboratorio.md) §4). No hay copias de seguridad de las cuentas (ADR-0017).
- **Seguridad:** hay usuarios pero no roles; el token administrativo es un único secreto del equipo, y el límite de tasa cuenta por proceso.
- **Riesgos y deuda técnica:** el resto, con los modos de fallo de Steam, está en [arc42 §11](docs/arc42/arc42-11-riesgos-y-deuda-tecnica.md).
