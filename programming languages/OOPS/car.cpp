#include <iostream>
using namespace std;

class Car{
    public:
        string brand;
        string model;
        int year;

        Car(string b, string m, int y): brand(b), model(m), year(y){}

        void display(){
            cout << "Brand: " << brand << "\nModel: " << model << "\nyear : " << year << endl;
        }

        void start(){
            cout << brand << " " << model << " is starting...\n" << endl;
        }
};

int main(){
    /*Car lambo("Lamborghini","Sterato",2024);
    lambo.display();
    return 0;*/
}