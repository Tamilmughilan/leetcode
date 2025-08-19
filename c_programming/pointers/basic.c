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

    printf("%d\n",*ptra);
    printf("%p\n",ptra);

    printf("%ld\n",*ptrla);
    printf("%p\n",ptrla);

    printf("%f\n",*ptrfa);
    printf("%p\n",ptrfa);

    printf("%f\n",*ptrda);
    printf("%p\n",ptrda);

    printf("%c\n",*ptrca);
    printf("%p\n",ptrca);


}