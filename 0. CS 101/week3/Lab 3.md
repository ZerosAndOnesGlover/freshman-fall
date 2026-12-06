---
assessment: Lab 3
course: CS 101
component: Labs
possible: 100
score:
status: not-started
submitted:
source: "LAB 3 Stack Frames and Functions.md"
---

# CS 101 · Lab 3
## Answer Sheet

**Graded against:** `LAB 3 Stack Frames and Functions.md`
**Points available:** 100

> Record your Python Tutor observations, bug fixes, and reflection during the lab, then set `status: submitted` above and ask Claude to grade it.

---

## Part 1 — Stack Frame Visualization (30 pts)

### 1.1 Fundamental call stack

1. Number of frames when `square(3)` runs:
2. Frames bottom to top:
3. Where the value `9` goes when `square(3)` returns:
4. Does `x` in `square(3)` interfere with `sum_of_squares`? Why/why not:
5. After `sum_of_squares` returns, what happens to `sq_a` and `sq_b`?

### 1.2 Mutable default trap

1. What is printed? Why:
2. When is the default `[]` created?
3. How many times is the default `[]` created?
4. Corrected `add_item`:

```python

```

### 1.3 Return values vs print

1. Error on the `double_print` line (and why):
2. What `double_return` returns / value of `b`:
3. Why `double_return` can be used in expressions but `double_print` cannot:

---

## Part 2 — Scope Bug Hunt (20 pts)

Record each case from `scope_bugs.py`.

| Bug | Exact error/wrong behavior | Why it happens (LEGB/mutability) | Fixed code |
|---|---|---|---|
| 1 |  |  |  |
| 2 |  |  |  |
| 3 (trick question) |  |  |  |
| 4 |  |  |  |

---

## Part 3 — Text Statistics (`text_statistics.py`) (35 pts)

- [ ] `text_statistics.py` is in `week3/` and runs.
- [ ] Each function has a docstring and at least 2 `assert` tests.
- [ ] `display_report(text)` is the only function that prints.

| Function | Status / notes |
|---|---|
| `word_count` | |
| `sentence_count` | |
| `average_word_length` | |
| `longest_word` | |
| `reading_level` | |
| `display_report` | |

---

## Part 4 — Recursion Intro (`recursion_intro.py`) (15 pts)

- [ ] `power` and `sum_digits` implemented and tests pass.

**Python Tutor (factorial(5)) — deepest frame count:**

**Terminal task — largest `n` before recursion limit / explanation:**

---

## Reflection

**Q1. Why is the default `[]` evaluated once at function definition time?**

**Q2. Why is it good that only `display_report` prints?**

**Q3. When is recursion preferable? When is iteration preferable?**

---

## Grading Summary

| Item | Pts | Score | Notes |
|---|---:|---:|---|
| Part 1 Python Tutor answers | 30 | | |
| Part 2 Scope bug hunt | 20 | | |
| Part 3 `text_statistics.py` | 35 | | |
| Part 4 Recursion intro | 15 | | |
| **Total** | **100** | | |

**Grader notes:**
