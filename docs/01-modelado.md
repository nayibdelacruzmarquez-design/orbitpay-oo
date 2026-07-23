# 🧱 Phase 2: Requirements Analysis & Class Modeling

**Project:** OrbitPay OO — Iterative Payment Engine  
**Author:** Nayib de la cruz marquez  
**Module:** 2 — Spiral Methodology (Lesson 2)  

---

## 1. Requirements Specification

### Functional Requirements (FR)
* **FR-01:** The system must maintain `Cuenta` balance integrity, ensuring no account balance ever becomes negative.
* **FR-02:** The system must track transaction states (`PENDING`, `APPROVED`, `REJECTED`) within a immutable `Transaccion` object.
* **FR-03:** The engine must process recurring `Suscripcion` schedules against a registered `Cuenta`.
* **FR-04:** The engine must support multiple payment methods without conditional branching (`if/elif`).
* **FR-05:** Payment fees must be dynamically calculated per merchant using strategy objects.
* **FR-06:** Payment events (`PagoAprobado`, `PagoRechazado`) must notify registered audit and notification observers.

### Non-Functional Requirements (NFR)
* **NFR-01 (Integrity):** All balance mutations must validate invariants before executing.
* **NFR-02 (Extensibility):** Adding a new payment method must not require modifying the `Engine` code (OCP).
* **NFR-03 (Testability):** Core domain models must achieve >= 80% test coverage.

---

## 2. CRC Cards (Class-Responsibility-Collaborator)

### Class: `Cuenta`
* **Responsibilities:**
  * Maintain account identifier, owner, and current balance.
  * Validate balance invariants upon deposit or debit.
  * Record transaction history.
* **Collaborators:** `Transaccion`, `Dinero`.

### Class: `Transaccion`
* **Responsibilities:**
  * Capture payment amount, timestamp, currency, and execution status.
  * Provide string representation and value equality.
* **Collaborators:** `Cuenta`, `MetodoPago`.

### Class: `Suscripcion`
* **Responsibilities:**
  * Manage recurring payment frequency, next billing date, and active status.
  * Trigger automated transaction creation.
* **Collaborators:** `Cuenta`, `MetodoPago`, `Engine`.

### Class: `Dinero` (Value Object)
* **Responsibilities:**
  * Guarantee immutable monetary operations and currency matching.
* **Collaborators:** None.

---

## 3. Domain Skeletons Status

The domain class skeletons are instantiated under `orbitpay/domain/`:
* `orbitpay/domain/dinero.py`
* `orbitpay/domain/cuenta.py`
* `orbitpay/domain/transaccion.py`
* `orbitpay/domain/suscripcion.py`