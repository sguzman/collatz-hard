# Durable project state

Scope: one CH-04 Rev A digital design; no fabrication. Baseline established 2026-12-03 (Mexico local date).

- G0: requirements and preliminary 31-component design intent (canonical JSON; count in BOM), actual TI DIP pin diagrams reviewed. PASS: 16/16 pin-level states, support connection checks; ideal digital model only.
- G1: SystemVerilog, VHDL, tests, synthesis and formal commands authored; CI configured, execution pending. Nix flake authored but lock and package resolution pending.
- G2: native Logisim and electrical simulation pending.
- G3: KiCad native schematic and ERC pending. Footprint candidates, LED/load, connector, polarity review pending.
- G4: PCB layout, routing and DRC pending.
- G5: exports/renders pending.
- G6: study guide pending.

Next: inspect CI run and correct any actual failures, then create a native Logisim circuit and native KiCad schematic; keep canonical pin map synchronized. Add pin-to-schematic netlist equivalence test. Lock Nix inputs using a real Nix environment. Do not call this fabrication-ready.
