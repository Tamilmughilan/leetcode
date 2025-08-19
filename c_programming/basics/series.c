#include <stdio.h>
#include <string.h>

void seriesA_while()
{
    int i = 5;
    printf("Series A - using while \n");
    while (i <= 100)
    {
        printf("%d ", i);
        i += 5;
    }
    printf("\n");
}

void seriesA_for()
{
    printf("Series A - using for \n");

    for (int i = 5; i <= 100; i += 5)
    {
        printf("%d ", i);
    }
    printf("\n");
}

void seriesA_doWhile()
{
    int i = 5;
    printf("Series A - using do while \n");
    do
    {
        printf("%d ", i);
        i += 5;
    } while (i <= 100);
    printf("\n");
}

void seriesB_while()
{
    int i = 1000;
    printf("Series B - using  while \n");
    while (i >= 0)
    {
        printf("%d ", i);
        i -= 100;
    }
    printf("\n");
}

void seriesB_do_while()
{
    int i = 1000;
    printf("Series B - using do while \n");
    do
    {
        printf("%d ", i);
        i -= 100;
    } while (i >= 0);
    printf("\n");
}

void seriesB_for()
{

    printf("Series B - using  for \n");
    for (int i = 1000; i >= 0; i -= 100)
    {
        printf("%d ", i);
    }
    printf("\n");
}

int main()
{
    printf("Printing series A :\n");

    seriesA_while();
    seriesA_doWhile();
    seriesA_for();

    seriesB_while();
    seriesB_do_while();
    seriesB_for();

    return 0;
}