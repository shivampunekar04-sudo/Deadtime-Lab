# Deadtime Lab
What happens to a six-clock PWM pulse when each transition costs two clocks?

A C11 half-bridge command simulator. The 16-clock example below counts the fourth period.

| Gap | High clocks | Low clocks | Both off |
|---:|---:|---:|---:|
| 0 | 6 | 10 | 0 |
| 2 | 4 | 8 | 4 |
| 4 | 2 | 6 | 8 |

## Run
Use GCC, GNU Make and diff on Linux or WSL.

    make check
    ./demo
    gcc -std=c11 gate.c sweep.c -o sweep
    ./sweep

The demo requests HIGH (2), LOW (1) and a shutdown (0) at clock 10.
Compare example.csv with the output. Change the gap in demo.c to explore recovery.
The regression fixture represents the original settings.

## Timing contract
Start off with no pending delay. A falling command starts D complete off slots including
the current slot. Requests during this interval cannot shorten it. At expiry the latest
request wins. D=0 allows immediate reversal for comparison. Invalid requests map to OFF.
For D at least six the short high pulse can disappear. See sweep.csv.

The independent deadline oracle checks every ten-clock ternary input for gaps 0 through 4.
Boundary tests exercise shutdown and the full 16-bit wait. This host simulation excludes
gate propagation, transistor turn-off, jitter and physical interlocks. No power stage was driven.
