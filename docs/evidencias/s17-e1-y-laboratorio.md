# Evidencia S17: E1 y pruebas en el laboratorio tras los cambios del cierre

> Responde a las reservas del docente al corte final del 25 de noviembre de 2026 y a las preguntas de la sustentación S16: medir la latencia del despliegue sobre un commit identificado, ensayar una restauración y probar Google, el borrado de una cuenta y la caída de PostgreSQL en el entorno real. Filas R01, R03, R04, R05 y R06 de la [matriz de cierre](../cierre/matriz-retroalimentacion.md).

**Estado:** procedimiento listo y resultados pendientes de ejecutar. Esta sección se reemplaza por los resultados reales; si un paso no se ejecuta, queda marcado como **no ejecutado**, con su motivo.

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
| T1 | `sin token: 401` y `con token: 200` | ☐ |
| T2 | De las 61 búsquedas, al menos una responde `429` | ☐ |
| T3 | `client_ip` es tu IP pública, no una interna de Traefik (10.x o 172.x): el proxy es de confianza | ☐ |

Espera un minuto (la ventana del límite) y sigue con PostgreSQL caído:

```bash
docker stop <pg>
curl -s -o /dev/null -w '%{http_code} %{time_total}s\n' "https://drift.iscoutb.dev/api/games/search?q=hades"
curl -s -H "Authorization: Bearer $DRIFT_ADMIN_TOKEN" https://drift.iscoutb.dev/api/metrics | python -m json.tool | grep -A3 snapshot_store
docker start <pg>
```

| # | Resultado esperado | ✔ |
|---|---|---|
| P1 | La búsqueda responde `200` con PostgreSQL detenido | ☐ |
| P2 | `/metrics` muestra `"durable": true, "degraded": true` | ☐ |
| P3 | Tras `docker start`, en menos de 1 minuto `degraded` vuelve a `false` | ☐ |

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
| B1 | Archivo de más de 0 bytes, sin errores | ☐ |
| B2 | `pg_restore` termina sin errores | ☐ |
| B3 | `drift_ensayo` tiene una cuenta más que `drift` (la borrada); lo demás coincide, salvo las copias de búsqueda nuevas | ☐ |
| B4 | `drift`: 0 y `drift_ensayo`: 1. Restaurar una copia vieja **revive** la cuenta | ☐ |
| B5 | Tras repetir el borrado, 0 cuentas y 0 favoritos huérfanos | ☐ |

**Regla que deja el ensayo:** después de restaurar una copia hay que repetir los borrados con fecha posterior a la copia (`account_deleted` en el registro). El registro depende de la retención de Dokploy: por eso la regla se aplica el mismo día de la restauración y las copias viejas no se conservan (privacidad P3).

## Resultados

*Pendiente de ejecutar.*

Pega aquí las salidas **sin** el token, sin correos ni contraseñas. El identificador interno de la cuenta se puede dejar, porque ya no corresponde a ninguna persona.
