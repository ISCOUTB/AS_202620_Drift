import logging
import os
import random
import time
from dataclasses import dataclass
from threading import Lock
from typing import Any, Callable, Optional, Tuple

import httpx

from app.infrastructure.observability import log_event

logger = logging.getLogger("drift")


class ExternalSourceError(Exception):
    """
    Una fuente externa no pudo entregar una respuesta utilizable.

    Vive en infraestructura: el dominio y los casos de uso no conocen ni
    `httpx` ni esta clase. `reason` toma uno de estos valores:
    `timeout`, `connection`, `rate_limited`, `server_error`,
    `client_error` o `invalid_response`.
    """

    def __init__(
        self,
        source: str,
        reason: str,
        status_code: Optional[int] = None,
    ):
        super().__init__(f"{source}: {reason}")
        self.source = source
        self.reason = reason
        self.status_code = status_code


@dataclass(frozen=True)
class RetryPolicy:
    """
    `max_attempts` cuenta intentos totales: 2 significa una llamada inicial
    y un único reintento.

    `timeout_seconds` se pasa a `httpx`, que lo aplica por separado a la
    conexión, la lectura, la escritura y la espera de un cliente del pool;
    no es un plazo total de la llamada.

    `total_deadline_seconds` (S12) es el plazo total de una operación que
    puede encadenar varias llamadas (por ejemplo, buscar en Steam y luego
    pedir los detalles de cada juego). Es opcional: con `None` no hay plazo
    total y el comportamiento es el de S11. Se aplica mediante un
    `TimeBudget` compartido; ver `get_json`.
    """

    timeout_seconds: float = 3.0
    max_attempts: int = 2
    backoff_base_seconds: float = 0.25
    backoff_max_seconds: float = 2.0
    max_retry_after_seconds: float = 2.0
    total_deadline_seconds: Optional[float] = None

    def __post_init__(self):
        if self.max_attempts < 1:
            raise ValueError("max_attempts debe ser al menos 1")

        if self.timeout_seconds <= 0:
            raise ValueError("timeout_seconds debe ser positivo")

        if (
            self.total_deadline_seconds is not None
            and self.total_deadline_seconds <= 0
        ):
            raise ValueError("total_deadline_seconds debe ser positivo")

    @classmethod
    def from_env(
        cls,
        prefix: str,
        default_total_deadline_seconds: Optional[float] = None,
        **overrides: float,
    ) -> "RetryPolicy":
        """
        Lee `<prefix>_TIMEOUT_SECONDS`, `_MAX_ATTEMPTS`, etc.

        `<prefix>_TOTAL_DEADLINE_SECONDS` fija el plazo total; los valores
        `none`, `off` o vacío lo desactivan. `overrides` cambia los valores
        por defecto de cada fuente (no el entorno, que siempre prevalece).
        """

        defaults = cls(**overrides)

        raw_deadline = os.getenv(f"{prefix}_TOTAL_DEADLINE_SECONDS")

        if raw_deadline is None:
            total_deadline = default_total_deadline_seconds
        elif raw_deadline.strip().lower() in {"", "none", "off"}:
            total_deadline = None
        else:
            total_deadline = float(raw_deadline)

        return cls(
            timeout_seconds=float(
                os.getenv(f"{prefix}_TIMEOUT_SECONDS", defaults.timeout_seconds)
            ),
            max_attempts=int(
                os.getenv(f"{prefix}_MAX_ATTEMPTS", defaults.max_attempts)
            ),
            backoff_base_seconds=float(
                os.getenv(
                    f"{prefix}_BACKOFF_BASE_SECONDS",
                    defaults.backoff_base_seconds,
                )
            ),
            backoff_max_seconds=float(
                os.getenv(
                    f"{prefix}_BACKOFF_MAX_SECONDS",
                    defaults.backoff_max_seconds,
                )
            ),
            max_retry_after_seconds=float(
                os.getenv(
                    f"{prefix}_MAX_RETRY_AFTER_SECONDS",
                    defaults.max_retry_after_seconds,
                )
            ),
            total_deadline_seconds=total_deadline,
        )

    def backoff_seconds(
        self,
        failed_attempt: int,
        uniform: Callable[[], float] = random.random,
    ) -> float:
        """Backoff exponencial con jitter completo, acotado por el máximo."""

        ceiling = min(
            self.backoff_max_seconds,
            self.backoff_base_seconds * (2 ** (failed_attempt - 1)),
        )

        return uniform() * ceiling


class TimeBudget:
    """
    Plazo total compartido por todas las llamadas de una operación.

    Se crea una vez al empezar la operación y se pasa a cada `get_json`.
    Limita el `timeout` de cada intento a lo que queda del plazo y evita
    reintentar cuando la espera ya no cabe. Es seguro usarlo desde varios
    hilos: solo lee el reloj.

    Límite conocido: `httpx` aplica su timeout por operación de red, no por
    llamada completa, así que el presupuesto acota el timeout nominal de cada
    intento y no puede cortar una respuesta que llega gota a gota.
    """

    def __init__(
        self,
        seconds: Optional[float],
        clock: Callable[[], float] = time.monotonic,
    ):
        self._clock = clock
        self._deadline = None if seconds is None else clock() + seconds

    @classmethod
    def from_policy(
        cls,
        policy: "RetryPolicy",
        clock: Callable[[], float] = time.monotonic,
    ) -> "TimeBudget":
        return cls(policy.total_deadline_seconds, clock)

    def remaining(self) -> Optional[float]:
        """Segundos que quedan, o None si no hay plazo total."""

        if self._deadline is None:
            return None

        return max(0.0, self._deadline - self._clock())


# --- Cliente HTTP compartido (ADR-0026) ---------------------------------------
#
# Antes cada llamada usaba `httpx.get`, que crea un cliente, abre una conexión
# TCP+TLS nueva y la cierra al terminar. Una búsqueda hace de 10 a 15 llamadas
# (Steam, sus detalles, la tienda de PC, Xbox, la tasa de cambio), así que con
# 50 usuarios el contenedor de 0,5 CPU negociaba cientos de saludos TLS. El
# cliente compartido conserva las conexiones abiertas y las reutiliza.
#
# `httpx.Client` se puede usar desde varios hilos a la vez: su pool de
# conexiones (httpcore) se protege con bloqueos propios.

DEFAULT_MAX_CONNECTIONS = 200
DEFAULT_MAX_KEEPALIVE_CONNECTIONS = 40
DEFAULT_KEEPALIVE_EXPIRY_SECONDS = 30.0

_client_lock = Lock()
_shared_client: Optional[httpx.Client] = None


def http_limits_from_env() -> httpx.Limits:
    """Límites del pool; `DRIFT_HTTP_*` los cambia sin tocar el código."""

    return httpx.Limits(
        max_connections=int(
            os.getenv("DRIFT_HTTP_MAX_CONNECTIONS", DEFAULT_MAX_CONNECTIONS)
        ),
        max_keepalive_connections=int(
            os.getenv(
                "DRIFT_HTTP_MAX_KEEPALIVE_CONNECTIONS",
                DEFAULT_MAX_KEEPALIVE_CONNECTIONS,
            )
        ),
        keepalive_expiry=float(
            os.getenv(
                "DRIFT_HTTP_KEEPALIVE_EXPIRY_SECONDS",
                DEFAULT_KEEPALIVE_EXPIRY_SECONDS,
            )
        ),
    )


def shared_http_client() -> httpx.Client:
    """El cliente de todo el proceso; se crea en la primera llamada."""

    global _shared_client

    with _client_lock:
        if _shared_client is None or _shared_client.is_closed:
            _shared_client = httpx.Client(limits=http_limits_from_env())

        return _shared_client


def close_shared_http_client() -> None:
    """Cierra las conexiones abiertas; la siguiente llamada abre otro cliente."""

    global _shared_client

    with _client_lock:
        if _shared_client is not None:
            _shared_client.close()

        _shared_client = None


def _send(
    url: str,
    *,
    timeout: float,
    json_body: Optional[Any],
    call_kwargs: dict,
) -> httpx.Response:
    client = shared_http_client()

    if json_body is None:
        return client.get(url, timeout=timeout, **call_kwargs)

    return client.post(url, json=json_body, timeout=timeout, **call_kwargs)


def _retry_after_seconds(response: httpx.Response) -> Optional[float]:
    """Solo se interpreta la forma en segundos; la fecha HTTP se ignora."""

    value = response.headers.get("Retry-After")

    if value is None:
        return None

    try:
        seconds = float(value)
    except (TypeError, ValueError):
        return None

    return seconds if seconds >= 0 else None


def get_json(
    url: str,
    params: Optional[dict],
    *,
    source: str,
    policy: RetryPolicy,
    sleep: Callable[[float], None] = time.sleep,
    uniform: Callable[[], float] = random.random,
    headers: Optional[dict] = None,
    budget: Optional[TimeBudget] = None,
    json_body: Optional[Any] = None,
) -> Any:
    """
    GET con timeout explícito y reintentos solo ante fallos transitorios.

    Con `json_body` la petición es un POST con ese cuerpo JSON. Solo debe
    usarse para consultas (lecturas que la fuente recibe por POST): se
    reintenta igual que un GET, así que no puede tener efectos.

    Transitorios: timeout, errores de conexión, HTTP 429 y HTTP 5xx.
    Permanentes (sin reintento): el resto de 4xx y un cuerpo que no es JSON.
    El GET es una lectura sin efectos, por lo que repetirlo es seguro.

    Con `budget` (S12), el timeout de cada intento se reduce a lo que queda
    del plazo total y no se reintenta si la espera previa lo agotaría; un
    plazo ya agotado antes de empezar se eleva como `timeout`.

    `params` y `headers` solo se envían a `httpx` cuando no son None.

    Las peticiones salen por el cliente HTTP compartido (ADR-0026), que
    reutiliza las conexiones abiertas en lugar de abrir una por llamada.

    Cada fallo final se eleva como `ExternalSourceError`. Los registros no
    incluyen la URL ni los parámetros: la búsqueda del usuario no se registra.
    """

    started_at = time.monotonic()
    call_kwargs = _call_kwargs(params, headers)

    for attempt in range(1, policy.max_attempts + 1):
        attempt_timeout = _attempt_timeout(
            source, policy, budget, attempt, started_at
        )

        try:
            response = _send(
                url,
                timeout=attempt_timeout,
                json_body=json_body,
                call_kwargs=call_kwargs,
            )
            response.raise_for_status()
            return _decode_json(response, source)

        except ExternalSourceError as error:
            _log_failure(source, error, attempt, policy, started_at)
            raise

        except (httpx.HTTPStatusError, httpx.TransportError) as error:
            failure, transient, retry_after = _classify(source, error)

        delay = _retry_delay(
            failure, transient, attempt, retry_after, policy, uniform, budget
        )

        if delay is None:
            _log_failure(source, failure, attempt, policy, started_at)
            raise failure

        log_event(
            logger,
            "external_retry",
            source=source,
            reason=failure.reason,
            http_status=failure.status_code,
            attempt=attempt,
            max_attempts=policy.max_attempts,
            delay_ms=round(delay * 1000, 2),
            elapsed_ms=_elapsed_ms(started_at),
        )

        sleep(delay)

    # Inalcanzable: el último intento siempre devuelve o eleva.
    raise ExternalSourceError(source, "connection")


def _call_kwargs(params: Optional[dict], headers: Optional[dict]) -> dict:
    call_kwargs = {}

    if params is not None:
        call_kwargs["params"] = params

    if headers is not None:
        call_kwargs["headers"] = headers

    return call_kwargs


def _attempt_timeout(
    source: str,
    policy: RetryPolicy,
    budget: Optional[TimeBudget],
    attempt: int,
    started_at: float,
) -> float:
    """Timeout de este intento, acotado por lo que queda del plazo total."""

    remaining = budget.remaining() if budget is not None else None

    if remaining is None:
        return policy.timeout_seconds

    if remaining <= 0:
        expired = ExternalSourceError(source, "timeout")
        _log_failure(source, expired, attempt - 1, policy, started_at)
        raise expired

    return min(policy.timeout_seconds, remaining)


def _classify(
    source: str,
    error: httpx.HTTPError,
) -> Tuple[ExternalSourceError, bool, Optional[float]]:
    """Traduce el error de `httpx`: (fallo, ¿es transitorio?, Retry-After)."""

    retry_after = None

    if isinstance(error, httpx.HTTPStatusError):
        status_code = error.response.status_code

        if status_code == 429:
            reason = "rate_limited"
            retry_after = _retry_after_seconds(error.response)
        elif status_code >= 500:
            reason = "server_error"
        else:
            reason = "client_error"

        failure = ExternalSourceError(source, reason, status_code)
        transient = reason != "client_error"
    elif isinstance(error, httpx.TimeoutException):
        failure = ExternalSourceError(source, "timeout")
        transient = True
    else:
        failure = ExternalSourceError(source, "connection")
        transient = True

    failure.__cause__ = error

    return failure, transient, retry_after


def _retry_delay(
    failure: ExternalSourceError,
    transient: bool,
    attempt: int,
    retry_after: Optional[float],
    policy: RetryPolicy,
    uniform: Callable[[], float],
    budget: Optional[TimeBudget],
) -> Optional[float]:
    """Espera antes del siguiente intento, o None si hay que fallar ya."""

    if not transient or attempt >= policy.max_attempts:
        return None

    delay = _wait_before_retry(failure, attempt, retry_after, policy, uniform)

    # Esperar y reintentar ya no cabe en el plazo total: se falla ahora con
    # el último error en lugar de excederlo.
    if delay is not None and budget is not None:
        left = budget.remaining()

        if left is not None and delay >= left:
            return None

    return delay


def _wait_before_retry(
    failure: ExternalSourceError,
    attempt: int,
    retry_after: Optional[float],
    policy: RetryPolicy,
    uniform: Callable[[], float],
) -> Optional[float]:
    """Segundos a esperar antes de reintentar, o None si no conviene."""

    if failure.reason == "rate_limited" and retry_after is not None:
        # Si Steam pide esperar más de lo tolerable, reintentar antes
        # ignoraría su indicación: se falla rápido y se degrada.
        if retry_after > policy.max_retry_after_seconds:
            return None

        return retry_after

    return policy.backoff_seconds(attempt, uniform)


def _decode_json(response: httpx.Response, source: str) -> Any:
    try:
        return response.json()
    except ValueError as error:
        failure = ExternalSourceError(source, "invalid_response")
        failure.__cause__ = error
        raise failure


def _elapsed_ms(started_at: float) -> float:
    return round((time.monotonic() - started_at) * 1000, 2)


def _log_failure(
    source: str,
    failure: ExternalSourceError,
    attempt: int,
    policy: RetryPolicy,
    started_at: float,
) -> None:
    log_event(
        logger,
        "external_request_failed",
        source=source,
        reason=failure.reason,
        http_status=failure.status_code,
        attempts=attempt,
        max_attempts=policy.max_attempts,
        elapsed_ms=_elapsed_ms(started_at),
    )
