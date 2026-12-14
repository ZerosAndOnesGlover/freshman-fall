---
assessment: Quiz 0
course: MATH 151
component: Quizzes
possible: 0
score:
status: ungraded
submitted: 2026-12-14
source: QUIZ 0 Diagnostic.md
---

# MATH 151 · Quiz 0
## Answer Sheet

**Graded against:** `QUIZ 0 Diagnostic.md`
**Points available:** none — ungraded diagnostic

> Answer the questions first, then check the key. This sheet is not graded; use it to find gaps before Quiz 1.

---

## Conditions

Aim for 10–15 minutes. Answer without looking at your notes first.

| | |
|---|---|
| **Started** | 2026-12-13 |
| **Finished** | 2026-12-13 |

---

## Section A — Core Ideas

### A1. Proposition

In one sentence, define a proposition. Give one example that is a proposition and one example that is not.

**Your answer:**

A proposition is a declarative sentence that is either true or false, but not both. Example (proposition): "2 + 2 = 4." Not a proposition: "Close the door." (a command; it has no truth value).

### A2. The five connectives

Write the truth condition for `p → q` (when is it false?). Why are the rows where `p` is false counted as true?

**Your answer:**

`p → q` is false only when `p` is true and `q` is false. The rows where `p` is false are counted as true (vacuously true) because the implication only promises that `q` holds when `p` holds; when `p` is false, there is no promise to break.

### A3. Tautology, contradiction, contingency

Define each term in one sentence.

**Your answer:**

A tautology is a formula that is true for every possible assignment of truth values to its variables. A contradiction is a formula that is false for every possible assignment. A contingency is a formula that is true for some assignments and false for others.

---

## Section B — Predict and Compute

### B1. Truth values

Let `p` be true, `q` be false, and `r` be true. Evaluate each formula.

| Formula | Your value |
|---|---|
| `¬p ∨ q` | `F` (¬T ∨ F = F ∨ F = F) |
| `p ∧ ¬q` | `T` (T ∧ ¬F = T ∧ T = T) |
| `p → q` | `F` (T → F = F) |
| `q → p` | `T` (F → T = T) |
| `(p ∧ q) → r` | `T` ((T ∧ F) → T = F → T = T) |

### B2. Classification

Classify each formula as a tautology, contradiction, or contingency.

| Formula | Your classification |
|---|---|
| `p ∨ ¬p` | Tautology (Excluded Middle) |
| `p ∧ ¬p` | Contradiction |
| `p → q` | Contingency |

### B3. Logical equivalence

State the law name that justifies each equivalence.

| Equivalence | Law |
|---|---|
| `¬(p ∧ q) ≡ ¬p ∨ ¬q` | De Morgan's Law |
| `p → q ≡ ¬p ∨ q` | Conditional Equivalence (Implication Law) |
| `¬(¬p) ≡ p` | Double Negation |

---

## Section C — Translation

### C1. English to logic

Let `p` = "the input is valid" and `q` = "the program runs". Translate: "The program runs only if the input is valid."

**Your answer:**

`q → p`. ("Only if" introduces the necessary condition: the program runs only if the input is valid means running implies the input is valid.)

### C2. Logic to English

Let `p` = "the input is valid" and `q` = "the program runs". Translate `¬q → ¬p` into a clear English sentence.

**Your answer:**

"If the program does not run, then the input is not valid." (This is the contrapositive of `q → p` and is logically equivalent to it.)

---

## Self-Check

*Fill this in after checking the answer key.*

| Question | Correct? |
|---|---|
| A1 | Yes |
| A2 | Yes |
| A3 | Yes |
| B1 | Yes |
| B2 | Yes |
| B3 | Yes |
| C1 | Yes |
| C2 | Yes |

**Correct:** 8 / 8

**What to review next:**

All correct. Before Quiz 1, drill the "only if / if / unless / necessary / sufficient" translations and be ready to build a full 3-variable truth table by hand.
