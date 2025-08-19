#include <stdio.h>
#include <ctype.h>

#define LEN(arr) (sizeof(arr)/sizeof(arr[0]))

void swap(int *ptra, int *ptrb);
int max(int *ptra, int *ptrb);
void printarr(int *arr,int len);
void countvc(char *str, int *vowelCount, int *consonantCount);
void bubblesort(int *arr,int n);

int main(){
    int a = 10;
    int b = 20;
    int arr[5] = {5,2,3,4,1};
    int len = LEN(arr);
    int *ptrarr = arr;
    char str[] = "Counting vowels and consonants";
    int vowels, consonants;

    swap(&a, &b);
    int result = max(&a, &b);
    printarr(ptrarr, len);
    countvc(str, &vowels, &consonants);
    bubblesort(arr,len);
    printarr(ptrarr, len);

    
    printf("Max element is : %d\n",result);
    printf("%d\n",a);
    printf("%d\n",b);
    printf("\nVowel count : %d\nConsonant count : %d\n",vowels,consonants);
    return 0;
}

void swap(int *ptra, int *ptrb){

    *ptra = *ptra ^ *ptrb;
    *ptrb = *ptra ^ *ptrb;
    *ptra = *ptra ^ *ptrb;
}

int max(int *ptra, int *ptrb){

    return (*ptra > *ptrb) ? *ptra : *ptrb;
}

void printarr(int *arr, int len){

    printf("Array elements : ");
    for(int i = 0; i < len; i++){
        printf("%d ",*(arr +i));
        
    }
    printf("\n");
}

void countvc(char *str, int *vowelsCount, int *consonantCount){
    *vowelsCount = 0;
    *consonantCount = 0;

    while(*str){
        char ch = tolower(*str);

        if(ch >= 'a' && ch <= 'z'){
            if ( ch == 'a' || ch == 'e' || ch == 'i' || ch == 'o' || ch == 'u'){
                (*vowelsCount)++;
            }
            else (*consonantCount)++;
        }
        str++;
    }
}

void bubblesort(int *arr, int n){

    for (int i = 0; i < n -1 ; i++){
        for(int j = 0; j < n - i - 1; j++){
            if (*(arr+j) > *(arr+j+1)){
                int temp = *(arr+j);
                *(arr+j) = *(arr + j + 1);
                *(arr + j + 1) = temp;
            }
        }
    }

}

