from abc import ABC, abstractmethod
from orbitpay.domain.cuenta import Cuenta
from orbitpay.domain.dinero import Dinero
from orbitpay.domain.transaccion import Transaccion


class MetodoPago(ABC):
    """Clase base abstracta que define el contrato para cualquier método de pago."""

    @abstractmethod
    def procesar(self, cuenta: Cuenta, monto: Dinero) -> Transaccion:
        pass


class TarjetaCredito(MetodoPago):
    def __init__(self, numero_tarjeta: str, comision_porcentaje: float = 0.02) -> None:
        self.numero_tarjeta = numero_tarjeta
        self.comision_porcentaje = comision_porcentaje

    def procesar(self, cuenta: Cuenta, monto: Dinero) -> Transaccion:
        tx = Transaccion(transaccion_id=f"TX-CARD-{cuenta.cuenta_id}", monto=monto)
        recargo = Dinero(monto.monto * self.comision_porcentaje, monto.moneda)
        monto_total = monto.sumar(recargo)

        try:
            cuenta.debitar(monto_total)
            tx.aprobar()
        except Exception:
            tx.rechazar()

        return tx


class BilleteraDigital(MetodoPago):
    def __init__(self, email_usuario: str) -> None:
        self.email_usuario = email_usuario

    def procesar(self, cuenta: Cuenta, monto: Dinero) -> Transaccion:
        tx = Transaccion(transaccion_id=f"TX-WALLET-{cuenta.cuenta_id}", monto=monto)
        try:
            cuenta.debitar(monto)
            tx.aprobar()
        except Exception:
            tx.rechazar()

        return tx


class TransferenciaBancaria(MetodoPago):
    def __init__(self, cbu_origen: str) -> None:
        self.cbu_origen = cbu_origen

    def procesar(self, cuenta: Cuenta, monto: Dinero) -> Transaccion:
        tx = Transaccion(transaccion_id=f"TX-WIRE-{cuenta.cuenta_id}", monto=monto)
        try:
            cuenta.debitar(monto)
            tx.aprobar()
        except Exception:
            tx.rechazar()

        return tx