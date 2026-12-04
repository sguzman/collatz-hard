# Toolchain

| Tool | What to learn |
|---|---|
| Logisim Evolution | logic components, bit buses, combinational simulation |
| Icarus Verilog | HDL elaboration and simulation, VCD |
| Verilator | static HDL diagnostics |
| GHDL | alternate HDL semantics |
| GTKWave | inspect signal transitions |
| Yosys / ABC | technology-independent gate synthesis, SAT |
| KiCad | electrical schematic, PCB, ERC/DRC, fabrication exports, 3D viewer |
| ngspice | optional electrical experiments; digital IC models require separate validation |
| GitHub Actions | automated repeatable verification |

Use `nix develop` for HDL tools and `nix develop .#eda` for the desktop tools (large downloads; separate shell). Branch pin is nixos-25.11; generate and commit flake.lock once Nix is available. No npm dependencies. Local test: `make test`; `make synth`; `gtkwave build/collatz.vcd`. GUI apps: `logisim-evolution` and `kicad`. Read tool logs; absence of a tool is not a passing test. The board's separate EDA validation is a later gate.
