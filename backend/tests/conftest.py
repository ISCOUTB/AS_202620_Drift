"""Configuración común de las pruebas del backend."""

import pytest

from tests.admin_auth import ADMIN_TOKEN


@pytest.fixture(autouse=True)
def security_defaults(monkeypatch):
    """Token administrativo conocido y sin límite de tasa.

    Las pruebas que verifican esos controles (test_s13_seguridad_api.py) los
    cambian de forma explícita.
    """

    from app import main

    monkeypatch.setenv("DRIFT_ADMIN_TOKEN", ADMIN_TOKEN)
    monkeypatch.setattr(main.rate_limiter, "limit", 0)


def _send_through_httpx_functions(url, *, timeout, json_body, call_kwargs):
    """Envío por `httpx.get`/`httpx.post`, que las pruebas reemplazan.

    En producción `resilient_http` usa un cliente compartido (ADR-0026). Las
    pruebas de cada fuente simulan la red parcheando `httpx.get` y
    `httpx.post`; este sustituto conserva ese punto de inyección. Se busca la
    función en el momento de la llamada para respetar el parche de cada
    prueba. El cliente compartido se prueba aparte, en
    `test_s17_cliente_http_compartido.py`.
    """

    import httpx

    if json_body is None:
        return httpx.get(url, timeout=timeout, **call_kwargs)

    return httpx.post(url, json=json_body, timeout=timeout, **call_kwargs)


@pytest.fixture(autouse=True)
def no_shared_http_client(monkeypatch):
    from app.infrastructure.external import resilient_http

    monkeypatch.setattr(resilient_http, "_send", _send_through_httpx_functions)


@pytest.fixture(autouse=True)
def empty_snapshot_store():
    """Cada prueba empieza sin copias de respaldo de otras pruebas (ADR-0015)."""

    from app import main

    # Con DRIFT_DATABASE_URL el almacén es PostgreSQL y no se vacía aquí.
    clear = getattr(main.snapshot_store, "clear", None)

    if clear is not None:
        clear()
