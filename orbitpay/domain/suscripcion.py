from orbitpay.domain.cuenta import Cuenta
from orbitpay.domain.dinero import Dinero
from orbitpay.domain.transaccion import Transaccion


class Suscripcion:
    """Modela una suscripción recurrente asociada a una cuenta."""

    def __init__(
        self,
        suscripcion_id: str,
        cuenta: Cuenta,
        monto_periodico: Dinero,
    ) -> None:
        self.suscripcion_id = suscripcion_id
        self.cuenta = cuenta
        self.monto_periodico = monto_periodico
        self.activa: bool = True

    def cancelar(self) -> None:
        self.activa = False

    def __repr__(self) -> str:
        estado_str = "Activa" if self.activa else "Inactiva"
        return f"Suscripcion(id='{self.suscripcion_id}', monto={self.monto_periodico}, estado={estado_str})"