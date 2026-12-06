---
assessment: Lab 2
course: PROG 101
component: Labs
possible: 20
score:
status: not-started
submitted:
source: "LAB 2 Operators Evaluation Control Flow.md"
---

# PROG 101 · Lab 2
## Answer Sheet

**Graded against:** `LAB 2 Operators Evaluation Control Flow.md`
**Points available:** 20

---

## Part 1 — Precedence (5 pts)

### 1A Parenthesis gallery

| # | Expression | Prediction | Actual | How C parenthesised it |
|---|---|---:|---:|---|
| 1 | `a & b == c` |  |  |  |
| 2 | `(a & b) == c` |  |  |  |
| 3 | `1 << 2 + 3` |  |  |  |
| 4 | `(1 << 2) + 3` |  |  |  |
| 5 | `a + b % c` |  |  |  |
| 6 | `~5` |  |  |  |
| 7 | `5 ^ 3` |  |  |  |

### 1B Compiler warnings

Which two lines warned:

Warning text:

Why these warn but `a + b % c` does not:

### 1C Division and remainder

| Expression | Prediction | Actual |
|---|---:|---:|
| `-7 / 2` |  |  |
| `-7 % 2` |  |  |
| `7 / -2` |  |  |
| `7 % -2` |  |  |

C99 rule for `%` sign:

Identity check `(a/b)*b + a%b == a` for all four:

---

## Part 2 — Undefined Behaviour (5 pts)

### 2A Sequence point

Compiler warning (verbatim):

What a sequence point is:

Why `i = i++;` has no defined meaning:

### 2B Signed overflow

Normal run output:

UBSan output:

### 2C Shifting too far

UBSan output:

Why shifting into sign bit of signed `int` is undefined:

One-character change that makes it well defined:

### 2D Why "it worked" proves nothing

(3 sentences; name the two tools from this lab.)



---

## Part 3 — Control Flow (6 pts)

### 3A Fallthrough

Predicted output for `n=1..5`:

Actual output:

Compiler error (verbatim):

What you added to make it compile without changing output:

### 3B Collatz trace (first 8 iterations)

| step | `x` before | condition / branch | `x` after |
|---:|---:|---|---:|
| 1 |  |  |  |
| 2 |  |  |  |
| 3 |  |  |  |
| 4 |  |  |  |
| 5 |  |  |  |
| 6 |  |  |  |
| 7 |  |  |  |
| 8 |  |  |  |

Final `steps`:

### 3C `do-while` vs `while`

How your program proves the difference:

One situation where `do-while` is the right choice:

---

## Part 4 — Word-count state machine (4 pts)

| Input | Expected | Your output |
|---|---|---|
| `hello world\n` | `1 2 12` |  |
| empty | `0 0 0` |  |
| `   \n` | `1 0 4` |  |
| `a\n\n\nb\n` | `4 2 6` |  |

Matches `wc`? (notes)

---
