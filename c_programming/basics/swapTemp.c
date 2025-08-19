#include <stdio.h>

void swamTemp(int *a, int *b){
    int temp;

    temp = *a;
    *a = *b;
    *b = temp;
}

int main(){
    int a = 10, b = 20;
    swamTemp(&a,&b);
    printf("%d,%d", a,b);
    return 0;
}