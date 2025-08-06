#include <stdio.h>

int main(){
    int a;

    printf("Enter case: ");
    scanf("%d",&a);

    switch(a){
        case 1:
            printf("One\n");
            break;
        case 2:
            printf("Two\n");
            break;
        case 3:
            printf("Three\n");
            break;
        default:
            printf("Invalid case");
    }
    return 0;
}