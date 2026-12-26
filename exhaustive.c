#include "gate.h"
#include <assert.h>
#include <stdio.h>
int main(void) {
    unsigned runs=0;
    for (int d=0;d<=4;d++) for(int code=0;code<59049;code++) {
        Gate g={0};
        int next=0, digits=code;
        Drive prev=OFF;
        for(int t=0;t<10;t++, digits/=3) {
            Drive req=digits%3;
            if(prev!=OFF && req!=prev) next=t+d;
            Drive expected=t<next ? OFF : req;
            assert(tick(&g,req,d)==expected);
            prev=expected;
        }
        runs++;
    }
    printf("%u traces passed\n",runs);
}
