#include <stdio.h>

int main(){
    int x, *p = &x;
    
    printf("Address of x: %p\n", (void *)p);
    printf("Size of an int: %zu\n", sizeof(x));
    printf("p + 1: %p\n", (void *)(p+1));
    printf("p + 2: %p\n", (void *)(p+2));
}
