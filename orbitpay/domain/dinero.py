from dataclasses import dataclass
from orbitpay.domain.exceptions import MontoInvalidoError


@dataclass(frozen=True)
class Dinero:
    """Objeto de Valor inmutable para representar montos monetarios."""
    monto: float
    moneda: str = "USD"

    def __post_init__(self) -> None:
        if self.monto < 0:
            raise MontoInvalidoError(self.monto)

    def __repr__(self) -> str:
        return f"{self.monto:.2f} {self.moneda}"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Dinero):
            return False
        return self.monto == other.monto and self.moneda == other.moneda

    def __lt__(self, other: "Dinero") -> bool:
        self._validar_misma_moneda(other)
        return self.monto < other.monto

    def __le__(self, other: "Dinero") -> bool:
        self._validar_misma_moneda(other)
        return self.monto <= other.monto

    def sumar(self, otro: "Dinero") -> "Dinero":
        self._validar_misma_moneda(otro)
        return Dinero(self.monto + otro.monto, self.moneda)

    def restar(self, otro: "Dinero") -> "Dinero":
        self._validar_misma_moneda(otro)
        if self.monto < otro.monto:
            raise MontoInvalidoError(otro.monto)
        return Dinero(self.monto - otro.monto, self.moneda)

    def _validar_misma_moneda(self, otro: "Dinero") -> None:
        if self.moneda != otro.moneda:
            raise ValueError(f"No se pueden operar monedas distintas: {self.moneda} vs {otro.moneda}")