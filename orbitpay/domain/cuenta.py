from typing import List
from orbitpay.domain.dinero import Dinero
from orbitpay.domain.exceptions import SaldoInsuficienteError, MontoInvalidoError


class Cuenta:
    """Entidad Cuenta con encapsulamiento estricto de saldo."""

    def __init__(self, cuenta_id: str, titular: str, saldo_inicial: Dinero) -> None:
        self.cuenta_id = cuenta_id
        self.titular = titular
        self._saldo = saldo_inicial
        self._historial: List[str] = [f"Cuenta creada con saldo inicial: {saldo_inicial}"]

    @property
    def saldo(self) -> Dinero:
        return self._saldo

    @property
    def historial(self) -> List[str]:
        return list(self._historial)

    def depositar(self, monto: Dinero) -> None:
        if monto.monto <= 0:
            raise MontoInvalidoError(monto.monto)
        self._saldo = self._saldo.sumar(monto)
        self._historial.append(f"Deposito de {monto}. Saldo actual: {self._saldo}")

    def debitar(self, monto: Dinero) -> None:
        if monto.monto <= 0:
            raise MontoInvalidoError(monto.monto)
        if self._saldo < monto:
            raise SaldoInsuficienteError(self._saldo.monto, monto.monto)

        self._saldo = self._saldo.restar(monto)
        self._historial.append(f"Debito de {monto}. Saldo actual: {self._saldo}")

    def __repr__(self) -> str:
        return f"Cuenta(id='{self.cuenta_id}', titular='{self.titular}', saldo={self._saldo})"