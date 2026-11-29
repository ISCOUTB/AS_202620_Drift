from typing import List

import httpx

from app.domain.model.game import Game
from app.domain.ports.game_repository import GameRepository
from app.infrastructure.external.resilient_http import ExternalSourceError


class ResilientGameRepository(GameRepository):
    """
    Si Steam falla, responde con los juegos del catálogo local de respaldo.

    Desde ADR-0015 la fuente principal llega envuelta en
    `StaleFallbackGameRepository`: este catálogo solo se usa cuando tampoco
    hay una copia guardada de esa búsqueda.

    ADR-0027: del catálogo local solo se conserva la identidad del juego
    (identificador y nombre), nunca sus precios. Esos precios se escribieron a
    mano en S4, no tienen fecha ni fuente, y mostrarlos junto al aviso «Steam
    no respondió» presentaba como real un precio inventado. Los precios que
    se muestren llegan de fuentes que sí respondieron o de su copia fechada.
    """

    def __init__(
        self,
        primary_repository: GameRepository,
        fallback_repository: GameRepository,
    ):
        self.primary_repository = primary_repository
        self.fallback_repository = fallback_repository

    def search(self, query: str) -> List[Game]:
        try:
            return self.primary_repository.search(query)
        except (httpx.HTTPError, ExternalSourceError):
            fallback_games = self.fallback_repository.search(query)

            for game in fallback_games:
                game.prices = {}
                game.links = {}
                game.discounts = {}
                game.unavailable_sources = ["Steam"]

            return fallback_games
