#include <stdio.h>
#include <stdlib.h>

int compare(const void *a, const void *b){
    return (*(int*)a - *(int*)b);
}

void bubblesort(int arr[], int len){

    for(int i = 0; i < len-1; i++){
        for(int j = 0; j < len-i-1; j++){
            if(arr[j] > arr[j+1]){
                arr[j] = arr[j] ^ arr[j+1];
                arr[j+1] = arr[j] ^ arr[j+1];
                arr[j] = arr[j] ^ arr[j+1];
            }
        }
    }
}

void selectionsort(int arr[],int len){

    for(int i = 0; i < len-1; i++){
        int min_ind = i;
        for(int j = i+1; j < len; j++){
            if(arr[j] < arr[min_ind]){
                min_ind = j;
            }
        
        }
        int temp = arr[min_ind];
        arr[min_ind] = arr[i];
        arr[i] = temp;
    }
}

int main(void){

    int arr[] = {4,1,3,6,0,9,2,10,7};
    int len = sizeof(arr)/sizeof(arr[0]);

    //qsort(arr,len,sizeof(int), compare);
    
    selectionsort(arr,len);
    for(int i = 0; i < len; i++){
        printf("%d ",arr[i]);
    }
}