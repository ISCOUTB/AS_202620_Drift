"""
S17 — Pregunta de la sustentación (revisión S16 del docente):

    «Si una tienda agota el plazo y PostgreSQL cae al mismo tiempo, ¿qué se
    conserva, qué se marca degradado y qué no debería inventarse?»

Respuesta comprobada con estas pruebas, armando las fuentes igual que
`app/main.py` (Steam como fuente principal con su copia y el catálogo local,
una tienda de PC como secundaria con su copia, un almacén de copias con
PostgreSQL y memoria):

- Se conserva: lo que respondió a tiempo y la copia en memoria del proceso
  (ADR-0014), con su fecha en `cached_sources`.
- Se marca degradado: la fuente sin respuesta ni copia, en
  `unavailable_sources`, y el almacén de copias en `/metrics`.
- No se inventa: ningún precio de la fuente caída. El catálogo local aporta el
  juego, no precios (ADR-0027).

No usan red ni base de datos: la base caída es un doble que siempre falla.
"""

from datetime import datetime, timedelta, timezone

from fastapi.testclient import TestClient

from app import main
from app.domain.model.game import Game
from app.domain.ports.game_repository import GameRepository
from app.domain.ports.source_snapshot_store import SourceSnapshotStore
from app.infrastructure.external.resilient_http import ExternalSourceError
from app.infrastructure.persistence.combined_game_repository import (
    CombinedGameRepository,
)
from app.infrastructure.persistence.in_memory_game_repository import (
    InMemoryGameRepository,
)
from app.infrastructure.persistence.in_memory_source_snapshot_store import (
    InMemorySourceSnapshotStore,
)
from app.infrastructure.persistence.resilient_game_repository import (
    ResilientGameRepository,
)
from app.infrastructure.persistence.resilient_source_snapshot_store import (
    ResilientSourceSnapshotStore,
)
from app.infrastructure.persistence.stale_fallback_game_repository import (
    StaleFallbackGameRepository,
)
from tests.admin_auth import ADMIN_HEADERS

START = datetime(2026, 11, 29, 8, 0, tzinfo=timezone.utc)


class DatabaseDown(SourceSnapshotStore):
    """PostgreSQL caído: cada lectura y escritura falla."""

    def __init__(self):
        self.calls = 0

    def get(self, source, key):
        self.calls += 1
        raise ConnectionError("PostgreSQL no responde")

    def put(self, source, key, games, captured_at):
        self.calls += 1
        raise ConnectionError("PostgreSQL no responde")


class Source(GameRepository):
    """Fuente simulada que responde o agota su plazo, según se le indique."""

    def __init__(self, name, games):
        self.name = name
        self.games = games
        self.timed_out = False

    def search(self, query):
        if self.timed_out:
            raise ExternalSourceError(self.name, "timeout")

        return [
            Game(
                game.id,
                game.name,
                dict(game.prices),
                links=dict(game.links),
            )
            for game in self.games
        ]


class Clock:
    def __init__(self):
        self.now = START

    def __call__(self):
        return self.now


def minecraft(store, price):
    return Game(
        1,
        "Minecraft",
        {store: price},
        links={store: f"https://example.test/{store.lower()}/minecraft"},
    )


def build(steam, pc_store, store, clock):
    """La misma composición que `app/main.py`, con dos fuentes."""

    steam_with_backup = StaleFallbackGameRepository(
        steam, "Steam", store, fresh_seconds=0, now=clock
    )
    pc_with_backup = StaleFallbackGameRepository(
        pc_store, "CheapShark", store, fresh_seconds=0, now=clock
    )

    return CombinedGameRepository(
        primary_repository=ResilientGameRepository(
            primary_repository=steam_with_backup,
            fallback_repository=InMemoryGameRepository(),
        ),
        secondary_repository=pc_with_backup,
        secondary_name="CheapShark",
        timeout_seconds=1.0,
        secondary_last_known=pc_with_backup.last_known,
    )


def degraded_store(database):
    return ResilientSourceSnapshotStore(
        primary=database,
        fallback=InMemorySourceSnapshotStore(),
        cooldown_seconds=30,
    )


def test_without_any_copy_the_failed_store_has_no_price_and_is_flagged():
    clock = Clock()
    steam = Source("Steam", [minecraft("Steam", 119900.0)])
    pc_store = Source("CheapShark", [minecraft("GOG", 89900.0)])
    store = degraded_store(DatabaseDown())

    steam.timed_out = True  # Steam agota su plazo desde la primera búsqueda

    games = build(steam, pc_store, store, clock).search("Minecraft")

    assert len(games) == 1
    game = games[0]

    # Se conserva: la tienda que sí respondió, con su precio y su enlace.
    assert game.prices == {"GOG": 89900.0}
    assert "GOG" in game.links

    # Se marca degradado: Steam no respondió y no había copia.
    assert game.unavailable_sources == ["Steam"]
    assert game.cached_sources == {}
    assert store.is_degraded()

    # No se inventa: ni el precio real de Steam (que no llegó) ni el precio
    # escrito a mano en el catálogo local (119.900 en Steam desde S4).
    assert "Steam" not in game.prices
    assert "Steam" not in game.links


def test_with_a_copy_in_memory_the_failed_store_answers_from_it_with_its_date():
    clock = Clock()
    steam = Source("Steam", [minecraft("Steam", 99900.0)])
    pc_store = Source("CheapShark", [minecraft("GOG", 89900.0)])
    database = DatabaseDown()
    store = degraded_store(database)
    repository = build(steam, pc_store, store, clock)

    # 1. Con PostgreSQL ya caído, una búsqueda normal deja su copia en memoria.
    healthy = repository.search("Minecraft")[0]
    assert healthy.prices == {"Steam": 99900.0, "GOG": 89900.0}

    # 2. Diez minutos después Steam agota su plazo.
    clock.now = START + timedelta(minutes=10)
    steam.timed_out = True

    game = repository.search("Minecraft")[0]

    # Se conserva el último precio de Steam, avisado con la hora en que se tomó.
    assert game.prices == {"Steam": 99900.0, "GOG": 89900.0}
    assert game.cached_sources == {"Steam": START.isoformat()}
    assert "Steam" not in game.unavailable_sources

    # La base caída se dejó de consultar durante la pausa: su tiempo de espera
    # no se suma a cada búsqueda.
    assert database.calls == 1
    assert store.is_degraded()


def test_a_copy_is_lost_on_restart_while_the_database_is_down():
    """Límite asumido: la copia en memoria no sobrevive a un reinicio."""

    clock = Clock()
    steam = Source("Steam", [minecraft("Steam", 99900.0)])
    pc_store = Source("CheapShark", [minecraft("GOG", 89900.0)])

    build(steam, pc_store, degraded_store(DatabaseDown()), clock).search(
        "Minecraft"
    )

    # Reinicio del proceso: memoria vacía y PostgreSQL todavía caído.
    steam.timed_out = True
    after_restart = build(
        steam, pc_store, degraded_store(DatabaseDown()), clock
    ).search("Minecraft")[0]

    assert after_restart.prices == {"GOG": 89900.0}
    assert after_restart.unavailable_sources == ["Steam"]


def test_metrics_report_whether_the_snapshot_store_is_degraded(monkeypatch):
    client = TestClient(main.app)

    store = degraded_store(DatabaseDown())
    monkeypatch.setattr(main, "snapshot_store", store)

    healthy = client.get("/metrics", headers=ADMIN_HEADERS).json()
    assert healthy["snapshot_store"] == {"durable": True, "degraded": False}

    store.put("Steam", "minecraft", [minecraft("Steam", 1.0)], START)

    degraded = client.get("/metrics", headers=ADMIN_HEADERS).json()
    assert degraded["snapshot_store"] == {"durable": True, "degraded": True}


def test_metrics_without_database_say_the_copies_are_not_durable(monkeypatch):
    client = TestClient(main.app)

    monkeypatch.setattr(main, "snapshot_store", InMemorySourceSnapshotStore())

    body = client.get("/metrics", headers=ADMIN_HEADERS).json()

    assert body["snapshot_store"] == {"durable": False, "degraded": False}
