/* buggy.c — Intentionally Buggy Program for GDB Lab
 * PROG 101: Programming I — Structured Programming in C
 *
 * This program has one intentional bug: it divides by the wrong number.
 * The compiler cannot catch it. Your job: find it with GDB.
 *
 * Compile with:
 *   gcc -Wall -Wextra -Werror -pedantic -std=c11 -g -o buggy buggy.c
 * Then:
 *   gdb ./buggy
 */

#include <stdio.h>

int main(void) {
    int total = 10 + 20 + 30;
    int count = 3;
    int average = total / count;

    printf("Total:    %d\n", total);
    printf("Average:  %d\n", average);
    printf("Expected: %d\n", total / count);
    return 0;
}
