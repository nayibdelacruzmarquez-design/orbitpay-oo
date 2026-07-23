import pytest
from orbitpay.domain import Cuenta, Dinero, SaldoInsuficienteError, MontoInvalidoError


def test_cuenta_deposito_exitoso():
    cuenta = Cuenta("C-TEST1", "Nayib", Dinero(100.0))
    cuenta.depositar(Dinero(50.0))
    assert cuenta.saldo == Dinero(150.0)


def test_cuenta_debito_insuficiente_lanza_excepcion():
    cuenta = Cuenta("C-TEST2", "Nayib", Dinero(50.0))
    with pytest.raises(SaldoInsuficienteError):
        cuenta.debitar(Dinero(100.0))


def test_monto_dinero_invalido_lanza_excepcion():
    with pytest.raises(MontoInvalidoError):
        Dinero(-20.0)