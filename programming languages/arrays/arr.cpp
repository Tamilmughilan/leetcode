#include <iostream>
using namespace std;

int sum(int arr[], int size){
    int result = 0;

    for(int i=0; i<size; i++){
        result += arr[i];
    }
    return result;
}

int main(){
    int arr[] = {342,345,23,56,87,54,465,4536};
    int size = sizeof(arr)/sizeof(arr[0]);

    int output = sum(arr,size);
    cout << output << endl;
}