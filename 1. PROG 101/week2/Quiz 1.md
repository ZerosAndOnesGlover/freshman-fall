---
assessment: Quiz 1
course: PROG 101
component: Quizzes
possible: 20
score: 8
status: graded
submitted: 2026-12-24
source: QUIZ 1.md
---

# PROG 101 · Quiz 1
## Answer Sheet

**Graded against:** `QUIZ 1.md` (Week 2, Tuesday; covers Week 1 material)
**Points available:** 20

---

## Section A — Multiple Choice (2 pts each)

1. `(B) 8`
2. `(C) -2`
3. `(B) 0`
4. `(D) Both A and C`
5. `(C) 3 and -3`

## Section B — Short Answer (2 pts each)

6. Output:  `-3 -1`

Rule for sign of `%`: The sign of the divisor is used.

7. Output: `1`

Why: `C represent booleans as either 0 or 1`

8. Reason: 

Instead:

9. `(unsigned char)300` =
`(signed char)200` =

Defined exactly:

Implementation-defined:

10. Line 1: `1`

Reason: The operator carries out integer division, since it involve two `int`s

Line 2: `1.66666666667`

Reason: Normal division is carried out but it truncates at a point due to limited memory

Line 3: `2`

Reason: The remainder ofter integer division is `2`

---

## Grading Summary

*Filled in by the grader.*

| | |
|---|---|
| **Score** | 8 / 20 |
| **Percent** | 40.0% |
| **Graded** | 2026-12-24 |

**Feedback** *(for each point lost: what went wrong, why it was tempting, one follow-up question)*:

- **Q3 (0/2):** Unsigned arithmetic wraps modulo 2³², so `0u - 1` is `UINT_MAX = 4294967295`, not `0`. It is tempting to treat `0 - 1` like ordinary signed subtraction or to assume unsigned cannot go below zero; the whole point of modular arithmetic is that it wraps to the largest unsigned value. Follow-up: what does `UINT_MAX + 1u` print with `%u`, and is either operation undefined?
- **Q4 (0/2):** Signed overflow `INT_MAX + 1` is undefined behaviour, while both `UINT_MAX + 1` (A) and `0u - 1` (C) are defined modular wraps. It is tempting to lump all "overflow" together as UB, but C treats signed and unsigned overflow differently. Follow-up: why is the compiler allowed to delete a check like `if (x + 1 < x)` when `x` is a signed `int`?
- **Q6 (-1, 1/2):** The output `-3 -1` is right, but the rule is backwards: `%` takes the sign of the **dividend**, not the divisor (`-7 = (-3)*2 + (-1)`). It is tempting to copy the divisor's sign from Python's floor division, where `-7 // 2` is `-4` and `-7 % 2` is `1`. Follow-up: what are `7 / -2` and `7 % -2` in C?
- **Q7 (0/2):** Both the output and the reason are wrong. Before `a < b`, the signed `-1` is converted to `unsigned int` (4294967295) by the usual arithmetic conversions, so `4294967295 < 1` is `0`. Saying "C represents booleans as 0 or 1" describes the result type, not why `a < b` is false. Follow-up: why does C convert `-1` to a huge positive number rather than comparing `-1 < 1` directly?
- **Q8 (0/2):** Both blanks were left empty. Neither `0.1` nor `0.2` is exactly representable in binary floating point, so their rounded sum differs from the double nearest `0.3`; compare with a tolerance such as `fabs((0.1 + 0.2) - 0.3) < 1e-9`. Follow-up: why is `==` unreliable for comparing most decimal fractions in `double`?
- **Q9 (0/2):** All four blanks were left empty. `(unsigned char)300` reduces modulo 256 to `44`, and `(signed char)200` is implementation-defined (`-56` on GCC/x86-64); conversion to an unsigned type is defined exactly, while out-of-range conversion to a signed type is implementation-defined. Follow-up: what does `(unsigned char)-1` evaluate to, and why is that one defined exactly?
- **Q10 (-1, 1/2):** All three printed values are right, and the reasons for lines 1 and 3 are right, but the reason for line 2 is wrong: the `(double)a` cast makes the division floating point (not "normal division truncated due to limited memory"), and `%f` prints six digits after the decimal point, giving `1.666667`. It is tempting to blame limited memory for the rounded digits, but the cast changes which division happens, and the rounding comes from the output format. Follow-up: what would `(double)(a / b)` print, and why does putting the cast outside the division change the result?
