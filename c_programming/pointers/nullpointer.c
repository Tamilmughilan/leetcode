#include <stdio.h>
#include <stdlib.h>

int main(){
    //Null pointer
    //when we initialize a pointer it points to a garbage value
    //These are called uninitialized pointer
    //These are called wild pointers
    //Risky to use - undefined behaviours
    //This null itself is a pointer with value - 0
    //Cannot dereference the memory location the nullpointer is pointing
    
    //Special purposes
    //To dynamically allocate the pointer using malloc
    //To initialize the pointer at run time
    int *ptr;

    ptr = (int *)malloc(5 * sizeof(int));

    if (ptr == NULL){
        printf("Memory is not allocated");
    }
    else printf("%d",*ptr);
    free(ptr);
}