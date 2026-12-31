#include <stdio.h>
#include <string.h>

int main() {
    char a[20] = "Hello";    // must have room for both
    char b[] = " World";
    strcat(a, b);
    printf("%s", a); // prints "Hello World"
}