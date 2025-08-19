#include <stdio.h>
#include <string.h>
#include <ctype.h>

#define CHAR_COUNT 256

int isAnagram(char str1[], char str2[]){
    int len = strlen(str1);
    int len2 = strlen(str2);

    int count[CHAR_COUNT] = {0};

    if (len != len2){
        return 0;
    }

    for(int i = 0; str1[i] != '\0'; i++){
        count[tolower(str1[i])]++;
        count[tolower(str2[i])]--;
    }

    for (int i = 0; i < CHAR_COUNT; i++){
        if(count[i] != 0){
            return 0;
        }
    }
    return 1;
}

int main(){
    char str1[] = "list";
    char str2[] = "ilst";

    int result = isAnagram(str1,str2);

    if(result == 0){
        printf("%s and %s are not anagrams\n",str1,str2);
    }
    else{
        printf("%s and %s are anagrams\n",str1,str2);
    }
}