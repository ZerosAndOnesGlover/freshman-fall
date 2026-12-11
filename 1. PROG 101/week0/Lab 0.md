---
assessment: Lab 0
course: PROG 101
component: Labs
possible: 0
score:
status: submitted
submitted: 2026-12-11
source: LAB 0 Environment Setup.md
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

| Tool | Command          | Version |
| ---- | ---------------- | ------- |
| GCC  | `gcc --version`  | 15.2.0  |
| GDB  | `gdb --version`  | 17.1    |
| Make | `make --version` | 4.4.1   |
| Git  | `git --version`  | 2.55.0  |

---

## Part 2 — Hello World and the Four Forms

### Checkpoint 1

Which of the four files are text and which are binary? Which stage produced `hello.o`?

| File           | Text or binary? | Produced by  |
| -------------- | --------------- | ------------ |
| `hello.c`      | Text            | Programmer   |
| `hello.i`      | Text            | Preprocessor |
| `hello.s`      | Text            | Compiler     |
| `hello.o`      | Binary          | Assembler    |
| `hello`        | Binary          | Linker       |
| `hello_manual` | Binary          | All stages   |

**Answer:**
`hello.o` was produced by the `Assembler`


### Checkpoint 2

Run `wc -l hello.c hello.i`. Record both numbers, then explain why `hello.i` is so much longer.

| File      | Lines |
| --------- | ----- |
| `hello.c` | 8     |
| `hello.i` | 846   |

**Explanation:**

The `hello.i` is much longer because it copies the standard library code from the header file into the code.

---

## Part 3 — A Small Program of Your Own

**File:** `sum.c`

| Test          | Command                     | Exit code | Output                         |
| ------------- | --------------------------- | --------- | ------------------------------ |
| Valid input   | `echo "7 2" \| ./sum`       | 0         | 7 + 2 = 9                      |
| Invalid input | `echo "seven two" \| ./sum` | 1         | I could not read two integers. |

### Checkpoint 3

What does `scanf` return for the second test, and why does checking its return value matter?

**Answer:**

`scanf` returned 1 because it received invalid input. Checking the return value is good, as it makes us know if our program worked correctly or not.

---

## Part 4 — Your First Makefile

**File:** `Makefile`

### Checkpoint 4

Run `make` twice in a row without changing any file. What does Make print the second time, and why?

**Answer:**

It outputs `Nothing to be done for 'all'` and that's because no file was changed, so it doesn't recompile the code.

---

## Part 5 — GDB and Git

### Checkpoint 5

What were `total`, `count`, and `average` at the breakpoint? Which value revealed the bug, and why could the compiler not catch the mistake?

| Variable  | Value at breakpoint |
| --------- | ------------------- |
| `total`   | 60                  |
| `count`   | 3                   |
| `average` | 15                  |

**Answer:**

At the break point, `total` = 60, `count` = 3, `average` = 15
The value that revealed the bug is `average`.

### Commit

| | |
|---|---|
| **Commit hash** | ed56487 |
| **Commit message** | PROG 101: Lab 0 completed (Week 0) |

**What `git log --oneline` shows:**

```text
ed56487 PROG 101: Lab 0 completed (Week 0)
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
| **Completed** | Yes |
| **Checked by** | Claude (TA) |
| **Date** | 2026-12-11 |

**Notes:** Completion-only (possible 0, excluded from the gradebook), so there is no numeric score. All deliverables verified: toolchain present; `hello` and `sum` build and run; `Makefile` builds both and cleans; `buggy.c` fixed and prints `Average: 20`; commit `ed56487`. Minor answer-sheet inaccuracies (Checkpoint 3 `scanf` return, Checkpoint 5 rationale, `hello_manual` label) do not affect completion.
