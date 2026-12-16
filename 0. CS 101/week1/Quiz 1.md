---
assessment: Quiz 1
course: CS 101
component: Quizzes
possible: 10
score: 10
status: graded
submitted: 2026-12-16
source: QUIZ 1 Week 1 Wednesday.md
---

# CS 101 · Quiz 1
## Answer Sheet

**Graded against:** `QUIZ 1 Week 1 Wednesday.md`
**Points available:** 10 (formative)

> Closed book, closed notes. 10 minutes.

---

## Q1 (2 pts) — Falsy values

Circle/mark falsy values: `0  1  ""  "False"  []  [0]  None  False  0.0`

**Answer:** `0`, `""`, `[]`, `None`, `False`, `0.0`

## Q2 (2 pts)

Line 3 output: `555`

Line 4 output or error: `TypeError` — cannot concatenate `str` and `int`.

## Q3 (2 pts)

(a) `2 ** 3 ** 2` = `512`

(b) `10 // 3 + 10 % 3` = `4`

## Q4 (2 pts)

A Turing Machine consists of an infinite **tape**, a read/write **head**, and a finite set of **states**.

The Halting Problem: given any program P and input I, will P **halt (terminate)**? Turing proved this is **undecidable**.

## Q5 (2 pts)

Difference between `==` and `is`:

`==` compares values; `is` compares object identity, meaning whether two names refer to the same object.

When to use `is` instead of `==`:

Use `x is None` to check whether `x` refers to the single `None` object.

---

## Grading Summary

*Filled in by the grader.*

| | |
|---|---|
| **Score** | 10 / 10 |
| **Percent** | 100% |
| **Graded** | 2026-12-16 |

**Feedback** *(for each point lost: what went wrong, why it was tempting, one follow-up question)*:

Full marks. All five answers match the instructor key: the falsy values, string repetition followed by a `TypeError`, right-associative exponentiation and the integer operators, the Turing Machine components and undecidability of the Halting Problem, and the value-versus-identity distinction with the `x is None` idiom.

