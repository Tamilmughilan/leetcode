#include <stdio.h>

void swapNumbers(int *a, int *b){

    *a = *a ^ *b;
    *b = *a ^ *b;
    *a = *a ^ *b;
}

int main(){
    int a = 10;
    int b = 20;

    swapNumbers(&a,&b);
    printf("%d,%d",a,b);

}