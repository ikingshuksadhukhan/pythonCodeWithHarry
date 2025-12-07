// A B C D
// A B C D
// A B C D
// A B C D
#include <stdio.h>
void main() {
    int n=4;
    for(int i=1;i<=n;i++) {
        int a=65;
        for(int j=1;j<=i;j++) {
            char ch=(int)a;
            printf("%c ",ch);
            a++;
        }

        printf("\n");
    }
    }
