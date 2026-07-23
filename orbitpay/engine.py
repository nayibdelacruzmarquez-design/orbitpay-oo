"""
Motor de Pagos principal de OrbitPay (Engine).
"""

from typing import List
from orbitpay.domain.cuenta import Cuenta
from orbitpay.domain.dinero import Dinero
from orbitpay.domain.transaccion import Transaccion
from orbitpay.payments.metodos import MetodoPago
from orbitpay.patterns.observer import PublicadorEventos, ObservadorTransaccion


class MotorPagos:
    """Orquestador principal del sistema OrbitPay."""

    def __init__(self) -> None:
        self._publicador = PublicadorEventos()
        self._historial: List[Transaccion] = []

    def registrar_observador(self, listener: ObservadorTransaccion) -> None:
        self._publicador.suscribir(listener)

    def ejecutar_pago(self, cuenta: Cuenta, monto: Dinero, metodo: MetodoPago) -> Transaccion:
        tx = metodo.procesar(cuenta, monto)
        self._historial.append(tx)
        self._publicador.notificar(tx)
        return tx

    @property
    def historial(self) -> List[Transaccion]:
        return list(self._historial)