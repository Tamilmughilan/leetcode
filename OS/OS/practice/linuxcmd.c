#include <stdio.h>
#include <unistd.h>

int main(){
    int choice;
    char str1[50], str2[50], str3[50];

    printf("\nEnter choice :\n");
    printf("\n1.ls\n2.cat\n3.cp\n4.grep\n5.stat\n6.ps");
    scanf("%d", &choice);

    switch(choice){
        case 1:
        printf("enter option");
        scanf("%s",str1)
        execl("/bin/ls","ls",str1, NULL);
        break;

        case 2:
        printf("Enter name of file1");
        scanf("%s",str1);

        printf("Enter name of file1");
        scanf("%s",str2);

        printf("Enter name of file1");
        scanf("%s",str3);

        execl("/bin/cat","cat",str1,str2,str3,NULL);

        break;


    }
}