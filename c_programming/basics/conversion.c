#include <stdio.h>

int main(){
    int x = 10;
    char y = 'a';
    float a = 10.0;

    x = x+a;
    printf("%d\n",x);

    x = x+y;
    printf("%d\n",x);

    int z = x + 1.0;
    printf("%d\n",z);
    return 0;
}