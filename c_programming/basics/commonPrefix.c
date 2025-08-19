#include <stdio.h>
#include <string.h>

#define MIN(a,b) ( (a)<(b)? (a) : (b) )

char *longestCommonPrefix(char strs[][100], int n){
    static char prefix[100];
    strcpy(prefix, strs[0]);

    for (int i=1; i<n; i++){
        int j = 0;
        while (prefix[j] && strs[i][j] && prefix[j] == strs[i][j]){
            j++;
        }
        prefix[j] = '\0';
    }
    return prefix;
}

int main(){
    char strs[][100] = {"adidas","adidus","adi"};
    int n = sizeof(strs)/sizeof(strs[0]);

    char *prefix = longestCommonPrefix(strs,n);

    if(strlen(prefix) > 0)
        printf("Longest Common Prefix: %s\n",prefix);
    else
        printf("No prefix");
    
    return 0;
}