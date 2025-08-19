#include <stdio.h>
#include <string.h>

int main()
{
    char a[256];

    printf("Enter a character to be shifted : ");
    scanf("%s", &a);

    int len = strlen(a);

    for (int i = 0; i < len; i++)
    {
        a[i] = a[i] - 32;
    }

    printf("%s", a);
    return 0;
}