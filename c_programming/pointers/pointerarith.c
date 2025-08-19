#include <stdio.h>

int main(){

    int a = 25;
    int *ptra = &a;

    long int la = 30;
    long int *ptrla = &la;

    float fa = 69.9;
    float *ptrfa = &fa;

    double da = 40;
    double *ptrda = &da;

    char ca = 'T';
    char *ptrca = &ca;

    printf("%p\n",ptra++);
    printf("%p\n\n",ptra);

    ptra = ptra + 4;
    printf("%p\n\n",ptra);

    printf("%p\n",ptrla++);
    printf("%p\n\n",ptrla);

    printf("%p\n",ptrfa++);
    printf("%p\n\n",ptrfa);

    printf("%p\n",ptrda++);
    printf("%p\n\n",ptrda);

    printf("%p\n",ptrca++);
    printf("%p\n\n",ptrca);


}