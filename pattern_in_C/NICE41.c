// 1111
// 1222
// 1233
// 1234
// min(i,j)
#include<stdio.h>
int  min(int a,int b){
    if(a>=b) return b;
    else return a;
  
}
int main(){
    int n;
    for(int i=1;i<=4;i++){
        for(int j=1;j<=4;j++){
            int a=i;
            int b=j;
            printf("%d",min(a,b));
        }
        printf("\n");
       }
}
