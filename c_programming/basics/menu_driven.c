#include <stdio.h>

int main(){

    int choice;

    printf("\nMenu Driven Program\n");
    printf("1.Lamborghini Avendator SVJ - 170,000"
           "2.Toyota supra Mark 3       - 80,000"
           "3.Nissan GTR Godzilla       - 100,000"
           "4.BMW M3 GTR                - 270,000"
           "5.Merc G Wagon              - 480,000"
           "6.Land Cruiser LC 200       - 100,000"
           "7.Exit\n");

           printf("\nEnter your choice\n");
           scanf("%d",&choice);

           switch(choice){
            case 1:
                printf("\nGoated\n");
                break;
            case 2:
                printf("\nGoated2\n");
                break;
            case 3:
                printf("\nGoated3\n");
                break;
            case 4:
                printf("\nGoated4\n");
                break;
            case 5:
                printf("\nGoated5\n");
                break;
            case 6:
                printf("\nGoated6\n");
                break;
            case 7:
                printf("\nbye\n");
                break;
            default:
                printf("\nInvalid choice\n");
           }
           return 0;
}