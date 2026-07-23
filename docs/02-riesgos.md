# 📐 Phase 3: Risk Analysis, Architectural ADRs & Spike Prototype

**Project:** OrbitPay OO — Iterative Payment Engine  
**Author:** Nayib de la cruz marquez  
**Module:** 2 — Spiral Methodology (Lesson 3)  

---

## 1. Risk Register & Mitigation Strategy

| Risk ID | Description | Severity | Impact | Mitigation Strategy | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **R-01** | **Double-Charging Risk:** Concurrent payment calls triggering duplicate debits on the same transaction. | High | High | Implement atomic transaction execution and state checks before debiting. | Mitigated via Spike |
| **R-02** | **Negative Balance Invariant Violation:** Account balance dropping below zero during partial processing. | Critical | High | Protect `_saldo` via `@property` and raise domain exception `SaldoInsuficienteError`. | Planned (Phase 4) |
| **R-03** | **Tight Coupling to Payment Types:** Engine needing `if/else` checks for each new payment method (Card, Wallet, Wire). | Medium | Medium | Introduce `MetodoPago` Abstract Base Class (ABC) and Strategy pattern. | Planned (Phases 5-6) |
| **R-04** | **Unnoticed Transaction Failures:** Payment failures occurring silently without auditing or notification. | Medium | Medium | Implement Observer Pattern for decoupling payment events (`PagoAprobado`, `PagoRechazado`). | Planned (Phase 6) |

---

## 2. Architectural Decision Records (ADR)

### ADR-01: In-Memory Atomic Transaction Guard
* **Context:** Payment retries or concurrent requests can debit accounts twice if state checks are non-atomic.
* **Decision:** We validated through an architectural spike (`spikes/prototype_atomicidad.py`) that checking transaction state transition (`PENDIENTE` -> `APROBADA`) before balance mutation guarantees idempotency and prevents double-debiting.
* **Consequences:** The core domain engine will enforce transactional locks/state assertions prior to executing any debit strategy.

---

## 3. Disposable Spike Prototyping
A disposable spike script has been created in `spikes/prototype_atomicidad.py` to evaluate state checks and simulate concurrent payment processing safely before committing code to the production domain.