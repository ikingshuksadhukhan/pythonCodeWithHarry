// 1234567
// 123 567
// 12   67
// 1     7
//for n=4;
#include<stdio.h>
int main(){
    int n=4;
    int m=n-1;
    int nst=3;
    int nsp=1;
    for(int i=1;i<=2*m+1;i++){
        printf("%d",i);
    }
    printf("\n");
    for(int i=1;i<=m;i++){
        int a=1;
        for(int j=1;j<=nst;j++){
            printf("%d",a);
            a++;
        }
        
        for(int k=1;k<=nsp;k++){
            printf(" ");
           a++;
        }
        for(int l=1;l<=nst;l++){
            // printf("%d",(nst+nsp+l)); //look here
            printf("%d",a);
            a++;
        }
        nst--;
        nsp+=2;
        printf("\n");
    }
}