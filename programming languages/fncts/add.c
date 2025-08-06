#include <stdio.h>

int add(int a, int b){
    return a+b;
}

int main(){
    int a, b;
    
    printf("Enter the first number : ");
    scanf("%d",&a);

    printf("Enter the second number : ");
    scanf("%d",&b);

    int result = add(a,b);
    printf("The sum is %d",result);
    return 0;
}