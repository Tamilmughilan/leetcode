#include <iostream>
using namespace std;

class Animal{
    public:
        /*virtual - allows derived classes to override it*/
        virtual void sound(){
            cout << "Animal sounds" << endl;
        }
};

class Dog : public Animal{
    public:
        void sound(){
            cout << "Dog sound" << endl;
        }
};

int main(){
    Animal* a1 = new Animal();
    Dog* d1 = new Dog();
    a1->sound();
    d1->sound();
    delete a1;
    delete d1;
    return 0;
}