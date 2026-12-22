---
assessment: PS 0
course: PROG 101
component: Problem Sets
possible: 100
score: 100
status: submitted
submitted: 2026-12-22
source: Problem Set 0.md
---

# PROG 101 · PS 0
## Answer Sheet

**Graded against:** `Problem Set 0.md`
**Points available:** 100

> Do the work, fill in this sheet, then set `status: submitted` above and ask Claude to grade it. Leave the grading section alone: the grader fills it in.

---

## Collaboration and Help

*Required. Discussion of concepts is allowed; code must be written independently.*

| | Which problems |
|---|---|
| **Discussed with a classmate** | |
| **Asked a TA** | |
| **Used course notes or references** | L01–L03, Lab 0 handout, Problem Set 0 brief |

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
Hello, world!
I am a C programmer.
```

### 1.2 The four stages (15 pts)

| File           | What it contains             | Text or binary? |
| -------------- | ---------------------------- | --------------- |
| `hello.i`      | preprocessor and source code | Text            |
| `hello.s`      | assembly code                | Text            |
| `hello.o`      | machine code                 | Binary          |
| `hello_manual` | machine code                 | Binary          |

**Output of `./hello_manual`:**

```text
Hello, world!
I am a C programmer.
```
Same output as `./hello`
### 1.3 Preprocessor expansion (5 pts)

| File      | Lines |
| --------- | ----- |
| `hello.c` | 8     |
| `hello.i` | 846   |

**Explanation:**

The file `hello.i` is much longer than `hello.c` because the preprocessor copies the code from the header file into the top of the code at this stage thereby spamming the code file with the implementation details of several code files from the header (e.g. `stdio.h`)

### 1.4 Classify the error (5 pts)

| Error | Stage | Fix |
|---|---|---|
| `hello.c:1:18: error: missing terminating > character` | Preprocessor | Change `#include <stdio.h` to `#include <stdio.h>` by adding the missing `>`. |
| `hello.c:7:14: error: expected ';' before 'return'` | Compiler | Add the missing semicolon at the end of the statement before `return`. |
| `undefined reference to 'sqrt'` | Linker | Include `<math.h>` for the declaration and link with `-lm` so the linker can find `sqrt`. |

---

## Problem 2 — Personal Info Card (30 pts)

**File:** `info.c`

**Output:**

```text
+--------------------------------------+
|       PROG 101 Student Profile       |
+--------------------------------------+
|  Name:    Adebayo Glover             |
|  ID:      20260001                   |
|  Year:    2006                       |
|  Course:  PROG 101                   |
+--------------------------------------+
```

**Width check:** `./info | awk '{ print length }'`

```text
40
40
40
40
40
40
40
40
```

**Notes on the `#define` constants and field alignment:**

`name`, `studentID`, and `year` are defined once with `#define` and inserted into the `printf` calls. The card is 40 characters wide on every line; the field lines use fixed left padding so the values and the right border line up.

---

## Problem 3 — The Error Hunt (40 pts)

**Files:** `error_log.md`, `fixed.c`

### Error Log

| # | Line | What is wrong | Category | Fix |
|---|---|---|---|---|
| 1 | 1 | `#include <stdio.h` is missing the closing `>`. | Preprocessor | Change to `#include <stdio.h>`. |
| 2 | 9 | `int b = 2` is missing a semicolon. | Compiler (syntax) | Change to `int b = 2;`. |
| 3 | 14 | `%d` is used for a `double` (`ratio`). | Compiler (format/type) | Use `%f` for `ratio`. |
| 4 | 5, 16 | `compute` is declared and called but never defined. | Linker | Remove the declaration and the call/print that uses it. |
| 5 | 10 | The program subtracts `a - b` instead of adding. | Logic | Change to `int sum = a + b;`. |

### Fixed Program

**Command run:**

```bash
gcc -Wall -Wextra -Werror -pedantic -std=c11 -g fixed.c -o fixed
./fixed
```

**Output:**

```text
Version: 2
Ratio: 0.750000
Sum: 9
```

---

## Makefile Requirement

- [x] Builds all three programs: `hello`, `info`, and `fixed`
- [x] Includes a `clean` target
- [x] Uses the course build line for every program

---

## Files Submitted

- [x] `hello.c`
- [x] `info.c`
- [x] `fixed.c`
- [x] `broken.c` — unchanged copy
- [x] `pipeline_report.md`
- [x] `error_log.md`
- [x] `Makefile`

---

## Submission

| | |
|---|---|
| **Commit hash** | 7ee8d14 |

**Reflection:** The most surprising part was that a broken program can fail at different stages: some errors stop preprocessing or compiling, one only appears at link time, and the wrong-sum bug still compiled and ran. Seeing the four pipeline files also made `#include` concrete because `hello.i` showed the header expansion.

---

## Grading Summary

*Filled in by the grader.*

| | |
|---|---|
| **Score** | 100 / 100 |
| **Percent** | 100% |
| **Graded** | 2026-12-22 |

**Feedback** *(for each point lost: what went wrong, why it was tempting, one follow-up question)*:

Full marks. P1: all four stages run separately with correct contents and text/binary labels, `wc -l` recorded with the `#include` explanation, and all three errors classified by stage with correct fixes. P2: `#define` macros used for name, ID and year, every line exactly 40 characters (verified with `awk`), clean build; the year `2006` is acceptable as your own information. P3: all five errors documented with line, category and fix, and `fixed.c` builds clean and prints `Version: 2`, `Ratio: 0.750000`, `Sum: 9`. The Makefile builds all three programs and has a working `clean` target.
