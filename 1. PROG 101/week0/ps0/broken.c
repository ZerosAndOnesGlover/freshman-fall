#include <stdio.h

#define VERSION 2

int compute(int n);

int main(void) {
    int a = 7;
    int b = 2
    int sum = a - b;
    double ratio = 0.75;

    printf("Version: %d\n", VERSION);
    printf("Ratio: %d\n", ratio);
    printf("Sum: %d\n", sum);
    printf("Computed: %d\n", compute(a));

    return 0;
}
