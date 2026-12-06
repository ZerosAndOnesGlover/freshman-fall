---
assessment: PS 4
course: CS 101
component: Problem Sets
possible: 100
score:
status: not-started
submitted:
source: "PS 4 Recursion.md"
---

# CS 101 · PS 4
## Answer Sheet

**Graded against:** `PS 4 Recursion.md`
**Points available:** 100

> Do the work, fill in this sheet, then set `status: submitted` above and ask Claude to grade it. Put your Python work in `ps4.py` in this same `week4/` folder.

---

## Collaboration and Help

| | Which problems |
|---|---|
| **Discussed with a classmate** | |
| **Asked a TA** | |
| **Used course notes or references** | |

---

## Part A — Written Questions (30 pts)

### A1: The Three Laws (8 pts)

**(a)**

**(b)**

**(c)**

**(d)**

### A2: Recursion Trees (8 pts)

Recurrence `T(n)`:

`T(0)=` `T(-1)=`

`T(1)..T(4)`:

Tree for `T(2)` (or attached image/ASCII):

### A3: Proofs by Induction (14 pts)

**(a) `triangle(n)`**

**(b) `fast_power(b, n)`**

---

## Part B — Python (`ps4.py`) (70 pts)

> Implement the required functions in `ps4.py` with docstrings (base case + recursive case) and at least two `assert` tests each.

### B1: Warm-up (10 pts)

- [ ] `factorial(n)`
- [ ] `sum_digits(n)`

### B2: Recursion on Lists (15 pts)

- [ ] `flatten(lst)`
- [ ] `deep_max(lst)`

### B3: Recursion on Strings (10 pts)

- [ ] `is_palindrome(s)`
- [ ] `count_substring(s, sub)`

### B4: Classic Recursive Algorithms (20 pts)

- [ ] `binary_search(lst, target, lo, hi)`
- [ ] `hanoi(n, source, spare, target)` (returns move list)

### B5: Divide and Conquer / Challenge (15 pts)

- [ ] `power_set(lst)`
- [ ] Challenge (optional/if assigned):

---

## Self-check

- [ ] `python3 ps4.py` runs without errors
- [ ] Every function has base case + recursive case in docstring
- [ ] At least two `assert` tests per function
- [ ] No dictionaries/memoization used
- [ ] No forbidden built-ins beyond what assignment allows
