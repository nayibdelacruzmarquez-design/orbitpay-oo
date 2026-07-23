# ⚡ Phase 4: Encapsulation, State Guards & Domain Invariants

**Project:** OrbitPay OO — Iterative Payment Engine  
**Author:** Nayib de la cruz marquez  
**Module:** 2 — Spiral Methodology (Lesson 4)  

---

## 1. Domain Encapsulation Rationale

In OrbitPay OO, financial state integrity is non-negotiable. Direct mutation of sensitive fields (e.g., account balance) from external callers is strictly prohibited.

* **Protected Internal Attributes:** Balance is encapsulated behind `_saldo`.
* **Read-Only Accessors:** Account state is exposed safely via `@property`.
* **Domain Invariants:** Balance cannot go negative. Debits larger than available funds raise `SaldoInsuficienteError`.
* **Dunder Methods:** Implemented `__repr__`, `__eq__`, `__lt__`, and `__le__` on value objects (`Dinero`) to enforce type-safe monetary math.