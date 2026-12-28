#include "gate.h"
#include <stdio.h>
#include <stdlib.h>
#include <errno.h>

int main(int argc, char **argv) {
    if (argc != 2) return 2;
    char *end;
    errno = 0;
    long delay = strtol(argv[1], &end, 10);
    if (errno || end == argv[1] || *end || delay < 0 || delay > UINT16_MAX) return 2;
    Gate gate = {0};
    int c;
    while ((c = getchar()) != EOF) {
        if (c == '\n' || c == '\r') continue;
        if (c < '0' || c > '2') return 2;
        putchar('0' + tick(&gate, (Drive)(c-'0'), (uint16_t)delay));
    }
    putchar('\n');
    return ferror(stdin) || ferror(stdout);
}
