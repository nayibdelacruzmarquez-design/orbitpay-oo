from typing import List, Callable
from orbitpay.domain.transaccion import Transaccion

ObservadorTransaccion = Callable[[Transaccion], None]


class PublicadorEventos:
    """Patrón Observer para notificar eventos de pago sin acoplamiento."""

    def __init__(self) -> None:
        self._observadores: List[ObservadorTransaccion] = []

    def suscribir(self, callback: ObservadorTransaccion) -> None:
        self._observadores.append(callback)

    def notificar(self, tx: Transaccion) -> None:
        for obs in self._observadores:
            obs(tx)