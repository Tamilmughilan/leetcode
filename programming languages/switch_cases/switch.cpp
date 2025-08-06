#include <iostream>
using namespace std;

int main(){
    int a;

    cout << "Enter case: ";
    cin >> a;

    switch(a){
        case 1:
            cout << "One" << endl;
            break;
        case 2:
            cout << "Two" << endl;
            break;
        default:
            cout << "Invalid case" << endl;
    }
    return 0;
}