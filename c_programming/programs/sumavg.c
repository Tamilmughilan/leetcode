#include <stdio.h>

void sumavg(int a, int b, int c){

    int sum = a+b+c;
    int avg = sum/3;

    printf("sum = %d , avg = %d\n",sum,avg);
}

int main(void){

    int a,b,c;

    printf("Enter a : ");
    scanf("%d",&a);

    printf("Enter b : ");
    scanf("%d",&b);

    printf("Enter c : ");
    scanf("%d",&c);

    sumavg(a,b,c);

    return 0;
}