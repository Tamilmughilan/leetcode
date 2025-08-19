#include <stdio.h>
#include <string.h>

void reverseStrInplace(char str[])
{
    int len = strlen(str);
    int start = 0, end = len - 1;

    while (start < end)
    {

        str[start] ^= str[end];
        str[end] ^= str[start];
        str[start] ^= str[end];

        start++;
        end--;
    }
}

void reverseStr(char str[])
{
    int len = strlen(str);
    int start = 0, end = len - 1;

    while (start < end)
    {

        char temp = str[start];
        str[start] = str[end];
        str[end] = temp;

        start++;
        end--;
    }
}

void main()
{

    char str[100];
    char str2[100];

    printf("Enter a string to be reversred : ");
    scanf("%s", str);

    printf("Enter a string to be reversred without temp variable: ");
    scanf("%s", str2);

    reverseStr(str);

    printf("\nReversed String : %s\n", str);

    reverseStrInplace(str2);
    printf("\nReversed String without temp variable : %s\n", str2);
}