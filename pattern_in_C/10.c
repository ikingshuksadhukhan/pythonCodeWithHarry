// ******
// *    *
// *    *
// ******
#include <stdio.h>
void main() {
    int r=4;
    int c=6;
    for(int i=1;i<=r;i++) {
        for(int j=1;j<=c;j++) {
            // if(i==1 || i==r)  printf("*");
            
            // else if(j==1 ||j==c) printf("*");
                
            // else printf(" ");
            // }
              if(i==1 || i==r || j==1 ||j==c)  printf("*");
              else printf(" ");
            
              }
            
        printf("\n");
    }
}
