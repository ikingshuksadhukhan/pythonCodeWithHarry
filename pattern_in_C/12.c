// 1 
// 3 5
// 7 9 11
// 13 15 17 19
// 21 23 25 27 29

#include <stdio.h>
void main() {
    int n=5;
    int a=1;
    for(int i=1;i<=n;i++) {
        for(int j=1;j<=i;j++) {
            printf("%d ",a);
            a=a+2;
        }
        printf("\n");
    }
}