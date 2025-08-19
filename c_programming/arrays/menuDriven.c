#include <stdio.h>
#include <stdlib.h>

int maxNum(int array[], int len)
{
    int max = array[0];

    for (int i = 1; i < len; i++)
    {
        if (array[i] > max)
        {
            max = array[i];
        }
    }

    return max;
}

int minNum(int array[], int len)
{
    int min = array[0];

    for (int i = 1; i < len; i++)
    {
        if (array[i] < min)
        {
            min = array[i];
        }
    }

    return min;
}

int main(void)
{

    int choice, len;

    printf("Enter number of elements for the array : ");
    scanf("%d", &len);

    int *array = (int *)malloc(len * sizeof(int));

    for (int i = 0; i < len; i++)
    {
        printf("Enter [%d] index : ", i);
        scanf("%d", &array[i]);
    }

    printf("\nArray elements : ");

    for (int i = 0; i < len; i++)
    {
        printf("%d ", array[i]);
    }
    printf("\n");
    do
    {
        printf("Enter your Choice : ");
        printf("\n1.Min\n2.Max\n3.Average\n5.Exit\n");
        scanf("%d", &choice);
        switch (choice)
        {
        case 1:
            printf("Minimum number is : %d\n", minNum(array, len));
            break;
        case 2:
            printf("Maximum number is : %d\n", maxNum(array, len));
            break;
        default:
            break;
        }
    } while (choice != 5);

    free(array);

    return 0;
}