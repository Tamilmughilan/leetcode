#include <iostream>
using namespace std;

int add(int a, int b){
    return a+b;
}

int main(){
    int a,b;

    cout << "Enter first number: ";
    cin >> a;

    cout << "Enter second number: ";
    cin >> b;

    int result = add(a,b);

    cout << "The sum is " << result << endl;

    return 0;
}