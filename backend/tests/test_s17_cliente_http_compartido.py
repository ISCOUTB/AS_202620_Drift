"""
ADR-0026 — Cliente HTTP compartido para las fuentes externas.

Antes de este cambio cada llamada a una fuente usaba `httpx.get`, que abre
una conexión nueva (y en producción un saludo TLS nuevo) por llamada. Estas
pruebas levantan un servidor HTTP local con keep-alive y cuentan cuántas
conexiones TCP distintas recibe: con el cliente compartido, varias llamadas
seguidas usan una sola conexión.

No usan la red externa: el servidor escucha en 127.0.0.1 con un puerto libre.
"""

import json
import threading
from concurrent.futures import ThreadPoolExecutor
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import httpx
import pytest

from app.infrastructure.external import resilient_http
from app.infrastructure.external.resilient_http import (
    ExternalSourceError,
    RetryPolicy,
    close_shared_http_client,
    get_json,
    shared_http_client,
)

POLICY = RetryPolicy(timeout_seconds=2.0, max_attempts=2, backoff_base_seconds=0)


class _CountingHandler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"  # mantiene la conexión abierta

    def _answer(self, status, payload):
        body = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        self.server.record(self)

        if self.path.startswith("/falla"):
            self._answer(503, {"error": "no disponible"})
            return

        self._answer(200, {"ruta": self.path})

    def do_POST(self):
        self.server.record(self)
        length = int(self.headers.get("Content-Length", 0))
        received = json.loads(self.rfile.read(length) or b"null")
        self._answer(200, {"recibido": received})

    def log_message(self, *args):  # sin ruido en la salida de pytest
        pass


class _CountingServer(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self):
        super().__init__(("127.0.0.1", 0), _CountingHandler)
        self.connections = set()
        self.requests = 0
        self._lock = threading.Lock()

    def record(self, handler):
        with self._lock:
            self.connections.add(handler.client_address)
            self.requests += 1


@pytest.fixture
def server():
    srv = _CountingServer()
    thread = threading.Thread(target=srv.serve_forever, daemon=True)
    thread.start()
    yield srv
    srv.shutdown()
    srv.server_close()


@pytest.fixture
def real_client(monkeypatch):
    """Quita el sustituto de conftest: estas pruebas usan el cliente real."""

    monkeypatch.setattr(resilient_http, "_send", _ORIGINAL_SEND)
    close_shared_http_client()
    yield
    close_shared_http_client()


_ORIGINAL_SEND = resilient_http._send


def _url(server, path="/juego"):
    host, port = server.server_address
    return f"http://{host}:{port}{path}"


def test_consecutive_calls_reuse_one_connection(server, real_client):
    for number in range(5):
        data = get_json(
            _url(server, f"/juego/{number}"),
            None,
            source="Prueba",
            policy=POLICY,
        )
        assert data == {"ruta": f"/juego/{number}"}

    assert server.requests == 5
    # Con `httpx.get` por llamada serían 5 conexiones distintas.
    assert len(server.connections) == 1


def test_one_get_per_call_opened_a_connection_each_time(server):
    """Contraste: así se comportaba DRIFT antes de ADR-0026."""

    for number in range(5):
        httpx.get(_url(server, f"/juego/{number}"), timeout=2.0)

    assert len(server.connections) == 5


def test_post_queries_share_the_same_connection(server, real_client):
    get_json(_url(server), None, source="Prueba", policy=POLICY)
    answer = get_json(
        _url(server, "/consulta"),
        None,
        source="Prueba",
        policy=POLICY,
        json_body=["id-1", "id-2"],
    )

    assert answer == {"recibido": ["id-1", "id-2"]}
    assert len(server.connections) == 1


def test_a_retry_after_a_server_error_does_not_open_a_new_connection(
    server, real_client
):
    with pytest.raises(ExternalSourceError) as raised:
        get_json(
            _url(server, "/falla"),
            None,
            source="Prueba",
            policy=POLICY,
            sleep=lambda seconds: None,
        )

    assert raised.value.reason == "server_error"
    assert server.requests == 2  # llamada inicial y un reintento
    assert len(server.connections) == 1


def test_concurrent_calls_share_one_client_and_bound_the_connections(
    server, real_client
):
    def call(number):
        return get_json(
            _url(server, f"/juego/{number}"),
            None,
            source="Prueba",
            policy=POLICY,
        )

    with ThreadPoolExecutor(max_workers=8) as executor:
        results = list(executor.map(call, range(40)))

    assert len(results) == 40
    assert server.requests == 40
    # Como mucho una conexión por hilo, no una por llamada.
    assert len(server.connections) <= 8


def test_the_client_is_created_once_per_process(real_client):
    first = shared_http_client()

    with ThreadPoolExecutor(max_workers=4) as executor:
        clients = list(executor.map(lambda _: shared_http_client(), range(8)))

    assert all(client is first for client in clients)


def test_closing_the_client_opens_a_new_one_on_next_use(real_client):
    first = shared_http_client()
    close_shared_http_client()

    assert first.is_closed
    assert shared_http_client() is not first


def test_pool_limits_come_from_the_environment(monkeypatch):
    monkeypatch.setenv("DRIFT_HTTP_MAX_CONNECTIONS", "12")
    monkeypatch.setenv("DRIFT_HTTP_MAX_KEEPALIVE_CONNECTIONS", "3")
    monkeypatch.setenv("DRIFT_HTTP_KEEPALIVE_EXPIRY_SECONDS", "7.5")

    limits = resilient_http.http_limits_from_env()

    assert limits.max_connections == 12
    assert limits.max_keepalive_connections == 3
    assert limits.keepalive_expiry == 7.5


def test_default_pool_limits():
    limits = resilient_http.http_limits_from_env()

    assert limits.max_connections == resilient_http.DEFAULT_MAX_CONNECTIONS
    assert (
        limits.max_keepalive_connections
        == resilient_http.DEFAULT_MAX_KEEPALIVE_CONNECTIONS
    )
