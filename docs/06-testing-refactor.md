# 🧪 Phase 7: Unit Testing, Refactoring & Coverage

**Project:** OrbitPay OO — Iterative Payment Engine  
**Author:** Nayib de la cruz marquez  
**Module:** 2 — Spiral Methodology (Lesson 7)  

---

## 1. Test Suite Architecture

* **Unit Tests (`tests/unit/`):** Validates domain invariants (`SaldoInsuficienteError`, `MontoInvalidoError`) and monetary operations in isolation.
* **Integration Tests (`tests/integration/`):** Verifies the end-to-end flow of `MotorPagos`, strategy execution, balance updates, and Observer event triggers.

---

## 2. Refactoring Summary

* Enforced explicit type hints across domain and engine methods.
* Standardized custom exceptions hierarchy inheriting from `DomainError`.
* Validated zero-regression state after moving strategy classes to `payments/` and observers to `patterns/`.

---

## 3. Test Execution Commands

```bash
# Run all unit & integration tests
pytest

# Run tests with coverage report
pytest --cov=orbitpay
```
