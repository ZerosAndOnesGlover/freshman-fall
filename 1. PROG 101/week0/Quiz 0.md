---
assessment: Quiz 0
course: PROG 101
component: Quizzes
possible: 12
score: 10
status: graded
submitted: 2026-12-15
source: QUIZ 0.md
---

# PROG 101 · Quiz 0
## Answer Sheet

**Graded against:** `QUIZ 0.md`
**Points available:** 12

> Do the work, fill in this sheet, then set `status: submitted` above and ask Claude to grade it. Leave the grading section alone: the grader fills it in.

---

## Conditions

Closed book, closed notes. 10 minutes.

|              |       |
| ------------ | ----- |
| **Started**  | 10:12 |
| **Finished** | 10:27 |

---

## Section A — Multiple Choice

### Q1. Preprocessor stage *(2 points)*

Which stage replaces `#include <stdio.h>` with the contents of the header file?

- (A) Compiler
- (B) Assembler
- (C) Preprocessor
- (D) Linker

**Answer:** `(C) Preprocessor`

### Q2. Undefined reference *(2 points)*

You compile a program and see `undefined reference to 'sqrt'`. Which stage produced it?

- (A) Preprocessor
- (B) Compiler
- (C) Assembler
- (D) Linker

**Answer:** `(D) Linker`

### Q3. scanf *(2 points)*

What is wrong with this line?

```c
scanf("%d", x);
```

- (A) `scanf` should be `printf`
- (B) The format should be `%f`
- (C) `x` should be written `&x`
- (D) Nothing is wrong

**Answer:** `(C) x should be written &x`

---

## Section B — Short Answer

### Q4. Four stages *(2 points)*

List the four stages of C compilation in order. For each stage, name the output file it produces.

| Stage | Name          | Output file           |
| ----- | ------------- | --------------------- |
| 1     | Preprocessing | text file `.i` file   |
| 2     | Compiling     | Assembly `.s` file    |
| 3     | Assembling    | Object file `.o` file |
| 4     | Linking       | Binary `a.out` file   |

### Q5. printf width and precision *(2 points)*

What does this call print? Explain the width and the precision.

```c
printf("%5.2f", 3.14159);
```

**Output:**

```text
    3.14
```

**Explanation:**

It prints with 5 characters before the decimal point and a decimal place of 2

### Q6. Declaration versus definition *(2 points)*

What is the difference between a declaration and a definition in C? Give one example of each.

**Declaration:**

A declaration is a statement involving the function declaration without the implementation details

**Example:**

```c
 int sum(num1 num2);
```

**Definition:**

A definition is a statement (or function) that carries the implementation details.

**Example:**

```c
int sum (num1 num2) {
	return num1 + num2;
}
```

---

## Grading Summary

*Filled in by the grader.*

| | |
|---|---|
| **Score** | 10 / 12 |
| **Percent** | 83.3% |
| **Graded** | 2026-12-15 |

**Feedback** *(for each point lost: what went wrong, why it was tempting, one follow-up question)*:

- **Q5 (-1, 1/2):** The rounded value `3.14` and the precision (`.2` = 2 digits after the decimal point) are right, but the width is explained incorrectly. In `%5.2f`, the `5` is the *total* minimum field width (5 characters total), not "5 characters before the decimal point". `3.14` is already 4 characters, so width 5 prints one leading space: ` 3.14`. It's tempting to read the number before the `.` as "digits before decimal," but it means the whole field. Follow-up: what would `%8.2f` print for `3.14159`, and how many leading spaces would that be?
- **Q6 (-1, 1/2):** The core distinction is right (a declaration gives the name/signature without the body; a definition gives the implementation). But both examples are missing parameter types, so neither would compile cleanly as written in C11 (`int sum(int num1, int num2);` and `int sum(int num1, int num2) { return num1 + num2; }`). It's tempting to leave types out when focusing on the declaration-vs-definition idea, but in C every parameter needs a type. Follow-up: can a function be declared more than once? Can it be defined more than once?
