
### 1️⃣ Core (`core/`)
- Daily scoring logic
- Immutable day locking
- One-time recovery window
- Monthly + 7-day aggregation
- Fully unit tested

No UI logic exists here.

This layer is deterministic and test-protected.

---

### 2️⃣ Desktop Renderer (`desktop/`)
- Purely visual
- Reads summary data
- Generates wallpaper image
- No mutation of core state

Renderer cannot alter discipline history.

---

## ⚙️ Daily Scoring Model

Each day is scored 0–100 based on:

- Focused work minutes
- Scrolling time penalty
- Priority completion
- Minimum discipline floor

Color mapping:

| Score Range | Meaning        | Color       |
|------------|---------------|------------|
| 0–20       | Poor          | Red        |
| 20–50      | Weak          | Dark Gray  |
| 50–75      | Solid         | Mid Gray   |
| 75–100     | Strong        | Light Gray |

This avoids binary “success vs failure” thinking.

---

## 🔒 Behavioral Rules

- A day locks at midnight.
- Locked days cannot be modified.
- One-time next-day recovery is allowed.
- Past months are immutable.
- Efficiency is averaged — not streak-based.

This creates accountability without emotional volatility.

---

## 🖼 Desktop Wallpaper (V1)

The wallpaper shows:

- Monthly dot grid (7 columns)
- Today highlighted subtly
- Last 7 days efficiency
- Monthly efficiency + trend

Minimal.
Calm.
Non-intrusive.

---

## 🧪 Tests

Core logic is protected by unit tests:

- Scoring correctness
- Locking behavior
- Recovery window rules
- Aggregation accuracy

Run tests:

```bash
python -m pytest
