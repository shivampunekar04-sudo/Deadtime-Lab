#include "gate.h"
#include <stdio.h>
int main(void) {
    puts("gap,high_ticks,low_ticks,blank_ticks");
    for(int d=0;d<8;d++) {
        Gate g={0};
        int count[3]={0};
        for(int i=0;i<64;i++) {
            Drive x=tick(&g,i%16<6?HIGH:LOW,d);
            if(i>=48) count[x]++;
        }
        printf("%d,%d,%d,%d\n",d,count[HIGH],count[LOW],count[OFF]);
    }
}
