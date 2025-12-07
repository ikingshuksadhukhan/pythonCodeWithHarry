//    *
//   ***
//  *****
// *******
//  *****
//   ***
//    *
#include<stdio.h>
int main(){
    int n=4;
    int a=1;
    for(int i=1;i<=n;i++){
        for(int k=1;k<=n-i;k++){
            printf(" ");
        }
        for(int j=1;j<=a;j++){
            printf("*");
        }
        a=a+2;
        printf("\n");
    }
    static  int b=5;
    for(int l=1;l<=3;l++){
        for(int p=1;p<=l;p++){
            printf(" ");
        }
        // static  int b=5;
        for(int m=1;m<=b;m++){
            printf("*");
        }
        b=b-2;
        printf("\n");

    }
}