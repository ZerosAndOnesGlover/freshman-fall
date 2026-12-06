---
assessment: PS 3
course: PROG 101
component: Problem Sets
possible: 100
score:
status: not-started
submitted:
source: "Problem Set 3.md"
---

# PROG 101 · PS 3
## Answer Sheet

**Graded against:** `Problem Set 3.md`
**Points available:** 100

> Do the work, fill in this sheet, then set `status: submitted` above and ask Claude to grade it. Put your C files in `week3/ps3/` (with a `Makefile`).

---

## Collaboration and Help

| | Which problems |
|---|---|
| **Discussed with a classmate** | |
| **Asked a TA** | |
| **Used course notes or references** | |

---

## Problem 1: Functions and Pass-by-Value (22 pts)

### 1.1 Declaration vs definition (10 pts)

### 1.2 Can the caller observe the change? (12 pts)

(a)

(b)

(c)

(d)

## Problem 2: Scope and Storage Duration (10 pts)

| Declaration | Scope | Storage duration | Initialised to |
|---|---|---|---|
| `int x;` inside a function |  |  |  |
| `static int x;` inside a function |  |  |  |
| `static int x;` at file level |  |  |  |
| `int x;` at file level |  |  |  |

## Problem 3: A Multi-File Program (40 pts)

- [ ] `week3/ps3/stats.h`, `stats.c`, `main.c`, `Makefile` present and build with `gcc -Wall -Wextra -Werror -pedantic -std=c11 -g`.

### 3.1 `stats.c` (20 pts)

Notes / evidence:

### 3.2 Include guard (6 pts)

What it protects against:

Would `stats.h` break without one? Why/why not:

### 3.3 `main.c` output (6 pts)

Expected: mean `5.000000`, variance `4.571429`, stddev `2.138090`, min `2.000000`, max `9.000000`.

Actual output:

### 3.4 Makefile dependency demo (8 pts)

Command/output for touching `stats.h`:

Command/output for touching `main.c`:

## Problem 4: Contracts and Defensive Programming (14 pts)

### 4.1 Precondition, postcondition, invariant for `stats_mean` (8 pts)

### 4.2 One condition that should be an assertion and one that should not (6 pts)

## Problem 5: Structured Programming (14 pts)

### 5.1 Böhm–Jacopini theorem (7 pts)

### 5.2 Rewrite without `goto` (7 pts)

```c

```

---

## Grading Summary

| Problem | Pts | Score | Notes |
|---|---:|---:|---|
| 1 Functions and pass-by-value | 22 | | |
| 2 Scope and storage duration | 10 | | |
| 3 Multi-file program | 40 | | |
| 4 Contracts | 14 | | |
| 5 Structured programming | 14 | | |
| **Total** | **100** | | |

**Grader notes:**
