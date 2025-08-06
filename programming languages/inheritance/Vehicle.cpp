#include <iostream>
using namespace std;

class Vehicle{
    public:
        string brand;

        Vehicle(string b) : brand(b) {}
};

class Car : public Vehicle{
    public:
        string model;

        Car(string b, string m): Vehicle(b), model(m) {}

        void display(){
            cout << "Brand: " << brand << "\nModel: " << model << endl;
        }

};

int main(){
    Car bmw("BMW","M5 competition");
    Car porsche("Porsche","911 GT3");
    bmw.display();
    porsche.display();
    return 0;
}