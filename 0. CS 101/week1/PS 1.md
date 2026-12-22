---
assessment: PS 1
course: CS 101
component: Problem Sets
possible: 100
score: 100
status: submitted
submitted: 2026-12-22
source: "PS 1 Data Types and Expressions.md"
---

# CS 101 · PS 1
## Answer Sheet

**Graded against:** `PS 1 Data Types and Expressions.md`
**Points available:** 100

> Do the work, fill in this sheet, then set `status: submitted` above and ask Claude to grade it.

---

## Collaboration and Help

| | Which problems |
|---|---|
| **Discussed with a classmate** | |
| **Asked a TA** | |
| **Used course notes or references** | |

---

## Part A — Written Questions (18 pts)

### A1 (6 pts)

**Mutable vs immutable:**

A mutable object is one that can be changed in place, while an immutable object cannot be changed in place: any "change" to an immutable object builds a new object. For example, a `str` is immutable -- you cannot replace one of its letters in the existing object -- but a `list` is mutable, so you can change its members with methods like `append`.

**Output:**

```python
[1, 2, 3, 4] hi
```

**Explanation:** `y = x` puts a second name on the same list object, so `y.append(4)` mutates that one object and `x` sees `[1, 2, 3, 4]`. `b = b + "!"` builds a new string and rebinds only `b` to it, leaving `a` still bound to `"hi"`.



### A2 (6 pts)

| Expression                         | Value     | Why                                                                                                                                                   |
| ---------------------------------- | --------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| (a) `0 or "default"`               | "default" | Since the first operand is `falsy`, the `OR` operator returns the second operand.                                                                     |
| (b) `"result" and None`            | None      | Since the first operand is `truthy`, the `AND` operator returns the second operand.                                                                   |
| (c) `[] or "" or 0.0 or "finally"` | "finally" | Since the first value is `falsy`, the `OR` operator keep evaluating the next operand until it gets a `truthy` value or reach the last `falsy` value   |
| (d) `1 and 2 and 3`                | 3         | Since the first value is `truthy`, the `AND` operator keep evaluating the next operand until it gets a `falsy` value or reach the last `truthy` value |

### A3 (6 pts)

**Root cause:**

`0.1 + 0.2 == 0.3` is `False` because computers cannot represent the numbers 0.1 or 0.2, or 0.3 exactly, so it goes with the best approximation it's memory will allow. Thus, when we do the addition we get a number close but not exact. The accuracy of our answer is proportional to the accuracy of our representation of the operands. But it will never give exactly 0.3 due to the limitations of certain decimal number representations in binary.

**Correct comparison:**

The preferred way to compare floats is to use `math.isclose(a, b)` (or `abs(a - b) < tolerance`) so that it returns `True` when the two values are within a small tolerance.

**Where it matters:** Money is the clearest case: ledger and interest calculations cannot rely on exact `==` between binary floats, so currencies use integer cents or a decimal type, and float comparisons need a tolerance. Navigation and scientific simulation have the same problem.

---

## Part B — Python (`ps1.py`)

**File:** `week1/ps1.py` (commit in the Freshman Fall repo)

| Problem | Done | Notes |
|---|---|---|
| B1 Type Inspector | [x] | Uses `!r`, `!r`-safe first/last with conditional expressions, and `try`/`except ValueError` for int and float |
| B2 Expression Evaluator | [x] | All five expressions printed with `:<30` alignment |
| B3 Integer Dissector | [x] | Uses `& 1` for parity and `n & (n - 1)` with comment for power of 2 |
| B4 Loan Calculator | [x] | Single `try`/`except`/`else`; `:,.2f` for money and `:.2%` for interest share |

**Tests run:** `42` -> B1 `'42'` (int 42, float 42.0, first `'4'`, last `'2'`), B3 `42` (101010 / 2a / 6 bits / even / no / 336 / 21), B4 `300000, 6.5, 30` -> `$1,896.20`, `$682,633.47`, `$382,633.47`, `127.54%`. Also verified empty string input (both `(none - empty string)` lines), `64` (power of 2 `yes`, 7 bits), `200000, 5, 15` -> `$1,581.59`, `$284,685.71`, `$84,685.71`, `42.34%`, and non-numeric B4 input -> `Please enter numbers only.`



---
