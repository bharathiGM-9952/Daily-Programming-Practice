#include <stdio.h>

int main() {
    int number, count = 0;

    printf("Enter a number: ");
    scanf("%d", &number);

    for (int i = 1; i <= number; i++) {
        if (number % i == 0) {
            count++;
        }
    }

    if (number > 1 && count == 2) {
        printf("Prime Number");
    } else {
        printf("Not a Prime Number");
    }

    return 0;
}