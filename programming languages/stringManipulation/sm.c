#include <stdio.h>

int main(){
    char s[] = "Adidas";
    s[1] = 'b';
    s[3] = 'b';
    printf("%s\n", s);
    return 0;
}