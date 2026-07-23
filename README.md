# 🚀 OrbitPay OO — Engine de Pagos Iterativo

![Diagrama de Clases](docs/class-diagram.svg)

> **One-liner:** Motor de pagos extensible, desacoplado y seguro construido mediante la Metodología Espiral en Python 3.12.

---

## 📌 Por qué importa

OrbitPay resuelve los problemas clásicos de los sistemas monetarios: inconsistencia de saldos, acoplamiento rígido de métodos de pago y falta de auditoría en eventos. Aplicando Programación Orientada a Objetos avanzada y la Metodología Espiral, garantiza un dominio protegido ante valores negativos y extensible para cualquier nueva pasarela de pago sin tocar el código central.

---

## 🏛️ Arquitectura y Patrones Aplicados

| Patrón / Principio | Ubicación en Código | Propósito |
| :--- | :--- | :--- |
| **Single Responsibility (SRP)** | `orbitpay/domain/cuenta.py` | Encapsula y protege exclusivamente la coherencia del saldo. |
| **Open/Closed (OCP)** | `orbitpay/payments/metodos.py` | Nuevos métodos heredan de `MetodoPago` sin modificar `MotorPagos`. |
| **Strategy Pattern** | `orbitpay/payments/` | Intercambio dinámico de algoritmos de cobro y comisiones. |
| **Observer Pattern** | `orbitpay/patterns/observer.py` | Disparo de eventos desacoplados tras aprobar/rechazar transacciones. |

---

## 🚀 Quickstart

```bash
# 1. Instalar el paquete localmente
pip install -e .

# 2. Ejecutar la suite de pruebas unitarias e integración
python -m pytest
```
## 🗺️ Roadmap (Siguiente Espiral)
* [ ] Soporte para Motor de Reembolsos (Refunds)

* [ ] Conversión dinámica de Multi-moneda

* [ ] Persistencia con Repositorios SQL

## 📜 Licencia & Autor
* Autor: Nayib de la cruz marquez

* Licencia: MIT License