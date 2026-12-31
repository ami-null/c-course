#include <stdio.h>

int main(){
    int n;
    scanf("%d", &n);
    switch(n%2){
        case 0:
            printf("even\n");
            break;
        default:    // n%2 is 1 or -1
            printf("odd\n");
            break;
    }
}
