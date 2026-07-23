# 🎭 Phase 5: Polymorphism, Strategy Pattern & Abstract Base Classes

**Project:** OrbitPay OO — Iterative Payment Engine  
**Author:** Nayib de la cruz marquez  
**Module:** 2 — Spiral Methodology (Lesson 5)  

---

## 1. Architectural Strategy

To maintain high cohesion and follow the **Open/Closed Principle (OCP)**, payment mechanisms inherit from the abstract class `MetodoPago`.

* **Abstract Base Class:** `MetodoPago` enforces the `procesar(cuenta, monto)` interface contract.
* **Concrete Strategies:** 
  * `TarjetaCredito`: Applies a processing commission dynamically.
  * `BilleteraDigital`: Direct instant transaction.
  * `TransferenciaBancaria`: Bank transfer routing.
* **Polymorphic Execution:** The core engine processes payments uniformly without checking concrete types.