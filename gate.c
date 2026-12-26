#include "gate.h"

Drive tick(Gate *g, Drive request, uint16_t dead) {
    if (request != LOW && request != HIGH) request = OFF;
    if (g->output != OFF && g->output != request) {
        g->output = OFF;
        g->wait = dead;
    }
    if (g->wait) {
        --g->wait;
        return OFF;
    }
    return g->output = request;
}
