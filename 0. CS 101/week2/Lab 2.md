---
assessment: Lab 2
course: CS 101
component: Labs
possible: 100
score:
status: not-started
submitted:
source: "LAB 2 Debugging and Loops.md"
---

# CS 101 · Lab 2
## Answer Sheet

**Graded against:** `LAB 2 Debugging and Loops.md`
**Points available:** 100

> Record your tracing, bug fixes, and loop work during the lab, then set `status: submitted` above and ask Claude to grade it.

---

## Part 1 — Tracing by Hand (20 pts)

### 1.1 Factorial trace (10 pts)

| Iteration | `i` before | `result` before | `result` after | `i` after |
|---|---:|---:|---:|---:|
| 1 |  |  |  |  |
| 2 |  |  |  |  |
| 3 |  |  |  |  |

**Bug found:**

**What the starting value must be (and why, using the invariant):**

### 1.2 Nested-loop trace (10 pts)

| outer `i` | inner `j` | `total` before | `total` after |
|---:|---:|---:|---:|
|  |  |  |  |

**Printed value:**

**What is being added up for each `i`:**

---

## Part 2 — Print-Debugging (30 pts)

Record each bug you fixed in `debug_exercise.py`.

| Bug | What you printed / observed | Wrong line (what it did) | Fix | Bug class |
|---|---|---|---|---|
| 1 |  |  |  |  |
| 2 |  |  |  |  |
| 3 |  |  |  |  |
| 4 |  |  |  |  |
| 5 |  |  |  |  |

---

## Part 3 — Loops to Write (35 pts)

- [ ] `loops.py` is in `week2/` and runs.

| Check | Expected | Your output |
|---|---|---|
| 3.1(a) `n = 1` | `0` steps |  |
| 3.1(a) `n = 6` | `8` steps |  |
| 3.1(a) `n = 27` | `111` steps |  |
| 3.1(b) `1..20` | start `18`, `20` steps |  |
| 3.2 primes up to 30 | `[2, 3, 5, 7, 11, 13, 17, 19, 23, 29]` |  |
| 3.2 count up to 100 | `25` |  |
| 3.2 gaps up to 30 | `[1, 2, 2, 4, 2, 4, 2, 4, 6]` |  |

---

## Part 4 — Invariant Comments (15 pts)

- [ ] Invariant comment written above loop 3.1(a).
- [ ] Invariant comment written above loop 3.2.

Paste or point to your two invariant comments here:



---

## Reflection

**Q1.** Classify each of the five bugs: wrong initialisation, wrong condition/bound, wrong update, or wrong accumulation.



**Q2.** Bug 4 started `largest` at `0`. Which invariant did that break, and what start value restores it?


