# 🏛️ Phase 6: SOLID Principles & Design Patterns Implementation

**Project:** OrbitPay OO — Iterative Payment Engine  
**Author:** Nayib de la cruz marquez  
**Module:** 2 — Spiral Methodology (Lesson 6)  

---

## 1. SOLID Principles Mapping

* **Single Responsibility Principle (SRP):** `Cuenta` manages balance state, while `MotorPagos` orchestrates flow, and `PublicadorEventos` handles event distribution.
* **Open/Closed Principle (OCP):** New payment methods (e.g., Crypto, ApplePay) can be added by extending `MetodoPago` without modifying `MotorPagos`.
* **Liskov Substitution Principle (LSP):** Any concrete payment method (`TarjetaCredito`, `BilleteraDigital`) can replace `MetodoPago` seamlessly.
* **Interface Segregation Principle (ISP):** Small, focused interfaces and callbacks (`ObservadorTransaccion`) prevent forcing classes to depend on unused methods.
* **Dependency Inversion Principle (DIP):** `MotorPagos` relies on the abstraction `MetodoPago`, not on concrete payment implementations.

---

## 2. Implemented Design Patterns

* **Strategy Pattern:** Implemented in `payments/metodos.py` to allow runtime algorithm selection for payment processing and commission calculation.
* **Observer Pattern:** Implemented in `patterns/observer.py` via `PublicadorEventos` to emit transaction events (`APROBADA`, `RECHAZADA`) to decoupled listeners without tight coupling.