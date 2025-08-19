#include <stdio.h>

int reverse(int num){

    int result = 0;

    while(num > 0){
        int rem = num%10;
        result = result * 10 + rem;
        num = num/10;
    }

    return result;
}

int main(void){
    int num;

    printf("Enter a number to be reversed : ");
    scanf("%d",&num);

    int result = reverse(num);
    printf("%d",result);

}