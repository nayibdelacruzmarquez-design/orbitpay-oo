# 🌀 Phase 1: Spiral Plan & OO Architecture Foundations

**Project:** OrbitPay OO — Iterative Payment Engine  
**Author:** Nayib de la cruz marquez  
**Module:** 2 — Spiral Methodology with Object-Oriented Programming  

---

## 1. Spiral Methodology Plan

OrbitPay OO is designed around Barry Boehm's Spiral Methodology. Development is structured in iterations where each spiral loop addresses specific risks, architectural designs, engineering tasks, and evaluation criteria.
```
   [4. EVALUATE & TEST] ◄──────┐
             │                  │
             ▼                  │
   [1. PLAN & REQS]             │ (Spiral Loops)
             │                  │
             ▼                  │
   [2. RISK ANALYSIS] ──────────┘
             │
             ▼
   [3. ENGINEERING & IMPLEMENT]
```
### Spiral Loop Definitions

| Loop | Phase / Focus | Main Objective | Identified Risks | Target Deliverable |
| :--- | :--- | :--- | :--- | :--- |
| **Spiral 1** | Foundations & Planning | Define project scope, spiral architecture, and initial domain models. | Scope creep, unclear boundary between payment logic and orchestration. | `docs/00-fundamentos.md`, base project setup. |
| **Spiral 2** | Requirements & Class Modeling | Identify core domain entities, responsibilities, and relationships. | Class coupling, God Object anti-pattern risk. | `docs/01-modelado.md`, CRC cards, domain skeletons. |
| **Spiral 3** | Risk Analysis & Prototyping | Mitigate race conditions and double-spending through architectural spikes. | Double-charging, state inconsistency under failure. | `spikes/prototype_atomicidad.py`, `docs/02-riesgos.md`. |
| **Spiral 4** | Engineering I: Encapsulation | Implement core domain logic (`Cuenta`, `Transaccion`, `Suscripcion`) with invariants. | Negative balances, unauthorized direct state mutation. | `orbitpay/domain/`, domain tests. |
| **Spiral 5** | Engineering II: Polymorphism | Create abstract payment hierarchy (`MetodoPago` ABC) and subtypes. | Conditional logic clutter (`if/else` on payment types). | `orbitpay/payments/`, polymorphism tests. |
| **Spiral 6** | Engineering III: SOLID & Patterns | Implement Factory, Strategy (Commissions), and Observer (Events). | Rigidity to new payment methods or fee rules. | `orbitpay/patterns/`, design pattern integration. |
| **Spiral 7** | Testing & Refactoring | Build unit test suite (>=80% coverage) and eliminate code smells safely. | Undetected regression, unhandled edge cases. | `tests/`, `docs/06-testing-refactor.md`. |
| **Spiral 8** | Integration & Packaging | Build wheel distribution and retrospective plan for next spiral. | Deployment failure, missing package dependencies. | `pyproject.toml`, wheel release, final docs. |

---

## 2. Core OO Pillars Applied to OrbitPay OO

1. **Abstraction:**  
   Filtering out low-level network or DB details to model payment concepts purely by their business responsibilities (`Cuenta`, `MetodoPago`, `Transaccion`).
2. **Encapsulation:**  
   Protecting internal states (e.g., balance `_saldo`) behind strict invariants, allowing mutations only through explicit domain operations (`depositar()`, `debitar()`).
3. **Inheritance:**  
   Structuring payment methods beneath a common abstract base (`MetodoPago`), sharing common contract protocols while specialization occurs in subclasses (`Tarjeta`, `Wallet`).
4. **Polymorphism:**  
   Enabling the payment engine (`Engine`) to process any payment method via a unified interface (`procesar()`), eliminating `isinstance` checks or type-based conditional branching.

---

## 3. Initial Candidate Domain Classes

* **`Cuenta`:** Manages balance invariants, currency rules, and transaction history.
* **`Transaccion`:** Captures state transitions (PENDING, APPROVED, REJECTED) and audit metadata.
* **`Suscripcion`:** Represents recurring payment agreements with execution schedules.
* **`MetodoPago` (ABC):** Contract for payment processing strategies.

---

## 4. Verification Check
Package import test:
```bash
python -c "import orbitpay; print(orbitpay.__version__, 'by', orbitpay.__author__)"
```
Expected output: 1.0.0 by Nayib de la cruz marquez

---

### 🧪 Verificación de la Fase 1
Abre tu terminal en PyCharm y ejecuta:
```bash
python -c "import orbitpay; print(orbitpay.__version__, 'by', orbitpay.__author__)"
```