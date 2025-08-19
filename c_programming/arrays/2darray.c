#include <stdio.h>

int main(void){

    int arr2d[2][3];

    for(int i = 0; i < 2; i++){
        for(int j = 0; j < 3; j++){
            printf("Enter element for %dth row and %dth column : ",i,j);
            scanf("%d",&arr2d[i][j]);
        }
        printf("\n");
    }
    
    for(int i = 0; i < 2; i++){
        for(int j = 0; j < 3; j++){
            
            printf("%d ",arr2d[i][j]);
        }
        printf("\n");
    }

    return 0;
}