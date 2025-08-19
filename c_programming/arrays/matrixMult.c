#include <stdio.h>
#define max 10

int main(void){
    int rows1,columns1,rows2,columns2,rows3,cols3,i,j,k;
    int c[max][max];
    int a[max][max];
    int b[max][max];

    printf("Enter size of a rows1 : ");
    scanf("%d",&rows1);

    printf("Enter size of a rows1 : ");
    scanf("%d",&rows1);

    printf("Enter size of a column1 : ");
    scanf("%d",&columns1);

    
    rows2 = columns1;

    printf("Enter size of a columns2 : ");
    scanf("%d",&columns2);

    rows3 = rows1;
    cols3 = columns2;

    printf("Enter elements of matrix A : \n");

    for(i=0; i < rows1; i++){
        for(j=0; j< columns1; j++){

            printf("[%d][%d]: ",i,j);
            scanf("%d", &a[i][j]);            
        }
        printf("\n");
    }

    for(i=0; i < rows2; i++){
        for(j=0; j<columns2; j++){
            printf("[%d][%d]: ",i,j);
            scanf("%d", &b[i][j]);            
        }
        printf("\n");
    }

    for(i=0; i < rows1; i++){
        for(j=0; j<columns1; j++){
            c[i][j] = 0;
            for(k = 0; k<columns1; k++){
                c[i][j] += a[i][k] * b[k][j];
            }
        }
    }

    printf("Result :\n");

    for(i=0; i < rows3; i++){
        for(j=0; j<cols3; j++){
            printf("%d ", c[i][j]);
                       
        }
        printf("\n");
    }

    return 0;

} 