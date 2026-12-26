#ifndef GATE_H
#define GATE_H
#include <stdint.h>
typedef enum { OFF, LOW, HIGH } Drive;
typedef struct { Drive output; uint16_t wait; } Gate;
// Initialize with {0}. Call once per clock. OFF also models a shutdown.
Drive tick(Gate *g, Drive request, uint16_t dead);
#endif
