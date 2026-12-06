---
assessment: Lab 2
course: MATH 141
component: Labs
possible: 20
score:
status: not-started
submitted:
source: "LAB 02 Continuity and Bisection.md"
---

# MATH 141 · Lab 2
## Answer Sheet

**Graded against:** `LAB 02 Continuity and Bisection.md`
**Points available:** 20

> Fill in this sheet during the lab. Leave the grading section alone: the grader fills it in.

---

## Lab Details

| | |
|---|---|
| **Date** | Friday 25 December 2026, 15:00–16:50 |
| **Duration** | 110 minutes |
| **Covers** | Week 2 (Lectures 01–03) |

---

## Part 1: Seeing the Types (5 pts)

### Question 1 (2 points)

| | Function | Type | Which definition part fails |
|---|---|---|---|
| 1A | $\dfrac{x^2-1}{x-1}$ at $x=1$ | | |
| 1B | $\dfrac1x$ at $x=0$ | | |
| 1C | piecewise $x$ / $x+1$ at $x=0$ | | |

### Question 2 (3 points)

| $k$ | $x=2/(k\pi)$ | $\sin(1/x)$ |
|---:|---|---|
| 1 | | |
| 3 | | |
| 5 | | |
| 7 | | |
| 9 | | |
| 11 | | |

**What happens to $x$:**

**What happens to $\sin(1/x)$:**

**Type of discontinuity:**

---

## Part 2: Repairing a Discontinuity (5 pts)

### Question 3 (2 points)

| $x$ | $f(x)=\dfrac{x^3-8}{x-2}$ |
|---|---|
| 1.9 | |
| 1.99 | |
| 1.999 | |
| 2.001 | |
| 2.01 | |
| 2.1 | |

**Conjectured limit as $x\to 2$:**

### Question 4 (3 points)

**Factorization/confirmation:**

**Continuous extension $\tilde f(x)$:**

**Why cancelling $x-2$ is legitimate in the limit but not at $x=2$:**

---

## Part 3: Bisection in Code (10 pts)

### Question 5 (4 points)

**Condition used in `if`:**

**Why this condition uses the IVT:**

| Step | a | b | m | f(m) |
|---:|---:|---:|---:|---:|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |
| 6 | | | | |
| 7 | | | | |
| 8 | | | | |

### Question 6 (3 points)

**Root (final midpoint, 6 decimal places):**

**Number of steps:**

### Question 7 (3 points)

| $\varepsilon$ | Steps from program | $\lceil\log_2(1/\varepsilon)\rceil$ | Match? |
|---|---:|---:|---|
| $10^{-4}$ | | | |
| $10^{-6}$ | | | |
| $10^{-10}$ | | | |

**Conclusion:**

---

## Files to Save

- `Lab 2.md` (this sheet)
- `lab02.py` (your program)

---

## Grading Summary

| Item | Pts | Score | Notes |
|---|---:|---:|---|
| Part 1 — types classified with evidence | 5 | | |
| Part 2 — repair, with cancellation justified | 5 | | |
| Part 3 — bisection, with step counts checked | 10 | | |
| **Total** | **20** | | |

**Grader notes:**
