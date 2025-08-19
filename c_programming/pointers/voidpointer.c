#include <stdio.h>

int main(){
    //void pointer
    //No assosiated data type for this pointer
    // we can typecast into any other datatype 
    //Generic pointer
    int a = 10;
    void *vp;
    vp = &a;
    //cannot dereference like this
    //print("%d",*vp);

    //typecasting the vodi pointer
    printf("%d", *(int *)vp);

    //used to reduce the number of pointers used in a program
    
}