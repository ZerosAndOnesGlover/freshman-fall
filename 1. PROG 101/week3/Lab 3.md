---
assessment: Lab 3
course: PROG 101
component: Labs
possible: 20
score:
status: not-started
submitted:
source: "LAB 3 Functions Callstack Multifile.md"
---

# PROG 101 · Lab 3
## Answer Sheet

**Graded against:** `LAB 3 Functions Callstack Multifile.md`
**Points available:** 20

> Record your outputs and answers during the lab, then set `status: submitted` above and ask Claude to grade it. Put your C files in `week3/lab3/`.

---

## Part 1: Making the Call Stack Visible (5 pts)

### 1A Frames have addresses

Four addresses:

1. Do addresses increase or decrease as calls nest?
2. Difference between consecutive frames / what is stored besides the local:
3. Same addresses on two runs? Explain:

### 1B The same picture in GDB

Paste `backtrace` output:

How each line corresponds to an address from 1A:

## Part 2: Pass-by-Value and Storage Duration (5 pts)

### 2A Pass-by-value, proved by address

Output:

Explanation using the two addresses:

### 2B `static` changes the lifetime, not the scope

Observed output/behavior:

Explanation:

## Part 3: A Multi-File Library (6 pts)

- [ ] `week3/lab3/` contains the multi-file program and builds cleanly.

Notes / evidence:

## Part 4: First Bug Pointers Make Possible (4 pts)

Notes / evidence:

## Reflection

What did the addresses/GDB show you about function calls that the C source code does not show directly?

---

## Grading Summary

| Item | Pts | Score | Notes |
|---|---:|---:|---|
| Part 1 Call stack | 5 | | |
| Part 2 Pass-by-value/storage duration | 5 | | |
| Part 3 Multi-file library | 6 | | |
| Part 4 Pointer bug | 4 | | |
| **Total** | **20** | | |

**Grader notes:**
