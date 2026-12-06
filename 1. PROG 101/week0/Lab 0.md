---
assessment: Lab 0
course: PROG 101
component: Labs
possible: 0
score:
status: ungraded
submitted:
source: "LAB 0 Environment Setup.md"
---

# PROG 101 · Lab 0
## Answer Sheet

**Graded against:** `LAB 0 Environment Setup.md`
**Points available:** none — completion-only, required before PS 0

> Fill in this sheet as you work, then set `status: submitted` above. Lab 0 is checked for completion, not graded.

---

## Lab Details

| | |
|---|---|
| **Date** | Monday 14 December 2026, 15:00–16:50 |
| **Duration** | 2 hours |
| **Code folder** | `week0/lab0/` |
| **Prerequisite** | PS 0 is due the next morning |

---

## Part 1 — Toolchain

| Tool | Command | Version |
|---|---|---|
| GCC | `gcc --version` | |
| GDB | `gdb --version` | |
| Make | `make --version` | |
| Git | `git --version` | |

---

## Part 2 — Hello World and the Four Forms

### Checkpoint 1

Which of the four files are text and which are binary? Which stage produced `hello.o`?

| File | Text or binary? | Produced by |
|---|---|---|
| `hello.c` | | |
| `hello.i` | | |
| `hello.s` | | |
| `hello.o` | | |
| `hello` | | |
| `hello_manual` | | |

**Answer:**



### Checkpoint 2

Run `wc -l hello.c hello.i`. Record both numbers, then explain why `hello.i` is so much longer.

| File | Lines |
|---|---|
| `hello.c` | |
| `hello.i` | |

**Explanation:**



---

## Part 3 — A Small Program of Your Own

**File:** `sum.c`

| Test | Command | Exit code | Output |
|---|---|---|---|
| Valid input | `echo "7 2" \| ./sum` | | |
| Invalid input | `echo "seven two" \| ./sum` | | |

### Checkpoint 3

What does `scanf` return for the second test, and why does checking its return value matter?

**Answer:**



---

## Part 4 — Your First Makefile

**File:** `Makefile`

### Checkpoint 4

Run `make` twice in a row without changing any file. What does Make print the second time, and why?

**Answer:**



---

## Part 5 — GDB and Git

### Checkpoint 5

What were `total`, `count`, and `average` at the breakpoint? Which value revealed the bug, and why could the compiler not catch the mistake?

| Variable | Value at breakpoint |
|---|---|
| `total` | |
| `count` | |
| `average` | |

**Answer:**



### Commit

| | |
|---|---|
| **Commit hash** | |
| **Commit message** | |

**What `git log --oneline` shows:**

```text

```

---

## Deliverables

- [ ] All tools verified (`gcc`, `gdb`, `make`, `git`)
- [ ] `hello.c` builds and prints both lines
- [ ] `hello.i`, `hello.s`, `hello.o`, and `hello_manual` produced
- [ ] `sum.c` passes both tests and prints the right exit codes
- [ ] `Makefile` builds `hello` and `sum`, and `make clean` removes them
- [ ] `buggy.c` fixed, still building clean, and printing `Average: 20`
- [ ] A Git commit containing the Lab 0 work
- [ ] Answers to Checkpoints 1–5 on this sheet

---

## Completion Check

*Filled in by the TA.*

| | |
|---|---|
| **Completed** | Yes / No |
| **Checked by** | |
| **Date** | |

**Notes:**
