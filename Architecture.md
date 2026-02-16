# Architecture Overview — Discipline Engine

This document explains the structural decisions behind the Discipline Engine.

The system is intentionally minimal, layered, and behavior-driven.

---

# 1️⃣ Design Principles

The architecture follows five strict principles:

1. **Immutability of History**
2. **Separation of Concerns**
3. **Deterministic Core Logic**
4. **Low Cognitive Load UI**
5. **Behavior Over Features**

This is not a feature-first system.
It is a constraint-first system.

---

# 2️⃣ High-Level System Flow


The renderer never mutates state.  
The core never performs rendering.

---

# 3️⃣ Core Layer (`core/`)

The core is platform-independent and fully unit tested.

It contains:

- `models.py` — Data models (DayRecord)
- `scoring.py` — Efficiency math
- `aggregation.py` — Monthly & rolling averages
- `engine.py` — State transitions & locking logic

This layer is deterministic and side-effect controlled.

---

## 3.1 DayRecord Model

Each day is represented as:


### Key Properties

- A day becomes immutable once locked.
- `auto_locked` distinguishes missed days.
- `recovery_used` enforces one-time correction.
- Efficiency is stored, not recalculated retroactively.

---

# 4️⃣ State Transition Model

Daily lifecycle:


This enforces accountability without emotional volatility.

---

# 5️⃣ Scoring Engine

Daily efficiency (0–100) is computed from:

- Focused work duration
- Priority completion
- Scrolling penalty
- Minimum discipline floor

Core guarantees:

- No negative scores
- No hidden bonuses
- Honest penalty model
- Proportional scoring

All scoring logic is unit tested.

---

# 6️⃣ Aggregation Layer

The system computes:

- Monthly average efficiency
- Last 7 days average efficiency
- Trend vs previous month

Only locked days are included.

There are:
- No streak counters
- No artificial smoothing
- No gamification metrics

This keeps the identity signal stable.

---

# 7️⃣ Renderer Layer (`desktop/`)

The renderer:

- Consumes summary data
- Generates static wallpaper
- Applies color mapping
- Highlights current day

It cannot:

- Modify history
- Recalculate scores
- Unlock days

Renderer is read-only by design.

---

# 8️⃣ Separation of Responsibilities

| Layer      | Responsibility                  | Cannot Do                |
|------------|--------------------------------|--------------------------|
| Core       | Truth & constraints            | Render UI                |
| Aggregator | Compute metrics                | Modify state             |
| Renderer   | Visual projection              | Change discipline logic  |

This prevents tight coupling and feature creep.

---

# 9️⃣ Testing Strategy

Core logic is protected with unit tests covering:

- Scoring edge cases
- Locking immutability
- Recovery window behavior
- Aggregation correctness

Renderer is intentionally simple and does not require heavy testing.

---

# 🔟 Why This Architecture Matters

This project demonstrates:

- Immutable state modeling
- Behavioral constraint systems
- Deterministic scoring logic
- Platform-independent core design
- Clean layer separation

It is structured to scale into:

- Android logging companion
- Persistent storage layer
- Automated screen-time integration
- Advanced analytics extensions

Without refactoring the core.

---

# 11️⃣ Future Evolution Strategy

The system may evolve via:

- Configurable scoring weights
- JSON persistence
- Android integration
- Optional automation

However, changes must:

- Preserve immutability
- Maintain layer separation
- Remain test-protected

---

# Conclusion

The Discipline Engine is intentionally small but structurally serious.

It prioritizes:
- Behavioral integrity
- Long-term clarity
- Low friction
- Honest feedback

Architecture choices reflect those priorities.
