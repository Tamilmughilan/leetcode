#include <stdio.h>

void sound(){
    printf("Animal sound\n");
}

void bark(){
    printf("Bark\n");
}

int main(){
    void (*ptr)() = sound;
    ptr();
    ptr = bark;
    ptr();
    return 0;
}