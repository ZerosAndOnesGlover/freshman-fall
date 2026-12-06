---
assessment: PS 1
course: PROG 101
component: Problem Sets
possible: 100
score:
status: not-started
submitted:
source: "Problem Set 1.md"
---

# PROG 101 · PS 1
## Answer Sheet

**Graded against:** `Problem Set 1.md`
**Points available:** 100

> Do the work, fill in this sheet, then set `status: submitted` above and ask Claude to grade it.

---

## Problem 1 — Integer Types and Their Limits (20 pts)

**File:** `limits.c`

| Type | sizeof | min | max |
|---|---:|---:|---:|
| signed char | | | |
| unsigned char | | | |
| short | | | |
| unsigned short | | | |
| int | | | |
| unsigned int | | | |
| long | | | |
| long long | | | |

**`sizeof(float)` / `sizeof(double)`:**

**1.1 Formulas for n-bit two's complement:**



**1.2 Why |INT_MIN| is one larger than INT_MAX:**



**1.3 Guaranteed by C standard vs machine-specific:**



---

## Problem 2 — Two's Complement by Hand (20 pts)

### 2.1 (show bits)



### 2.2 100 + 30 (8-bit)



### 2.3 Conversions



### 2.4 Unsigned wrap vs signed overflow UB



---

## Problem 3 — Predict, Then Run (21 pts)

**File:** `predictions.c`

| Snippet | Prediction | Actual output | Explanation |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |
| 5 | | | |

**Warnings (which and why):**



---

## Problem 4 — Floating Point (24 pts)

**File:** `floats.c`

**Output notes:**



**Explanations (items 1,3,5,6):**



---

## Problem 5 — Overflow, Seen by the Sanitizer (15 pts)

**File:** `overflow.c`

### 5.1 Sanitizer report



### 5.2 `-O2` no sanitizer



### 5.3 Why `x + 1 < x` is broken / correct precondition



---
