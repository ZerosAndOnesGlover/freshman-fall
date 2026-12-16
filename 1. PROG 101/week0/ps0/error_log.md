# Error Log — PROG 101 · PS 0 · Problem 3

## Error 1
- **Location:** Line 1
- **Problem:** `#include <stdio.h` is missing the closing `>`.
- **Category:** Preprocessor
- **Fix:** Change line 1 to `#include <stdio.h>`.

## Error 2
- **Location:** Line 9
- **Problem:** `int b = 2` is missing a semicolon at the end of the statement.
- **Category:** Compiler (syntax error)
- **Fix:** Change line 9 to `int b = 2;`.

## Error 3
- **Location:** Line 14
- **Problem:** `printf("Ratio: %d\n", ratio);` uses `%d` (for `int`) but `ratio` is a `double`.
- **Category:** Compiler (format/type error, caught by `-Werror=format`)
- **Fix:** Change the format specifier to `%f`: `printf("Ratio: %f\n", ratio);`.

## Error 4
- **Location:** Lines 5 and 16
- **Problem:** `compute` is declared and called, but no definition is provided, so the linker cannot find its machine code.
- **Category:** Linker
- **Fix:** Remove the `compute` declaration and the `printf` line that calls it.

## Error 5
- **Location:** Line 10
- **Problem:** The program computes `a - b` (`7 - 2 = 5`) instead of the intended sum `a + b` (`7 + 2 = 9`).
- **Category:** Logic error
- **Fix:** Change `int sum = a - b;` to `int sum = a + b;`.
