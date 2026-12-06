---
assessment: Lab 0
course: CS 101
component: Labs
possible: 100
score:
status: not-started
submitted:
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

| Check | Command | Result / version |
|---|---|---|
| Python | `python3 --version` | |
| VS Code | Python extension installed | |
| Git | `git --version` | |
| Terminal | `pwd` and `ls` | |

**Notes:**



---

## Part 2 — Git Repository

| | |
|---|---|
| **Repository root** | |
| **First commit hash** | |
| **First commit message** | |

- [ ] `.git/` exists in the repository root.
- [ ] `README.md` created.
- [ ] `.gitignore` contains `__pycache__/`.

**What I would change next time:**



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

```

### Exercise 3.2 — The REPL

| Expression | Result | Type of result |
|---|---|---|
| `10 / 3` | | |
| `10 // 3` | | |
| `10 % 3` | | |
| `int(3.9)` | | |

**One-sentence observation:** Which result surprised you, and why?



### Exercise 3.3 — Temperature Converter

**File:** `temperature.py`

**Command run:**

```bash
python3 temperature.py
```

**Output for the three required blocks:**

```text

```

**Optional absolute-zero block attempted?** Yes / No

**If yes, output:**

```text

```

### Exercise 3.4 — Calculator

**File:** `calculator.py`

| Inputs | Output to record |
|---|---|
| `17`, `5` | |
| `0`, `5` | |
| `-7`, `3` | |
| `5`, `0` | Copy the final error line here: |

**What the error line tells you:**



---

## Part 4 — Commit History

**Command run:**

```bash
git log --oneline
```

**Output:**

```text

```

---

## Part 5 — Reflection

Answer each question in two or three sentences, in your own words.

### 1. Types

What is a type? Give one example of two values with different types, and explain why `"5" + 3` fails.



### 2. Input and conversion

What does `input()` return? Why did the calculator need `float()` before doing arithmetic?



### 3. Git

Why is it useful to commit `hello.py` separately instead of making one giant “Complete lab 0” commit at the end?



### 4. Division by zero

What happened when you entered `5` and `0`? Why does the program stop instead of printing a result?



---

## Files Submitted

- [ ] `hello.py`
- [ ] `temperature.py`
- [ ] `calculator.py`
- [ ] `Lab 0.md`

---

## Grading Summary

*Filled in by the grader.*

| | |
|---|---|
| **Score** | ___ / 100 |
| **Percent** | ___ |
| **Graded** | ___ |

**Feedback** *(for each point lost: what went wrong, why it was tempting, one follow-up question)*:
