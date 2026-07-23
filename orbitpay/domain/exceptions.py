"""
Excepciones personalizadas del dominio de OrbitPay OO.
"""

class DomainError(Exception):
    """Excepcion base para errores del dominio."""
    pass


class SaldoInsuficienteError(DomainError):
    """Se lanza cuando se intenta debitar un monto mayor al saldo disponible."""
    def __init__(self, saldo_actual: float, monto_requerido: float) -> None:
        super().__init__(
            f"Saldo insuficiente. Saldo actual: {saldo_actual:.2f}, Monto requerido: {monto_requerido:.2f}"
        )


class MontoInvalidoError(DomainError):
    """Se lanza cuando un monto monetario es menor o igual a cero en operaciones."""
    def __init__(self, monto: float) -> None:
        super().__init__(f"El monto debe ser estrictamente mayor a cero. Recibido: {monto:.2f}")


class TransaccionInvalidaError(DomainError):
    """Se lanza cuando una transaccion se encuentra en un estado invalido para procesar."""
    pass