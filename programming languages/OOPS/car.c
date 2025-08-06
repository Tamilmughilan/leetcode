#include <stdio.h>

struct Car
{
    char brand[20];
    char model[30];
    int year;
};

void display(struct Car car)
{
    printf("Car  : %s\nModel: %s\nYear : %d\n", car.brand, car.model, car.year);
};

void start(struct Car car){
    printf("%s %s is starting...\n",car.brand,car.model);
};

int main()
{
    struct Car lambo = {"Lamborghini", "Avendator", 2010};
    struct Car koenigsegg = {"Koenigsegg","jesko",2024};
    display(lambo);
    start(lambo);
    display(koenigsegg);
    start(koenigsegg);
    return 0;
}