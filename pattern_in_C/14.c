// 1
// 1 2 3
// 1 2 3 4 5
// 1 2 3 4 5 6 7

#include <stdio.h>
void main () {
    int n=4;
    int a=1;
    // int c=4;
    for(int i=1;i<=n;i++) {
        for(int k=1;k<=5-i;k++){
            printf(" ");
        }
        int b=65;
        for(int j=1;j<=a;j++) {
            printf("%c",b);
            b++;
        }
        a=a+2;
        //c--;
        
        printf("\n");
    }
}