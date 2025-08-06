#include <stdio.h>

int sum(int arr[], int size){
    int result = 0;
    for(int i = 0; i<size; i++){
        result += arr[i];
    }
    return result;
}

int main(){
    int arr[] = {1,2,4,45,432,12};
    int size = sizeof(arr)/sizeof(arr[0]);
    int result = sum(arr,size);
    printf("Sum is: %d\n",result);
    return 0;
}
