---
assessment: PS 0
course: MATH 141
component: Problem Sets
possible: 100
score:
status: submitted
submitted: 2026-12-16
source: "Problem Set 0.md"
---

# MATH 141 · PS 0
## Answer Sheet

**Graded against:** `Problem Set 0.md`
**Points available:** 100

> Show all work. Fill in this sheet, then set `status: submitted` above and ask Claude to grade it. Leave the grading section alone: the grader fills it in.

---

## Collaboration and Help

*Required. Discussion of approaches is allowed; the written work must be your own.*

| | Which problems |
|---|---|
| **Discussed with a classmate** | None |
| **Asked a TA** | None |
| **Used course notes or references** | Week 0 lecture notes |

---

## Problem 1 — Domains (16 pts)

### (a) f(x) = √(3−x) / (x²−4)

**Working:**

Need `3 - x >= 0` because of the square root, so `x <= 3`.

Need `x^2 - 4 != 0` because of the denominator, so `x != 2` and `x != -2`.

Combining `x <= 3` with `x != -2, 2` gives the domain.

**Domain:** `(-inf, -2) U (-2, 2) U (2, 3]`

### (b) g(x) = ln(x²−5x+6)

**Working:**

Need `x^2 - 5x + 6 > 0` because the input to `ln` must be positive.

Factor: `x^2 - 5x + 6 = (x - 2)(x - 3)`.

The product `(x - 2)(x - 3)` is positive when both factors are negative (`x < 2`) or both are positive (`x > 3`).

**Domain:** `(-inf, 2) U (3, inf)`

---

## Problem 2 — Equations and Algebra for Calculus (24 pts)

### (a) √(x+5) − √(x−3) = 2

**Working:**

Domain requires `x + 5 >= 0` and `x - 3 >= 0`, so `x >= 3`.

`sqrt(x+5) - sqrt(x-3) = 2`

`sqrt(x+5) = 2 + sqrt(x-3)`

Square both sides: `x + 5 = 4 + 4sqrt(x-3) + (x - 3)`

`x + 5 = x + 1 + 4sqrt(x-3)`

`4 = 4sqrt(x-3)`

`1 = sqrt(x-3)`

`1 = x - 3`

`x = 4`

**Check:** `sqrt(4+5) - sqrt(4-3) = sqrt(9) - sqrt(1) = 3 - 1 = 2`. Correct.

**Solution:** `x = 4`

### (b) x⁴ − 5x² + 4 = 0

**Working:**

Let `y = x^2`. Then `y^2 - 5y + 4 = 0`.

Factor: `(y - 1)(y - 4) = 0`, so `y = 1` or `y = 4`.

If `x^2 = 1`, then `x = 1` or `x = -1`.

If `x^2 = 4`, then `x = 2` or `x = -2`.

**Solutions:** `x = -2, -1, 1, 2`

### (c) Rationalise (√(x+h) − √x) / h

**Simplified expression:**

`(sqrt(x+h) - sqrt(x)) / h * (sqrt(x+h) + sqrt(x)) / (sqrt(x+h) + sqrt(x))`

`= ((x+h) - x) / (h (sqrt(x+h) + sqrt(x)))`

`= h / (h (sqrt(x+h) + sqrt(x)))`

`= 1 / (sqrt(x+h) + sqrt(x))`, for `h != 0`.

**Value at h = 0:** `1 / (sqrt(x) + sqrt(x)) = 1 / (2sqrt(x))` (for `x > 0`).

---

## Problem 3 — Inequalities (16 pts)

### (a) (x²−1)/(x²−4) ≥ 0

**Sign chart or interval test:**

Factor: `((x-1)(x+1)) / ((x-2)(x+2)) >= 0`.

Critical points: `-2, -1, 1, 2` (zeros at `-1, 1`; undefined at `-2, 2`).

Test intervals:

- `x = -3`: `(8)/(5) > 0`
- `x = -1.5`: `(1.25)/(-1.75) < 0`
- `x = 0`: `(-1)/(-4) = 1/4 > 0`
- `x = 1.5`: `(1.25)/(-1.75) < 0`
- `x = 3`: `(8)/(5) > 0`

The expression is positive on `(-inf,-2)`, `(-1,1)`, and `(2,inf)`, and equals `0` at `x = -1, 1`.

**Solution in interval notation:** `(-inf, -2) U [-1, 1] U (2, inf)`

### (b) |x²−2x−3| < 5

**Working:**

`|x^2 - 2x - 3| < 5` means `-5 < x^2 - 2x - 3 < 5`.

Left side: `x^2 - 2x - 3 > -5 => x^2 - 2x + 2 > 0`. The discriminant is `(-2)^2 - 4(1)(2) = 4 - 8 = -4 < 0`, and the leading coefficient is positive, so this is true for all real `x`.

Right side: `x^2 - 2x - 3 < 5 => x^2 - 2x - 8 < 0 => (x - 4)(x + 2) < 0`.

This holds when `-2 < x < 4`.

**Solution in interval notation:** `(-2, 4)`

---

## Problem 4 — Exponential and Logarithmic Models (24 pts)

### (a) e²ˣ − 4eˣ + 3 = 0

**Working:**

Let `y = e^x`, with `y > 0`. Then `y^2 - 4y + 3 = 0`.

Factor: `(y - 1)(y - 3) = 0`, so `y = 1` or `y = 3`.

If `e^x = 1`, then `x = 0`.

If `e^x = 3`, then `x = ln(3)`.

**Solutions:** `x = 0, x = ln(3)`

### (b) ln(x+1) − ln(x−1) = 1

**Working:**

Domain: need `x + 1 > 0` and `x - 1 > 0`, so `x > 1`.

`ln(x+1) - ln(x-1) = ln((x+1)/(x-1)) = 1`

`(x+1)/(x-1) = e`

`x + 1 = e(x - 1) = ex - e`

`x + 1 + e = ex`

`e + 1 = ex - x = x(e - 1)`

`x = (e + 1)/(e - 1)`

**Domain check:** `(e + 1)/(e - 1) ≈ 2.164 > 1`, so it is valid.

**Solution:** `x = (e + 1)/(e - 1)`

### (c) Medication half-life

**(i) Find k exactly.**

`C(t) = C_0 e^(-k t)` and `C(4) = C_0 / 2`.

`C_0 e^(-4k) = C_0 / 2`

`e^(-4k) = 1/2`

`-4k = ln(1/2) = -ln(2)`

`k = (ln 2) / 4`

**(ii) Time to fall below 10 mg/L — exact and decimal:**

With `C_0 = 100`, solve `100 e^(-k t) < 10`.

`e^(-k t) < 0.1`

`-k t < ln(0.1)`

Since `k > 0`, multiplying/dividing flips the sense when dividing by `-k`; equivalently `t > -ln(0.1)/k = ln(10)/k`.

`t > ln(10) / ((ln 2)/4) = 4 ln(10) / ln(2)`

Decimal: `4 * 2.302585 / 0.693147 = 13.287712...`

So the concentration first drops below 10 mg/L after `t = 4 ln(10) / ln(2) ≈ 13.29` hours.

---

## Problem 5 — Trigonometry (20 pts)

### (a) sin(17π/3)

**Working:**

`17pi/3 = 12pi/3 + 5pi/3 = 4pi + 5pi/3`.

Since `4pi` is two full rotations, `17pi/3` is coterminal with `5pi/3`.

`5pi/3` is in quadrant IV, with reference angle `2pi - 5pi/3 = pi/3`.

Therefore `sin(5pi/3) = -sin(pi/3) = -sqrt(3)/2`.

**Exact value:** `-sqrt(3)/2`

### (b) tanθ = −3/4, θ in quadrant II

**Working:**

`tan(theta) = y/x = -3/4`. In quadrant II, `x < 0` and `y > 0`, so take `x = -4`, `y = 3`.

`r = sqrt(x^2 + y^2) = sqrt((-4)^2 + 3^2) = sqrt(16 + 9) = sqrt(25) = 5`.

`sin(theta) = y/r = 3/5`.

`cos(theta) = x/r = -4/5`.

**Exact values:** `sin(theta) = 3/5`, `cos(theta) = -4/5`

### (c) sin(2θ) = cosθ on [0, 2π)

**Working:**

`sin(2theta) = 2 sin(theta) cos(theta)`.

`2 sin(theta) cos(theta) = cos(theta)`

`2 sin(theta) cos(theta) - cos(theta) = 0`

`cos(theta) (2 sin(theta) - 1) = 0`

So either `cos(theta) = 0` or `2 sin(theta) - 1 = 0`.

`cos(theta) = 0` gives `theta = pi/2, 3pi/2` in `[0, 2pi)`.

`sin(theta) = 1/2` gives `theta = pi/6, 5pi/6` in `[0, 2pi)`.

**All solutions:** `theta = pi/6, pi/2, 5pi/6, 3pi/2`

---

## Files Submitted

- [x] `PS 0.md`

---

## Submission

| | |
|---|---|
| **Commit hash** | |

**Reflection:** Problem 4(c) took the most thought because it combined a half-life model with solving an exponential inequality; setting up `e^(-4k)=1/2` made the rest follow.

---

## Grading Summary

*Filled in by the grader.*

| | |
|---|---|
| **Score** | ___ / 100 |
| **Percent** | ___ |
| **Graded** | ___ |

**Feedback** *(for each point lost: what went wrong, why it was tempting, one follow-up question)*:
