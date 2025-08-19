#include <stdio.h>
#include <string.h>

void splitManual(const char *str, const char *delimiters){

    char word[100];
    int i = 0;

    while(*str){
        it(strchr(delimiters, *str)){
            if(i > 0){
                word[i] = '\0';
                printf("s\n",word);
                i = 0
            }
        }
        else{
            word[i++] = *str;
        }
        str++;
    }
    if(i>0){
        word[i] = '\0';
        printf("%s\n",word);
    }
}


int main(){
    char str[] = "Delimiter,tester! hello-welcome.";
    const char delimiters[] = " ,!-,";


}