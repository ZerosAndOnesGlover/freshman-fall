---
assessment: Lab 1
course: CS 101
component: Labs
possible: 100
score:
status: not-started
submitted:
source: "LAB 1 Type Exploration.md"
---

# CS 101 · Lab 1
## Answer Sheet

**Graded against:** `LAB 1 Type Exploration.md`
**Points available:** 100

> Record observations during the lab, then set `status: submitted` above and ask Claude to grade it.

---

## Part 1 — Python Tutor (20 pts)

### 1.1 Binding vs copying

1. After `y = x`, how many arrows point to the list?
2. Why did `x` change when only `y` was used?
3. Why did `a` not change when `b` did?

### 1.2 Immutability

Did the original string change? Why is `t` still `"hello"`?

### 1.3 Aliasing trap

Predicted `b`:

Actual `b`:

What this teaches:

---

## Part 2 — Predict, Then Run (30 pts)

| Case | Prediction | Actual | Why (if wrong) |
|---|---|---|---|
| `int(-3.9)` | | | |
| `int("  42  ")` | | | |
| `round(2.5), round(3.5), round(-2.5)` | | | |
| `bool("False")` | | | |
| `bool("0")` | | | |
| `bool([False])` | | | |
| `True + True + True` | | | |
| `2 ** 3 ** 2` | | | |
| `-2 ** 2` | | | |
| `1 < 2 > 3` | | | |
| `not True or False` | | | |
| `1 and 2 and 3` | | | |
| `0 or "" or [] or 42` | | | |
| `0 or "" or []` | | | |

**Bitwise (2.3):**
1. What does `&` do to each bit position?
2. What is `a << 2` / `a >> 2` arithmetically?
3. Why is `~a` negative?

---

## Part 3 — Formatting (20 pts)

- [ ] `formatting_challenge.py` prints all required lines correctly.

---

## Part 4 — Converter (30 pts)

- [ ] `converter.py` passes the six verification tests.

**Notes:**



---

## Reflection

**Q1.** Why did changing `y` affect `x`, but changing `b` did not affect `a`?



**Q2.** Python refuses `"5" + 3` but accepts `1 + 1.0`. Is that a contradiction?


