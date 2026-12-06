---
assessment: Lab 0
course: MATH 151
component: Labs
possible: 100
score:
status: not-started
submitted:
source: "LAB 0 Truth Table Explorer.md"
---

# MATH 151 · Lab 0
## Answer Sheet

**Graded against:** `LAB 0 Truth Table Explorer.md`
**Points available:** 100 (completion checkoff)

> Do the work, fill in this sheet, then set `status: submitted` above and ask Claude to grade it. Leave the grading section alone: the grader fills it in.

---

## Lab Details

| | |
|---|---|
| **Date** | Wednesday 16 December 2026, 15:00–16:50 |
| **Duration** | 110 minutes |
| **Checkoff** | In-lab TA checkoff |
| **Covers** | Week 0 |

---

## Section 1 — Hand Calculations

### Exercise 1.1 — p ∧ (q ∨ ¬r)

| p | q | r | ¬r | q ∨ ¬r | p ∧ (q ∨ ¬r) |
|---|---|---|---|---|---|
| T | T | T | | | |
| T | T | F | | | |
| T | F | T | | | |
| T | F | F | | | |
| F | T | T | | | |
| F | T | F | | | |
| F | F | T | | | |
| F | F | F | | | |

**Rows where the formula is true:**



### Exercise 1.2 — ¬(p ∧ q) and ¬p ∨ ¬q

| p | q | p ∧ q | ¬(p ∧ q) | ¬p | ¬q | ¬p ∨ ¬q |
|---|---|---|---|---|---|---|
| T | T | | | | | |
| T | F | | | | | |
| F | T | | | | | |
| F | F | | | | | |

**Are the final columns identical?** Yes / No

**Law that explains the equivalence:**



### Exercise 1.3 — p → (q → p)

| p | q | q → p | p → (q → p) |
|---|---|---|---|
| T | T | | |
| T | F | | |
| F | T | | |
| F | F | | |

**Classification:** Tautology / Contradiction / Contingency

**One-sentence explanation:**



---

## Section 2 — Logic in the Wild

### Exercise 2.1 — Python

**Translation:**



**Simplified condition:**



**Plain English:**



### Exercise 2.2 — C

**Translation:**



**Simplified condition:**



**Plain English:**



### Exercise 2.3 — Translate Only

**Formula:**



---

## Section 3 — Truth Tables in the Python REPL

### Exercise 3.1 — p → q

| p | q | `(not p) or q` |
|---|---|---|
| T | T | |
| T | F | |
| F | T | |
| F | F | |

### Exercise 3.2 — De Morgan Check

| p | q | `(not (p and q)) == ((not p) or (not q))` |
|---|---|---|
| T | T | |
| T | F | |
| F | T | |
| F | F | |

**What “all four are True” tells you:**



### Exercise 3.3 — Counterexample

| p | q | `((not p) or q) == ((not q) or p)` |
|---|---|---|
| T | T | |
| T | F | |
| F | T | |
| F | F | |

**Counterexample row:**



**English explanation:**



---

## Section 4 — Reflection

### 1. Most surprising result



### 2. Logic and Python in one sentence



### 3. Row counts for n = 5 and n = 10



---

## Checkoff

- [ ] Completed hand truth tables for Exercises 1.1 and 1.2
- [ ] Simplified conditions for Exercises 2.1 and 2.2
- [ ] Exercise 3.2’s four `True` results, and Exercise 3.3’s counterexample explained in English

---

## Grading Summary

*Filled in by the grader.*

| | |
|---|---|
| **Score** | ___ / 100 |
| **Percent** | ___ |
| **Graded** | ___ |

**Feedback** *(for each point lost: what went wrong, why it was tempting, one follow-up question)*:
