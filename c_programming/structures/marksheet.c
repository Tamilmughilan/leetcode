#include <stdio.h>
#include <string.h>
#define count 4
void askdata(void);
void calculategrade(void);
void displayresults(void);

struct student{
    int regno;
    char name[100];
    int marks;
    float percent;
    char grade;
};

struct student s1;
struct student s[count];

int main(void)
{
    askdata();
    calculategrade();
    displayresults();
    return 0;
}

void askdata(void){

    for (int i = 0; i < count; i++)
    {
        s[i].regno = i+1;
        printf("Roll No %d\n",s[i].regno);
        printf("Name : ");
        scanf("%s", s[i].name);
        printf("Marks : ");
        scanf("%s", &s[i].marks);
    }
    

}

void calculategrade(void){

    for (int i = 0; i < count; i++)
    {
        s[i].percent = s[i].marks/6.00;

        if (s[i].percent < 40) s[i].grade = 'F';
        else if (s[i].percent < 80) s[i].grade = 'B';
        else s[i].grade = 'A';

    }
}

void displayresults(void){

    for (int i = 0; i < count; i++)
    {
        printf("%d   ", s[i].regno);
        printf("%s   ", s[i].name);
        printf("%3d   ", s[i].marks);
        printf("%.2f   ", s[i].percent);
        printf("%c\n", s[i].grade);
    }
    

}