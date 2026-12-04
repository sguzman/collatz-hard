# Collatz Hard

**CH-04 Rev A — educational, discrete-logic Collatz successor board**

A digital hardware engineering laboratory, following one mathematical operation from requirements through RTL, gate synthesis, chip-level schematics, PCB layout, simulation and virtual manufacturing outputs. No physical purchases or fabrication are authorized.

Input: unsigned four-bit integer 1–15, entered via switches. Output: six binary LEDs and header, showing exactly one application of C(n) = n/2 for even n or 3n+1 for odd n. Zero is invalid and yields zero; no automatic feedback, clock, microcontroller or firmware. The largest result is 46 (15 → 46). See [specification](docs/specification.md).

## Study order

1. [Mathematical and electrical specification](docs/specification.md)
2. [Truth table](verification/truth-table.csv) and [pin-level design](hardware/rev-a/netlist.json).
3. [HDL](rtl/) and [verification](verification/): run simulations and synthesize gates.
4. [Hardware roadmap and acceptance gates](docs/roadmap.md).
5. [Tool guide](docs/toolchain.md) and [project state](STATUS.md).

## Quick start

```sh
nix develop
make test
make synth
```

Nix lock and external simulator checks are pending; make pin-test uses standalone Node.js with no dependencies or npm. See STATUS.md for evidence and unfinished work. Do not manufacture from the preliminary design.
