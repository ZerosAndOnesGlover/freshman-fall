---
assessment: Quiz 0
course: CS 101
component: Quizzes
possible: 0
score:
status: ungraded
submitted: 2026-12-14
source: QUIZ 0 Orientation Self Assessment.md
---

# CS 101 · Quiz 0
## Answer Sheet

**Graded against:** `QUIZ 0 Orientation Self Assessment.md`
**Points available:** none — ungraded diagnostic

> Answer the questions first, then check the key in the handout. This sheet is not graded; use it to find gaps before Quiz 1.

---

## Conditions

Aim for 10–15 minutes. Answer without looking at your notes first.

| | |
|---|---|
| **Started** | |
| **Finished** | |

---

## Section A — Core Ideas

### A1. Algorithm

In one sentence, define an algorithm. Name three properties every algorithm must have.

**Your answer:**

An algorithm is a sequence of precise, unambiguous, and finite steps to solve a problem.

- An algorithm must be unambiguous.
- It must be finite
- It must be reproducible

### A2. REPL

What is a REPL, and why is it useful when you are learning Python?

**Your answer:**

REPL means `Read Evaluate Print Loop` and it is a terminal program used to test small code without the use of a complicated setup like an IDE, so it's useful while learning Python so we can test some language behaviors and programming constructs.

### A3. Types

What is a type? Explain why `"5" + 3` fails.

**Your answer:**

A type is a label that assists the compiler/interpreter understand what to do with data. It helps to understand how the computer interprets data and what operations can be carried out with such data.

---

## Section B — Predict and Explain

### B1. Expression outputs

| Expression | Your prediction |
| ---------- | --------------- |
| `7 / 2`    | 3.5             |
| `7 // 2`   | 3               |
| `7 % 2`    | 1               |
| `2 ** 3`   | 8               |

### B2. Result types

| Value    | Your predicted type |
| -------- | ------------------- |
| `5`      | <class 'int'>       |
| `5.0`    | <class 'float'>     |
| `"5"`    | <class 'str'>       |
| `5 == 5` | <class 'bool'>      |

### B3. The conversion error

This line raises an error. What error is it, and how would you fix it if you wanted the integer `3`?

```python
int("3.9")
```

**Your answer:**

`TypeError`
If you want the integer `3`, remove the double quotes so it can cast a float to an int, or remove the decimal part so it can cast a string to an int.

---

## Section C — Tools and the Big Picture

### C1. Git add versus git commit

What is the difference between `git add` and `git commit`? Which command shows you what has changed?

**Your answer:**

`git add` places a version of your work in the staging area ready for a commit, while `git commit` takes a record/snapshot of your work and stores it in the git history of that project.

### C2. Turing machine

In one or two sentences, what is a Turing machine, and why is it important in computer science?

**Your answer:**

A Turing machine is a hypothetical machine with infinite memory, a read/write head, and a list of basic instructions to perform actions. It is important in computer science because all computers are actual Turing machines but with finite memory, so it makes it easy to grasp the idea of how basic the instructions are in a computer.

---

## Self-Check

*Fill this in after checking the handout’s answer key.*

| Question | Correct? |
|---|---|
| A1 | Partly |
| A2 | Yes |
| A3 | Partly |
| B1 | Yes |
| B2 | Yes |
| B3 | Partly |
| C1 | Partly |
| C2 | Yes |

**Correct:** 6 / 8 (5 fully correct, 3 partial)

**What to review next:**

A3: the type explanation is right, but the question also asked why `"5" + 3` fails — it raises `TypeError` because Python will not mix a `str` with an `int`; fix with `int("5") + 3` or `"5" + str(3)`. B3: the error is `ValueError`, not `TypeError`, because `"3.9"` is not an integer literal; use `int(float("3.9"))`. A1 and C1: the standard third algorithm property is *executable/effective* (not "reproducible"), and `git status` is the command that shows what has changed. Re-read the Week 0 notes on types and conversions, then retry the quiz.
