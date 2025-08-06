#include <iostream>
#include <algorithm>
using namespace std;

int search(int* nums, int numSize, int target){
    int low = 0;
    int high = numSize-1;

    while(low<=high){
        int mid = (low+high)/2;

        if(nums[mid] == target){
            return mid;
        }else if(nums[mid] > target){
            high = mid-1;
        }else{
            low = mid+1;
        }
    }
    return -1;
}

int main(){
    int arr[] = {234,253,23,423,234,23,4,45,32};
    int numSize = sizeof(arr)/sizeof(arr[0]);
    int target = 23;
    int result = search(arr,numSize,target);

    sort(arr,arr+numSize);

    if(result != -1){
        cout<< "Target " << target << " found at index " << result << endl;
    }else{
        cout<< "Target " << target << " is not found in the array." << endl;
    }
    return 0;
}