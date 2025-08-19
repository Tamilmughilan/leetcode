#include <stdio.h>

int main(){
    int num;
    printf("Enter a number or negative to exit : ");
    scanf("%d", &num);

    if (num < 0){
        goto end;
    }

    printf("You entered : %d\n",num);

    end:
    printf("Exiting program..\n");
    return 0;
}