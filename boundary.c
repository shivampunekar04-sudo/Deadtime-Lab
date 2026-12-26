#include "gate.h"
#include <assert.h>
int main(void) {
    Gate g={0};
    assert(tick(&g,HIGH,0)==HIGH);
    assert(tick(&g,(Drive)99,UINT16_MAX)==OFF);
    for(unsigned i=1;i<UINT16_MAX;i++)
        assert(tick(&g,LOW,0)==OFF);
    assert(tick(&g,LOW,0)==LOW);
}
