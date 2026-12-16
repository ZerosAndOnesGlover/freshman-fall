#include <stdio.h>

#define VERSION 2


int main(void) {
    int a = 7;
    int b = 2;
    int sum = a + b;
    double ratio = 0.75;

    printf("Version: %d\n", VERSION);
    printf("Ratio: %f\n", ratio);
    printf("Sum: %d\n", sum);

    return 0;
}
