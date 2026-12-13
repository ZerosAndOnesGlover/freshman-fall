---
assessment: Lab 0
course: CS 101
component: Labs
possible: 100
score: 100
status: graded
submitted: 2026-12-13
source: "LAB 0 Environment Setup.md"
---

# CS 101 · Lab 0
## Answer Sheet

**Graded against:** `LAB 0 Environment Setup.md`
**Points available:** 100

> Do the work, fill in this sheet, then set `status: submitted` above and ask Claude to grade it. Leave the grading section alone: the grader fills it in.

---

## Lab Details

| | |
|---|---|
| **Date** | Tuesday 15 December 2026, 15:00–16:50 |
| **Duration** | 2 hours |
| **Checkoff** | In-lab TA checkoff |
| **Code folder** | `week0/` |

---

## Part 1 — Installation Verification

Record the result of each check. If something fails, write what you tried and who helped.

| Check    | Command                    | Result / version                                                                                                                                                                                         |
| -------- | -------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Python   | `python3 --version`        | installed / 3.14.2                                                                                                                                                                                       |
| VS Code  | Python extension installed | installed / 3.14.2                                                                                                                                                                                        |
| Git      | `git --version`            | installed / 2.55.0                                                                                                                                                                                       |
| Terminal | `pwd` and `ls`             | /home/adebayo-glover/Documents/1. Academics/0. Computer Science and Engineering (B.Sc)/5. Academic Registry/4. Submissions/Year1 Freshman/Fall/0. CS 101/week0<br><br>'Lab 0.md'  'Quiz 0.md'   practice |

**Notes:**



---

## Part 2 — Git Repository

| | |
|---|---|
| **Repository root** | `5. Academic Registry/4. Submissions/Year1 Freshman/Fall/` |
| **First commit hash** | `9c8f736` |
| **First commit message** | Start fresh: repository reset with no submitted answers |

- [x] `.git/` exists in the repository root.
- [x] `README.md` created.
- [x] `.gitignore` contains `__pycache__/`.

**What I would change next time:**

I would create `.gitignore` before running any Python, so `__pycache__/` never shows up in `git status`, and I would commit each program as soon as it works instead of saving them all for one commit.

---

## Part 3 — Programs

### Exercise 3.1 — Hello, World!

**File:** `hello.py`

**Command run:**

```bash
python3 hello.py
```

**Output:**

```text
Hello, World!
My name is Adebayo.
I am beginning my study of Computer Science.
```

### Exercise 3.2 — The REPL

| Expression | Result | Type of result |
|---|---|---|
| `10 / 3` | `3.3333333333333335` | `float` |
| `10 // 3` | `3` | `int` |
| `10 % 3` | `1` | `int` |
| `int(3.9)` | `3` | `int` |

**One-sentence observation:** Which result surprised you, and why?

I was surprised that `10 / 3` gives a long decimal while `10 // 3` gives a plain `3`, because `/` always returns a float and `//` returns an integer.

### Exercise 3.3 — Temperature Converter

**File:** `temperature.py`

**Command run:**

```bash
python3 temperature.py
```

**Output for the three required blocks:**

```text
=== Temperature Converter ===

Boiling point of water:
  100.0°C = 212.00°F = 373.15K

-40 degrees:
  -40.0°C = -40.00°F = 233.15K

Human body temperature:
  98.6°F = 37.00°C = 310.15K
```

**Optional absolute-zero block attempted?** Yes

**If yes, output:**

```text
Absolute zero:
  -273.15°C = -459.67°F = 0.00K
```

### Exercise 3.4 — Calculator

**File:** `calculator.py`

| Inputs | Output to record |
|---|---|
| `17`, `5` | Sum `22.0`, Difference `12.0`, Product `85.0`, Power `1419857.0`, Quotient `3.400000`, Floor div `3.0`, Remainder `2.0` |
| `0`, `5` | Sum `5.0`, Difference `-5.0`, Product `0.0`, Power `0.0`, Quotient `0.000000`, Floor div `0.0`, Remainder `0.0` |
| `-7`, `3` | Sum `-4.0`, Difference `-10.0`, Product `-21.0`, Power `-343.0`, Quotient `-2.333333`, Floor div `-3.0`, Remainder `2.0` |
| `5`, `0` | Copy the final error line here: `ZeroDivisionError: division by zero` |

**What the error line tells you:**

Python cannot divide by zero, so it stops the program when it reaches the quotient line (`a / b`). The sum, difference, product, and power have already printed; guarding against zero needs `if`, which is a Week 2 topic.

---

## Part 4 — Commit History

**Command run:**

```bash
git log --oneline
```

**Output:**

```text
70683d8 Week 0 Lab: Complete environment setup and first programs
0864cca Week 0 Lab: Add hello world program
5c76e0c PROG 101: Record TA completion check for Lab 0
03eb7b5 PROG 101: Record Lab 0 commit hash
ed56487 PROG 101: Lab 0 completed (Week 0)
e389a6c Submit and grade CS 190 Prep 0
8096f22 Record PHYS 141 Lab 0 submission hash
20644bc Submit and grade PHYS 141 Lab 0
```

---

## Part 5 — Reflection

Answer each question in two or three sentences, in your own words.

### 1. Types

What is a type? Give one example of two values with different types, and explain why `"5" + 3` fails.

A type is the kind of value something is, and it decides which operations are allowed. `"5"` is a string while `3` is an integer, so `"5" + 3` raises a `TypeError`: Python will not silently mix a string and a number. I would need an explicit conversion such as `int("5") + 3`.

### 2. Input and conversion

What does `input()` return? Why did the calculator need `float()` before doing arithmetic?

`input()` always returns a string, even when the user types digits. The calculator needed `float()` so that `a` and `b` became numbers; without it, `a + b` would join text instead of adding. `float()` also allows decimal input like `2.5`.

### 3. Git

Why is it useful to commit `hello.py` separately instead of making one giant “Complete lab 0” commit at the end?

Small commits are easier to undo and understand. If `hello.py` is committed on its own and later breaks, I can revert just that change without losing `temperature.py` and `calculator.py`, and the history shows what I did at each step.

### 4. Division by zero

What happened when you entered `5` and `0`? Why does the program stop instead of printing a result?

With `5` and `0`, Python raised `ZeroDivisionError` after printing the sum, difference, product, and power. There is no number that multiplied by zero gives five, so the division cannot produce a result and the program stops. Guarding against zero needs `if`, a Week 2 topic.

---

## Files Submitted

- [x] `hello.py`
- [x] `temperature.py`
- [x] `calculator.py`
- [x] `Lab 0.md`

---

## Grading Summary

*Filled in by the grader.*

| | |
|---|---|
| **Score** | 100 / 100 |
| **Percent** | 100 |
| **Graded** | 2026-12-13 |

**Feedback** *(for each point lost: what went wrong, why it was tempting, one follow-up question)*:

Full marks. All three programs run and match the expected output, including the optional absolute-zero block; the REPL table, all four calculator cases, and the division-by-zero explanation are correct. One tiny nit, no points lost: the VS Code row lists the Python version (3.14.2) instead of the extension's version, but that does not affect checkoff.
