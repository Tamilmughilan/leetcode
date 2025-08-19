#include <stdio.h>

int main(){
    int a = 7, b = 6;
    float pi = 3.14159;

    int value1 = pi;
    int value2 = (int)pi;
    int result1 = a / b;
    float result2 = (float)a / b;

    printf("Without casting: %d\n", result1);
    printf("With casting : %f\n",result2);

    printf("Pi without casting: %d\n",value1);
    printf("Pi with casting : %d\n",value2);

    printf("Size of int : %zu bytes\n",sizeof(int));

    return 0;

}