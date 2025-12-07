#include<stdio.h>
int main(){
    int n=4;
    // printf("enter odd number of lines: ");
    // scanf("%d",&n);
    int nsp=0;
    int nst=4;
    for(int i=1;i<=n;i++){
        for(int j=1;j<=nsp;j++){
            printf(" ");
        }
        for(int k=1;k<=nst;k++){
            printf("*");
        }
        nst--;
        nsp++;
        printf("\n");
    }

}