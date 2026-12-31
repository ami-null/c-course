#include <stdio.h>
#include <string.h>

int main() {
    char a[20], b[20];
    scanf("%19s", a);
    scanf("%19s", b);
    if (strcmp(a, b) == 0)
        printf("Same");
    else
        printf("Not same");
}