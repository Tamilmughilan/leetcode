#include <stdio.h>
#include <stdlib.h>

//cannot return like this as a is a variable within the scope of this function

int* f(){
    int a = 69;
    return &a;
}

int *f2(){
    static int a = 40;
    return &a;;
}

int main(){

    int *ptr = (int *)malloc(sizeof(int));
    *ptr = 10;
    printf("%d\n",*ptr);
    free(ptr);
    //after this the ptr is dangling
    printf("%d\n",*ptr);

    ptr = NULL;

    //when ptr is global and it points to the variable inside a block
    //outside the scope of the block the pointer is dangling

    

    int *ptr3 = f2();
    printf("%d\n", *ptr3);
}