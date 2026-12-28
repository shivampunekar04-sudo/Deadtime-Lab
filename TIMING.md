# From command spacing to conduction margin
Run on Linux with a C11 compiler, GNU Make and Python 3.10+.

    make -f timing.mk timing-check
    cc -std=c11 replay.c gate.c -o replay
    echo 22221111 | ./replay 2
    python3 audit.py ./replay

The replay takes 0 for off, 1 for low side and 2 for high side. The example
returns 22220011. Use a fresh process for each trace. Invalid input exits 2.
Compare audit output with clearance.csv.

Model the high side with 12 ns minimum turn-on and 65 ns maximum turn-off.
Use 20 and 40 ns respectively for the low side. For each direction require
gap × tick + incoming turn-on − outgoing turn-off ≥ 10 ns.
Take the larger of the two rounded-up requirements. At 20 ns per clock,
two ticks give −5 ns (overlap) and three give +15 ns. The audit measures
seven reversals in four periods at each setting using the C controller.

These are hypothetical edge delays. The audit assumes long alternating pulses,
fixed delays and no retriggering during turn-off. It excludes temperature,
jitter, parasitic conduction and device faults. This is a host simulation only.
