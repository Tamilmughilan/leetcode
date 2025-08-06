#include <stdio.h>

int search(int* num, int numSize, int target){
    int low = 0;
    int high = numSize-1;

    while(low<=high){
        int mid = (low+high)/2;

        if(num[mid] == target){
            return mid;
        }else if(num[mid] > target){
            high = mid-1;
        }else{
            low = mid+1;
        }
    }
    return -1;
}

int main(){
    int arr[] = {1,2,4,6,8,10,12,15,18,20};
    int size = sizeof(arr)/sizeof(arr[0]);

    int target = 10;

    int result = search(arr,size,target);

    if(result != -1){
        printf("Taget %d found at index %d.\n",target,result);
    }else{
        printf("Target %d is not found in the arr\n",target);
    }
    return 0;
}

