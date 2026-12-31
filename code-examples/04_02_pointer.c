#include <stdio.h>

int main(){
    int x = 10;
    int *p = &x;    // p points to x

    printf("%p", (void *)p);    // address of x
    printf("\n%d", *p);    // prints 10
}
