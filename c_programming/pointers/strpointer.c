#include <stdio.h>
#include <string.h>

int main(){

    char str[] = "This is a code to shift alphabets";

    char *ptrs = str;

    int len = strlen(str);

    for(int i = 0; i < len; i++){
        if ((*(ptrs + i) >= 'A' && *(ptrs + i) <= 'Z') || (*(ptrs + i) >= 'a' && *(ptrs + i) <= 'z')){
            *(ptrs + i) = *(ptrs+i) + 1;
        }
            
        printf("%c", *(ptrs + i));
    }
    
} 