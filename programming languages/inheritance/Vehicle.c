#include <stdio.h>

struct Vehicle{
    char brand[20];
};

struct Car{
    struct Vehicle vehicle;
    char model[40];
};

void display(struct Car car){
    printf("Brand: %s\nModel: %s\n",car.vehicle.brand,car.model);
}

int main(){
    struct Car lambo = {{"Lamborghini"},"Murcielago"};
    display(lambo);
    return 0;
}