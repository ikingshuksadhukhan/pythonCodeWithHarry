//    ****
//   ****
//  ****
// ****
#include <stdio.h>
void main () {
    int n=4;
    for(int i=1;i<=n;i++) {
        for(int j=1;j<=(7-4+1)-i;j++) {
            printf(" ");
        }
        for(int k=1;k<=n;k++) {
            printf("*");

        }
        printf("\n");
    }
}
