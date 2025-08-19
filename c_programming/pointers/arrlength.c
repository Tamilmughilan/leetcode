#include <stdio.h>
#define LEN(arr) (sizeof(arr)/sizeof(arr[0]))

int main(){

    int arr[] = {1,2,3,4,5,6};
    int *ptra = arr;


    int *ptrb = arr + LEN(arr);

    int length = ptrb - ptra;

    printf("%d\n", length);
    return 0;
}