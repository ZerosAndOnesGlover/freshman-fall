---
assessment: PS 0
course: PROG 101
component: Problem Sets
possible: 100
score:
status: not-started
submitted:
source: "Problem Set 0.md"
---

# PROG 101 · PS 0
## Answer Sheet

**Graded against:** `Problem Set 0.md`
**Points available:** 100

> Do the work, fill in this sheet, then set `status: submitted` above and ask Claude to grade it. Leave the grading section alone: the grader fills it in.

---

## Collaboration and Help

*Required. Discussion of co/* hello.c */
#include <stdio.h>

int main(void) {
    printf("Hello, world!\n");
    return 0;
}ncepts is allowed; code must be written independently.*

| | Which problems |
|---|---|
| **Discussed with a classmate** | |
| **Asked a TA** | |
| **Used course notes or references** | |

---

## Problem 1 — The Pipeline on Your Own Program (30 pts)

**File:** `pipeline_report.md`

### 1.1 Build and run (5 pts)

**Command run:**

```bash
gcc -Wall -Wextra -Werror -pedantic -std=c11 -g hello.c -o hello
./hello
```

**Output:**

```text

```

### 1.2 The four stages (15 pts)

| File | What it contains | Text or binary? |
|---|---|---|
| `hello.i` | | |
| `hello.s` | | |
| `hello.o` | | |
| `hello_manual` | | |

**Output of `./hello_manual`:**

```text

```

### 1.3 Preprocessor expansion (5 pts)

| File | Lines |
|---|---|
| `hello.c` | |
| `hello.i` | |

**Explanation:**



### 1.4 Classify the error (5 pts)

| Error | Stage | Fix |
|---|---|---|
| `hello.c:1:18: error: missing terminating > character` | | |
| `hello.c:7:14: error: expected ';' before 'return'` | | |
| `undefined reference to 'sqrt'` | | |

---

## Problem 2 — Personal Info Card (30 pts)

**File:** `info.c`

**Output:**

```text

```

**Width check:** `./info | awk '{ print length }'`

```text

```

**Notes on the `#define` constants and field alignment:**



---

## Problem 3 — The Error Hunt (40 pts)

**Files:** `error_log.md`, `fixed.c`

### Error Log

| # | Line | What is wrong | Category | Fix |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |

### Fixed Program

**Command run:**

```bash
gcc -Wall -Wextra -Werror -pedantic -std=c11 -g fixed.c -o fixed
./fixed
```

**Output:**

```text

```

---

## Makefile Requirement

- [ ] Builds all three programs: `hello`, `info`, and `fixed`
- [ ] Includes a `clean` target
- [ ] Uses the course build line for every program

---

## Files Submitted

- [ ] `hello.c`
- [ ] `info.c`
- [ ] `fixed.c`
- [ ] `broken.c` — unchanged copy
- [ ] `pipeline_report.md`
- [ ] `error_log.md`
- [ ] `Makefile`

---

## Submission

| | |
|---|---|
| **Commit hash** | |

**Reflection:** What was the most surprising thing you learned this week?



---

## Grading Summary

*Filled in by the grader.*

| | |
|---|---|
| **Score** | ___ / 100 |
| **Percent** | ___ |
| **Graded** | ___ |

**Feedback** *(for each point lost: what went wrong, why it was tempting, one follow-up question)*:
