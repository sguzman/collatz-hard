# Execution roadmap (authorized digital design only)

| Gate | Deliverables | Acceptance |
|---|---|---|
| G0 specification | requirements, architecture, pin map, truth table | no ambiguity; 16-state pin model passes |
| G1 HDL | parameterized SystemVerilog and VHDL, testbench, waveforms, synthesis | Icarus and GHDL exhaustive tests, Verilator lint, Yosys SAT proof for fixed board width |
| G2 educational simulation | native Logisim Evolution circuit, optionally CircuitJS | open and run; all states correct |
| G3 electrical design | native KiCad schematic, BOM, annotated connections, symbols/footprints | ERC pass, independent pin/polarity review, netlist matches canonical map |
| G4 physical design | native KiCad board, placement, routing, ground plane, mounting and labels | schematic parity, zero unexplained DRC/unconnected errors, 3D visual review |
| G5 release package | schematic PDF, BOM, Gerbers, drill, assembly drawing, STEP/render, checksums | export logs and inspection; virtual manufacturing only |
| G6 study materials | tutorial, annotated images, signal walkthrough, glossary, verification report | reproducible commands, honest evidence ledger and final limitations |

Work in this repository on main; preserve existing license, if any. No additional board revisions, FPGA implementation or ASIC work until CH-04 is complete and separately authorized. HDL synthesis illustrates gates; it does not automatically produce the discrete IC board.

## Hardware closeout

G0–G6 closed for the approved digital educational scope on 2026-12-04 after owner visual acceptance and automated audit. Immutable refined release: 54739e65d0cff3e5ceea74e020210ca61d82f1b5. No additional hardware revision authorized. Follow [website roadmap](website-roadmap.md) for the separate presentation campaign.
