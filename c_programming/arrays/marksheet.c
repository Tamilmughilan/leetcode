#include <stdio.h>

int main(void){

    int i,j;
    int marksheet[3][4];

    int marks[] = {91,60,21,19,91,60,21,19,91,60,21,19};

    int len = sizeof(marks)/sizeof(marks[0]);

    for(int i = 0; i < len; i++){

    }

    

    for(i=0; i < 3; i++){
        printf("Enter mark of subject[%d] : ",i+1);
        for(j=0; j < 4; j++){
            
            scanf("%d",&marksheet[i][j]);
        }
        printf("\n");
    }

    printf("Subject   Theory    Viva    Lab Total\n");

    for(i=0; i < 3; i++){
        printf("SUB %d",i);
        for(j=0; j < 4; j++){
            printf("%d      ",marksheet[i][j]);
        }
        printf("\n");
    }

}