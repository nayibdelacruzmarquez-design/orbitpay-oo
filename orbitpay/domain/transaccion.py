from enum import Enum
from datetime import datetime, timezone
from orbitpay.domain.dinero import Dinero


class EstadoTransaccion(Enum):
    PENDIENTE = "PENDIENTE"
    APROBADA = "APROBADA"
    RECHAZADA = "RECHAZADA"


class Transaccion:
    """Entidad que audita el estado de un intento de pago."""
    def __init__(self, transaccion_id: str, monto: Dinero) -> None:
        self.transaccion_id = transaccion_id
        self.monto = monto
        self._estado = EstadoTransaccion.PENDIENTE
        self._fecha = datetime.now(timezone.utc)

    @property
    def estado(self) -> EstadoTransaccion:
        return self._estado

    @property
    def fecha(self) -> datetime:
        return self._fecha

    def aprobar(self) -> None:
        self._estado = EstadoTransaccion.APROBADA

    def rechazar(self) -> None:
        self._estado = EstadoTransaccion.RECHAZADA

    def __repr__(self) -> str:
        return f"Transaccion(id='{self.transaccion_id}', monto={self.monto}, estado={self._estado.value})"