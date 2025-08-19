// h - header files
// library functions - there are multiple header files
#include <stdio.h>

// int because this function is supposed to return integer
// As this function is called by the os
// void because - we have to have parameters
int main(void)
{

    int a, b, c;

    printf("Enter a : ");
    scanf("%d", &a);

    printf("Enter b : ");
    scanf("%d", &b);

    c = a + b;

    printf("Final result c: %d\n", c);
    // this is exit code - 0
    return 0;
}