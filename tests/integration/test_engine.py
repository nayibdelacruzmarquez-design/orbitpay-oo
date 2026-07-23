from orbitpay import MotorPagos, Cuenta, Dinero, TarjetaCredito, EstadoTransaccion


def test_motor_ejecuta_pago_y_notifica_observador():
    eventos = []

    def listener(tx):
        eventos.append(tx)

    motor = MotorPagos()
    motor.registrar_observador(listener)

    cuenta = Cuenta("C-INT1", "Nayib", Dinero(500.0))
    metodo = TarjetaCredito("4532-xxxx", comision_porcentaje=0.02)

    tx = motor.ejecutar_pago(cuenta, Dinero(100.0), metodo)

    # Verificaciones
    assert tx.estado == EstadoTransaccion.APROBADA
    assert cuenta.saldo == Dinero(398.0)  # $100 + 2% recargo
    assert len(eventos) == 1
    assert eventos[0].transaccion_id == tx.transaccion_id