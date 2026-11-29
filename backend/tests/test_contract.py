"""Contrato de la API con schemathesis, dentro de pytest.

Necesita la API de DRIFT encendida en http://localhost:8000 (en CI la arranca
el job «Pruebas del backend»). Usa la misma configuración que el paso de
schemathesis del CI (`docs/api/drift/schemathesis.toml`): el 503 documentado
de una fuente o copia no disponible no cuenta como error del servidor; un 500
sí. Si `DRIFT_CONTRACT_TOKEN` está definida, se envía como token
administrativo para que el contrato llegue a las rutas protegidas (S17).
"""

import os

from hypothesis import settings

import schemathesis
from schemathesis.config import SchemathesisConfig

config = SchemathesisConfig.from_path("../docs/api/drift/schemathesis.toml")

schema = schemathesis.openapi.from_path(
    "../docs/api/drift/openapi.yaml",
    config=config,
)

schema.config.base_url = "http://localhost:8000"

TOKEN = os.getenv("DRIFT_CONTRACT_TOKEN", "").strip()
HEADERS = {"Authorization": f"Bearer {TOKEN}"} if TOKEN else None


@schema.parametrize()
@settings(max_examples=10, deadline=None)
def test_api_contract(case):
    case.call_and_validate(headers=HEADERS)
