"""
Spike Prototyping (Fase 3): Validacion de Atomicidad e Idempotencia
Este script es un prototipo desechable para demostrar la mitigacion del Riesgo R-01 (Doble Cobro).
"""

from typing import List


class PrototypeAccount:
    def __init__(self, saldo: float) -> None:
        self.saldo = saldo


class PrototypeTransaction:
    def __init__(self, transaction_id: str, amount: float) -> None:
        self.transaction_id = transaction_id
        self.amount = amount
        self.processed = False


def process_payment_atomic(account: PrototypeAccount, tx: PrototypeTransaction) -> str:
    # Guard para evitar doble cobro (Idempotencia)
    if tx.processed:
        return "REJECTED_ALREADY_PROCESSED"

    if account.saldo < tx.amount:
        return "REJECTED_INSUFFICIENT_FUNDS"

    # Mutacion de estado atomico
    account.saldo -= tx.amount
    tx.processed = True
    return "APPROVED"


if __name__ == "__main__":
    print("=== PROTOTIPO DE VALIDACION DE ATOMICIDAD Y DOBLE COBRO ===")
    acc = PrototypeAccount(saldo=100.0)
    tx1 = PrototypeTransaction(transaction_id="TX-100", amount=40.0)

    # Intento 1: Debe ser aprobado
    res1 = process_payment_atomic(acc, tx1)
    print(f"Intento 1 -> Estado: {res1}, Saldo restante: {acc.saldo}")

    # Intento 2 (Reintento/Ataque de doble cobro): Debe ser rechazado
    res2 = process_payment_atomic(acc, tx1)
    print(f"Intento 2 -> Estado: {res2}, Saldo restante: {acc.saldo}")

    assert res1 == "APPROVED"
    assert res2 == "REJECTED_ALREADY_PROCESSED"
    assert acc.saldo == 60.0
    print("✅ Spike completado exitosamente: Prototipo valido la mitigacion de doble cobro.")