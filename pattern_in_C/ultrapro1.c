//    1
//   121
//  12321
// 1234321
//me
#include <stdio.h>
void main() {
    int n=4;
    for(int i=1;i<=n;i++) {
        for(int l=1;l<=n-i;l++) { 
            printf(" ");
        }
        for(int k=1;k<=i;k++) {
            printf("%c",k+64);
        }
        // if(i!=1) {
             int a=i-1;
        
         for(int j=1;j<=i-1;j++) { //look here
            
             printf("%c",a+64);
            a--;
       // }
    }
    
        printf("\n");
}
    }
