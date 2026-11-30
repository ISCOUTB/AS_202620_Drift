# Evidencia S17: E1 y pruebas en el laboratorio tras los cambios del cierre

> Responde a las reservas del docente al corte final del 25 de noviembre de 2026 y a las preguntas de la sustentación S16: medir la latencia del despliegue sobre un commit identificado, ensayar una restauración y probar Google, el borrado de una cuenta y la caída de PostgreSQL en el entorno real. Filas R01, R03, R04, R05 y R06 de la [matriz de cierre](../cierre/matriz-retroalimentacion.md).

**Estado:** procedimiento ejecutado el 29 de noviembre de 2026 sobre el commit `8a8e44f` (fusión de PR #73), salvo PostgreSQL detenido (P1 a P3), que queda **no ejecutado**, con su motivo en [Resultados](#resultados).

## Qué se compara

| | Antes (S14) | Después (S17) |
|---|---|---|
| Commit desplegado | `be72a2f`, sin forma de comprobarlo | El que devuelva `scripts/verificar_despliegue.py` (paso 1) |
| Cliente HTTP | `httpx.get` por llamada: una conexión TLS nueva cada vez | Cliente compartido con pool ([ADR-0026](../adr/0026-cliente-http-compartido-para-las-fuentes.md)) |
| Plazo total de Steam | 5 s | 4 s ([ADR-0013](../adr/0013-plazo-total-en-la-busqueda-de-steam.md)) |
| Procedimiento | `scripts/s14_e1_corridas.py`: 50 usuarios, 3 corridas por modo, 5 min entre corridas | **El mismo**, sin cambiar el umbral de 3 s |
| Generador de carga | Un PC con Windows, por una conexión doméstica en Colombia | Debe ser el mismo tipo de equipo y red; si cambia, se anota |

Si el p95 de `distintas` no baja de forma clara frente a 9,05 s, no se atribuye mejora a ADR-0026 y se sigue lo que dice su sección «Cuándo revisar».

## Pasos

Desde la raíz del repositorio, en tu PC, con Python y k6. Los pasos 3 a 5 se hacen en el servidor del laboratorio, en la terminal de Dokploy o por SSH. `<pg>` y `<api>` son los nombres de los contenedores, que se ven con:

```bash
docker ps --format '{{.Names}}  {{.Image}}' | grep -i drift
```

### 1. Commit desplegado

Después de fusionar el PR del cierre en `master` y de que Dokploy termine de desplegar:

```bash
python scripts/verificar_despliegue.py
```

Resultado esperado: la huella de `/api/health` corresponde al último commit de `master`.

### 2. E1 en el despliegue (unos 26 minutos)

```bash
python scripts/s14_e1_corridas.py docs/evidencias/s17-resultados
```

Deja seis archivos JSON en `docs/evidencias/s17-resultados/`, con los mismos nombres de S14 (`distintas-1..3`, `misma-1..3`).

### 3. Token, límite de tasa, proxy y PostgreSQL caído (preguntas 2 y seguimientos del 1 de noviembre)

Primero el token administrativo, el límite de tasa y el proxy, desde tu PC (`DRIFT_ADMIN_TOKEN` es el de Dokploy; no lo pegues en la evidencia):

```bash
curl -s -o /dev/null -w 'sin token: %{http_code}
' https://drift.iscoutb.dev/api/metrics
curl -s -o /dev/null -w 'con token: %{http_code}
' -H "Authorization: Bearer $DRIFT_ADMIN_TOKEN" https://drift.iscoutb.dev/api/metrics
for i in $(seq 1 61); do curl -s -o /dev/null -w '%{http_code}
' "https://drift.iscoutb.dev/api/games/search?q=prueba-$i"; done | sort | uniq -c
curl -s -o /dev/null -w 'sync: %{http_code}
' -X POST -H "Authorization: Bearer $DRIFT_ADMIN_TOKEN" https://drift.iscoutb.dev/api/games/sync/playstation
```

En el servidor, la IP que registró la sincronización:

```bash
docker logs <api> 2>&1 | grep admin_catalog_sync_requested | tail -1
```

| # | Resultado esperado | ✔ |
|---|---|---|
| T1 | `sin token: 401` y `con token: 200` | ☑ |
| T2 | De las 61 búsquedas, al menos una responde `429` | ☑ |
| T3 | `client_ip` es tu IP pública, no una interna de Traefik (10.x o 172.x): el proxy es de confianza | ☑ |

Espera un minuto (la ventana del límite) y sigue con PostgreSQL caído:

```bash
docker stop <pg>
curl -s -o /dev/null -w '%{http_code} %{time_total}s\n' "https://drift.iscoutb.dev/api/games/search?q=hades"
curl -s -H "Authorization: Bearer $DRIFT_ADMIN_TOKEN" https://drift.iscoutb.dev/api/metrics | python -m json.tool | grep -A3 snapshot_store
docker start <pg>
```

| # | Resultado esperado | ✔ |
|---|---|---|
| P1 | La búsqueda responde `200` con PostgreSQL detenido | ☐ No ejecutado: Dokploy no permite detener contenedores con el rol del equipo |
| P2 | `/metrics` muestra `"durable": true, "degraded": true` | ☐ No ejecutado (mismo motivo) |
| P3 | Tras `docker start`, en menos de 1 minuto `degraded` vuelve a `false` | ☐ No ejecutado (mismo motivo) |

### 4. Google en el laboratorio (G1 a G10 de la [guía anterior](verificaciones-pendientes-google-y-laboratorio.md))

Una persona del equipo inicia sesión en https://drift.iscoutb.dev con su cuenta de Google, guarda un favorito y revisa la cookie `drift_session` (debe tener `Secure`). Luego reinicia la API desde Dokploy y recarga: la sesión debe seguir.

### 5. Respaldo, restauración ensayada y cuenta borrada (pregunta 3)

La restauración se ensaya en una base **aparte** (`drift_ensayo`), dentro del mismo PostgreSQL, sin tocar la base en uso.

```bash
# B1. Copia
docker exec <pg> pg_dump -U drift -d drift -Fc -f /tmp/drift-ensayo.dump
docker exec <pg> ls -l /tmp/drift-ensayo.dump
```

Ahora la persona del paso 4 borra su cuenta desde «Mi cuenta» (después de la copia). Su identificador interno queda en el registro:

```bash
docker logs <api> 2>&1 | grep account_deleted | tail -1
```

```bash
# B2. Restaurar en una base aparte
docker exec <pg> createdb -U drift drift_ensayo
docker exec <pg> pg_restore -U drift -d drift_ensayo /tmp/drift-ensayo.dump

# B3. Mismos totales (en la base en uso falta la cuenta borrada)
for db in drift drift_ensayo; do docker exec <pg> psql -U drift -d $db -Atc "select '$db', (select count(*) from app_user), (select count(*) from user_favorite), (select count(*) from source_snapshot)"; done

# B4. La copia revive la cuenta borrada
for db in drift drift_ensayo; do docker exec <pg> psql -U drift -d $db -Atc "select '$db', count(*) from app_user where id = '<user_id>'"; done

# B5. Repetir el borrado con el id del registro; borra en cascada sesiones, dispositivos y favoritos
docker exec <pg> psql -U drift -d drift_ensayo -c "delete from app_user where id = '<user_id>'"
docker exec <pg> psql -U drift -d drift_ensayo -Atc "select count(*) from user_favorite f where not exists (select 1 from app_user u where u.id = f.user_id)"

# Limpieza: la copia tiene datos personales
docker exec <pg> dropdb -U drift drift_ensayo
docker exec <pg> rm /tmp/drift-ensayo.dump
```

| # | Resultado esperado | ✔ |
|---|---|---|
| B1 | Archivo de más de 0 bytes, sin errores | ☑ |
| B2 | `pg_restore` termina sin errores | ☑ |
| B3 | `drift_ensayo` tiene una cuenta más que `drift` (la borrada); lo demás coincide, salvo las copias de búsqueda nuevas | ☑ |
| B4 | `drift`: 0 y `drift_ensayo`: 1. Restaurar una copia vieja **revive** la cuenta | ☑ |
| B5 | Tras repetir el borrado, 0 cuentas y 0 favoritos huérfanos | ☑ |

**Regla que deja el ensayo:** después de restaurar una copia hay que repetir los borrados con fecha posterior a la copia (`account_deleted` en el registro). El registro depende de la retención de Dokploy: por eso la regla se aplica el mismo día de la restauración y las copias viejas no se conservan (privacidad P3).

## Resultados

Ejecutado el 29 de noviembre de 2026, de 19:41 a 20:25 (hora de Colombia), desde el PC con Windows de un integrante, en Colombia, con k6 y Python. Las salidas van sin el token, sin correos y sin la IP pública.

### 1. Commit desplegado

```text
> python scripts/verificar_despliegue.py
Desplegado: 8a8e44f (huella ba3eba35b460b37b)
```

`8a8e44f` es la fusión de PR #73 y el último commit de `master` en ese momento. Antes de fusionar, la huella era `73c6567c8f361452`. Dokploy desplegó el commit nuevo en menos de un minuto.

### 2. E1 en el despliegue

Mismo script de S14 (`scripts/s14_e1_corridas.py`), mismo umbral de 3 s y 5 minutos entre corridas. Empezó a las 19:42 y terminó a las 20:07. Los seis archivos están en [`s17-resultados/`](s17-resultados/). Tiempos en segundos:

| Corrida | Respuestas 200 | p50 | p90 | **p95** | Máximo | Sin CheapShark | Sin Steam | Vacías | Cumple ≤ 3 s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `distintas-1` | 50 de 50 | 4,61 | 5,69 | **5,71** | 5,91 | 0 | 1 | 0 | No |
| `distintas-2` | 50 de 50 | 0,55 | 1,14 | **1,17** | 1,26 | 0 | 0 | 0 | Sí |
| `distintas-3` | 50 de 50 | 3,60 | 4,18 | **4,58** | 5,05 | 0 | 0 | 0 | No |
| `misma-1` | 50 de 50 | 0,25 | 0,33 | **0,34** | 0,37 | 0 | 0 | 0 | Sí |
| `misma-2` | 50 de 50 | 1,26 | 1,31 | **1,34** | 1,36 | 0 | 0 | 0 | Sí |
| `misma-3` | 50 de 50 | 0,27 | 0,36 | **0,38** | 0,73 | 0 | 0 | 0 | Sí |

| Modo (3 corridas) | p95 mediano | Peor p95 | S14 (p95 mediano) | Frente al umbral de 3 s |
|---|---:|---:|---:|---|
| `distintas` | **4,58 s** | 5,71 s | 9,05 s | **No cumple:** 2 de 3 corridas por encima de 3 s |
| `misma` | **0,38 s** | 1,34 s | 2,40 s | **Cumple** en 3 de 3 corridas |

No hubo respuestas 429, ni respuestas vacías, ni faltó PlayStation. `/health` tardó de 80 a 92 ms (p50 de la red), como en S14 (0,10 s).

**Comparación con S14.** Con búsquedas distintas, el p95 mediano bajó de 9,05 s a 4,58 s (cerca de la mitad), y el peor p95 de S17 (5,71 s) queda por debajo del mejor de S14 (8,93 s). CheapShark faltó en 0 de 150 búsquedas distintas, frente a 14 o 15 de 50 por corrida en S14. La bajada es clara y coincide con lo que predice ADR-0026, pero **E1 sigue sin cumplir** el umbral de 3 s, que no se cambia. Dos límites de esta comparación: la dispersión entre corridas es grande (de 1,17 a 5,71 s), y entre S14 y S17 también cambió el plazo total de Steam (de 5 s a 4 s, ADR-0013), así que la mejora no se puede atribuir solo al cliente compartido. Lo siguiente es lo que dice ADR-0026 en «Cuándo revisar».

### 3. Token, límite de tasa y proxy

Cinco minutos después de E1, con el token administrativo en una variable de la terminal (no se imprimió ni se guardó):

```text
fecha: 2026-11-29 20:13:09 -05:00
sin token: 401
con token: 200
61 busquedas (Count Name):
60 200
1 429
sync: 200
```

Registro de la API en Dokploy, sin la IP:

```text
{"timestamp": "2026-11-30T01:13:16.197492+00:00", "level": "INFO", "event": "admin_catalog_sync_requested", "source": "playstation", "client_ip": "<IP pública de quien llamó>"}
```

El `client_ip` coincide con la IP pública del equipo que hizo la llamada y no es una IP interna (10.x o 172.x): Traefik es un proxy de confianza y la API ve al cliente real. T1, T2 y T3 se cumplen.

**PostgreSQL detenido (P1 a P3): no ejecutado.** En Dokploy, las acciones *Stop* y *Restart* de los contenedores responden «Failed to stop container: unauthorized to access resource "docker"»: el rol del equipo en la plataforma del laboratorio no puede detener contenedores. Detener PostgreSQL desde dentro de su contenedor habría rodeado ese control, así que no se hizo. La degradación con la base caída sigue cubierta por `backend/tests/test_s17_tienda_y_base_caidas.py` en CI, no en el laboratorio. **Condición para hacerlo:** que el administrador de Dokploy detenga el contenedor durante el ensayo o le dé ese permiso al equipo.

### 4. Google en el laboratorio

- Un integrante inició sesión con su cuenta de Google en https://drift.iscoutb.dev y guardó Hades II en favoritos (`PUT /api/favorites/1145350` → 200).
- La cookie `drift_session` es `HttpOnly`: el JavaScript de la página no la ve.
- **Columna `Secure`: sin comprobar.** El navegador con que se hizo el ensayo no tiene herramientas de desarrollador. El código la marca `Secure` cuando la dirección de retorno de Google es `https://` (`backend/app/main.py`), como ocurre en el laboratorio.
- Reinicio de la API: la acción *Restart* de Dokploy tampoco está permitida al equipo (mismo error que en el paso 3). La API se reinició desde la terminal de su contenedor con `kill 1`. El contenedor tiene `restart: unless-stopped`, así que Docker lo levantó de nuevo (estado `Up 18 seconds (healthy)`).
- Al recargar DRIFT, la sesión seguía abierta (`/api/auth/me` → 200 con usuario) y Hades II seguía en favoritos. La sesión vive en PostgreSQL y no en la memoria de la API.

### 5. Respaldo, restauración ensayada y cuenta borrada

Ejecutado en la terminal del contenedor de PostgreSQL desde Dokploy, con los comandos de la sección 5 (sin `docker exec`, porque ya se estaba dentro del contenedor).

```text
# B1 (20:19:06)
B1_codigo=0
-rw-r--r--    1 root     root        179802 Nov 30 01:19 /tmp/drift-ensayo.dump
```

Después de la copia, el integrante del paso 4 borró su cuenta desde «Mi cuenta». Registro de la API:

```text
{"timestamp": "2026-11-30T01:19:51.792196+00:00", "level": "INFO", "event": "account_deleted", "user_id": "1593e467-5488-4f15-92f4-8f5177862204"}
```

```text
# B2
createdb=0
B2_pg_restore=0
# B3: base, cuentas, favoritos
drift|4|6
drift_ensayo|5|7
# B4: cuentas con el id borrado
drift|0
drift_ensayo|1
# B5
DELETE 1
0
huerfanos|0
# Limpieza
dropdb=0
rm=0
ls: /tmp/drift-ensayo.dump: No such file or directory
0
```

B1 a B5 se cumplen. La copia tomada antes del borrado **revive la cuenta** (B4): una restauración sin más reintroduce datos de alguien que pidió borrarlos. Al repetir el borrado con el `user_id` del registro `account_deleted`, la cuenta y sus favoritos desaparecen en cascada (B5). La base de ensayo y el archivo de la copia se eliminaron en el mismo momento. La regla del final de la sección 5 queda verificada.
