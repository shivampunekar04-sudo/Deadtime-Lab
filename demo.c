#include "gate.h"
#include <stdio.h>
int main(void) {
    Gate g = {0};
    puts("clock,request,high,low");
    for (int i=0;i<24;i++) {
        Drive req = i==10 ? OFF : i%8<4 ? HIGH : LOW;
        Drive out = tick(&g,req,2);
        printf("%d,%d,%d,%d\n",i,req,out==HIGH,out==LOW);
    }
}
