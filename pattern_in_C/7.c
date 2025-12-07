// 1
// A B 
// 1 2 3
// A B C D 
#include <stdio.h>
void main() {
    int n=4;
    for(int i=1;i<=n;i++) {
        int a=65;
        for(int j=1;j<=i;j++) {
            if(i%2==0){
            char ch=(int)a;
            printf("%c ",ch);
            a++;
            }
            else{
                printf("%d ",j);
            }
        }

        printf("\n");
    }
    }