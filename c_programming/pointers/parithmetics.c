#include <stdio.h>

int main(){
    int a = 10;
    int arr[5] = {21,15,9,43,7};
    int *paa = &arr[0];
    int *pb = &arr[3];
    printf("%d %d %d\n", *--pb, *--pb, (*pb)++);
    int *parr = arr;
    int len = sizeof(arr)/sizeof(arr[0]);

    for(int i = 0; i < len; i++){
        *parr = *parr * 2;
        printf("%d ", *parr);
        parr = parr + 1;
    }
    printf("\n");
 
    printf("%d\n",*parr);

    int *pa = &a;
    *pa = *pa+1;
    printf("%d\n",*pa);
    printf("%x\n",pa);
    pa = pa+2;
    printf("%x\n",pa);


}