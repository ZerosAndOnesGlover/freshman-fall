---
assessment: Lab 1
course: CS 101
component: Labs
possible: 100
score: 100
status: submitted
submitted: 2026-12-22
source: LAB 1 Type Exploration.md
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
   Two.
2. Why did `x` change when only `y` was used?
   `x` changed because the two variables point to the same object.
3. Why did `a` not change when `b` did?
   `a` didn't change because the values they both bind to is an int, which is immutable, so an update on `b` actually binds `b` to another object.

### 1.2 Immutability

Did the original string change? Why is `t` still `"hello"`?

No, the original string does not change because strings are immutable. `t` is still `"hello"` because when `s` updated to the uppercase it binds to another object, leaving `t` as the only variable bounded to the `"hello"` object.

### 1.3 Aliasing trap

Predicted `b`: `[[1, 2, 3, 4], [1, 2, 3, 4], [1, 2, 3, 4]]`

Actual `b`: `[[1, 2, 3, 4], [1, 2, 3, 4], [1, 2, 3, 4]]`

What this teaches: `b` holds three references to the same list object `a`, not three separate copies. When `a` was mutated with `append(4)`, every position in `b` showed the change because they all point to that one list.

---

## Part 2 — Predict, Then Run (30 pts)

| Case | Prediction | Actual | Why (if wrong) |
|---|---|---|---|
| `int(-3.9)` | `-3` | `-3` |  |
| `int("  42  ")` | `42` | `42` |  |
| `round(2.5), round(3.5), round(-2.5)` | `2, 4, -2` | `2 4 -2` | Python uses banker's rounding for ties: it rounds halves to the nearest even number. |
| `bool("False")` | `True` | `True` | The string is non-empty, so it is truthy even though its text says `"False"`. |
| `bool("0")` | `True` | `True` | `"0"` is a non-empty string, not the number zero. |
| `bool([False])` | `True` | `True` | The list is non-empty; Python checks container length, not the value inside. |
| `True + True + True` | `3` | `3` | `True` behaves like `1` in arithmetic (`False` behaves like `0`). |
| `2 ** 3 ** 2` | `512` | `512` | `**` is right-associative, so this is `2 ** (3 ** 2) = 2 ** 9`. |
| `-2 ** 2` | `-4` | `-4` | `**` has higher precedence than unary `-`, so this is `-(2 ** 2)`. |
| `1 < 2 > 3` | `False` | `False` | Chained comparison means `1 < 2 and 2 > 3`, which is `True and False`. |
| `not True or False` | `False` | `False` | `not` runs first: `(not True) or False` becomes `False or False`. |
| `1 and 2 and 3` | `3` | `3` | `and` returns the first falsy value or the last value if all are truthy. |
| `0 or "" or [] or 42` | `42` | `42` | `or` returns the first truthy value it finds. |
| `0 or "" or []` | `[]` | `[]` | All values are falsy, so `or` returns the last value. |

**Bitwise (2.3):**
1. What does `&` do to each bit position? It compares the bits in the same position and produces `1` only when both bits are `1`; otherwise it produces `0`.
2. What is `a << 2` / `a >> 2` arithmetically? `a << 2` shifts bits left by 2 places, which multiplies by `2**2 = 4` (180 -> 720). `a >> 2` shifts bits right by 2 places, which does integer division by 4 (180 -> 45).
3. Why is `~a` negative? `~` flips every bit. In Python's two's-complement integer representation, flipping all bits of `a` gives `-a - 1`, so `~180` is `-181`.

---

## Part 3 — Formatting (20 pts)

- [x] `formatting_challenge.py` prints all required lines correctly.

---

## Part 4 — Converter (30 pts)

- [x] `converter.py` passes the six verification tests.

**Notes:** Created `formatting_challenge.py` and `converter.py` in this week's submission folder. Verified formatting output matches the required lines, and `converter.py` passed the six checks (`42`, `100`, `-40`, `0`, `1`, `abc`).

---

## Reflection

**Q1.** Why did changing `y` affect `x`, but changing `b` did not affect `a`?

`x` and `y` were two names bound to the same list object, so mutating the list through `y` changed the one object both names pointed to. `a` and `b` started as names for the same `int`, but `int` values are immutable; `b = b + 1` did not change the original object, it rebound `b` to a new object with value `11`, leaving `a` still bound to `10`.

**Q2.** Python refuses `"5" + 3` but accepts `1 + 1.0`. Is that a contradiction?

No. `"5" + 3` mixes `str` and `int`, and Python does not guess whether to do text concatenation or numeric addition, so it raises a `TypeError`. `1 + 1.0` is different because both values are numbers; Python applies numeric promotion, converts the `int` to `float`, and safely computes `2.0`.


