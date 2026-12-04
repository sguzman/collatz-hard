# CH-04 Rev A electronic schematic (draft)

Open `collatz-hard.kicad_sch` in KiCad Schematic Editor. Custom symbols are embedded; CH.kicad_sym and sym-lib-table permit future editing. The four IC symbols use physical DIP pin order. Repeated net labels indicate electrical connections even without visible continuous wires. The canonical source is netlist.json, and the generator reproduces the schematic/library (standalone Node.js; no npm). Do not overwrite manual changes without first updating the generator/source.

Generated candidate uses 31 physical components plus two virtual power flags. Native KiCad parser, ERC, exported-netlist equivalence, symbol appearance, footprint existence and actual PCB layout are not verified yet. Check them before treating the schematic as released.

```sh
node hardware/rev-a/generate-schematic.mjs
kicad-cli sch erc --exit-code-violations hardware/rev-a/collatz-hard.kicad_sch
```
