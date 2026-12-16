# Pipeline Report — PROG 101 · PS 0 · Problem 1

## 1.1 Build and run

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

## 1.2 The four stages

| File | What it contains | Text or binary? |
|---|---|---|
| `hello.i` | Preprocessed C source: the original code with `#include <stdio.h>` expanded into header declarations | Text |
| `hello.s` | Assembly code translated from the C source for this machine | Text |
| `hello.o` | Object file: machine code for this file, but not yet a complete program | Binary |
| `hello_manual` | Executable: the linked machine-code program ready to run | Binary |

**Output of `./hello_manual`:**

```text
Hello, world!
I am a C programmer.
```

**Confirmation:** Yes. `./hello_manual` produces the same output as `./hello`.

## 1.3 Preprocessor expansion

| File | Lines |
|---|---|
| `hello.c` | 8 |
| `hello.i` | 846 |

**Explanation:**

`hello.i` is much longer because the preprocessor replaces `#include <stdio.h>` with the contents of the `stdio.h` header and the headers it includes. That inserts the declarations for functions such as `printf` into the translation unit before compilation, so the `.i` file contains both the standard-library declarations and the original `hello.c` code.

## 1.4 Classify the error

| Error | Stage | Fix |
|---|---|---|
| `hello.c:1:18: error: missing terminating > character` | Preprocessor | Change `#include <stdio.h` to `#include <stdio.h>` so the header name is properly closed. |
| `hello.c:7:14: error: expected ';' before 'return'` | Compiler | Add the missing semicolon at the end of the statement before `return`. |
| `undefined reference to 'sqrt'` | Linker | Include `<math.h>` for the declaration and link the math library with `-lm` so the linker can find `sqrt`. |
