#include <stdio.h>

int main(){
    char username[20];
    printf("Enter your name: ");
    scanf("%19s", username);    // at most 19 characters
    printf("Good day to you, %s!", username);
}