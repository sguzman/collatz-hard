# Following the signals through CH-04

The board uses two four-bit adders and two quad multiplexers. Input switches represent n3,n2,n1,n0 (weights 8,4,2,1). The lowest bit controls both multiplexers. No clock is required.

## Worked example: 7

n = 0111. The shifted operand is 00001110 (14); the unshifted operand is 00000111 (7). U1 adds the low nibbles 7+14+1=22, emitting low nibble 0110 and carry 1. U2 adds 0+0+1, emitting upper nibble 0001. The muxes select the odd result, 010110 (22). The LEDs with weights 16,4,2 illuminate.

## Worked example: 14

n = 1110. The odd arithmetic path still computes 43, but it is not selected. The right-shift wiring produces 000111 (7); the muxes select that value. The LEDs with weights 4,2,1 illuminate.

## Study questions

- Why is six-bit output necessary? Compare inputs 9 and 15.
- Why does U2 receive n3 on its least significant shifted operand input?
- Why is carry-in on U1 permanently high?
- Why is zero an invalid sentinel rather than a valid positive Collatz result?
- Why can LEDs briefly glitch while changing switches?

Compare each answer against verification/truth-table.csv and hardware/rev-a/netlist.json. The generated KiCad schematic uses named nets, so a repeated name denotes the same electrical node. The HDL and ideal pin-level simulator check stable logical states, not timing or analog behavior.

## Evidence

The KiCad 9.0.9 native export was checked against all 123 physical pins; ERC passed without errors or warnings at c550091. See https://github.com/sguzman/collatz-hard/actions/runs/47358854394 . This does not establish PCB manufacturability or component loading.
