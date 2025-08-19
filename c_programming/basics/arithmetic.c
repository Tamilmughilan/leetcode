#include <stdio.h>

int add(int a, int b){
    int result = a+b;
    return result;
}

float fAdd(float a, float b){
    float result = a+b;
    return result;
}

int sub(int a, int b){
    int result = a-b;
    return result;
}

float fSub(float a, float b){
    float result = a-b;
    return result;
}

int main(){
    int a = 10;
    int b = 20;
    float x = 10.5;
    float y = 21.7;
    
    int result1 = add(a,b);
    printf("Addition of integers : %d\n",result1);
    
    
    float fresult1 = fAdd(x,y);
    printf("Addition of float : %.2f\n",fresult1);
    
    float fresult2 = fSub(y,x);
    printf("Subtraction of float : %.2f\n",fresult2);
    
    
    return 0;
}