//    A
//   AB
//  ABC
// ABCD
#include <stdio.h>
void main () {
    int n=4;
    for(int i=1;i<=n;i++) {
        for(int j=1;j<=n-i;j++) {
            printf(" ");
        }
        int a=65;
        for(int k=1;k<=i;k++) {
            char ch=(int)a;
            printf("%c",ch);
            a++;
        }
        printf("\n");
    }
}