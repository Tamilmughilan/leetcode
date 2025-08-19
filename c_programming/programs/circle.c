#include <stdio.h>

void parameters(int radius){

    const float pi = 3.14;
    int diameter = 2 * radius;
    float circumference = 2 * pi * radius;
    float area = pi * radius *radius;

    printf("Diameter = %d\n",diameter);
    printf("Circumference = %.2f\n",circumference);
    printf("area = %.2f\n",area);
    

}

int main(){
    int radius = 5;

    parameters(radius);
    return 0;
}