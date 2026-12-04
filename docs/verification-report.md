# CH-04 refined Rev A — verification ledger

Digital study only; not released for fabrication. Design source pinned to 8ebb0791ea662fe27c707ef738fb58cde280b9e7. Prior baseline and manufacturing-draft are historical, not the refined design.

| Evidence | Result | Reproduction or source |
|---|---|---|
| Stable pin-level model | 16/16 | node verification/pin-test.mjs |
| HDL and synthesis | CI passed | https://github.com/sguzman/collatz-hard/actions/runs/47419978744 |
| Native Logisim | CI passed | https://github.com/sguzman/collatz-hard/actions/runs/47420005311 |
| Native schematic | 123 physical pins matched; zero ERC violations | https://github.com/sguzman/collatz-hard/actions/runs/47419978746 |
| PCB | 123 physical pads matched, 250 tracks/vias, zero DRC violations, unconnected pads and footprint errors after ground fill | https://github.com/sguzman/collatz-hard/actions/runs/47419978575 |
| Export | 30 files; 29 manifest checks passed; independent repeat DRC clean | https://github.com/sguzman/collatz-hard/actions/runs/47421210750 |
| Combined drill geometry | 127 plated and 4 nonplated holes matched | same export run |
| Split drill files | independently verified every coordinate, diameter and plating: 127 PTH + 4 NPTH | https://github.com/sguzman/collatz-hard/actions/runs/47425156590 |
| STEP | 31 component references logged; 27,076 STEP entities | same export run; visual completeness not yet checked |
| Visual review | top and oblique PNGs inspected; all 4 switch weights, 6 LED weights, both power polarity labels visible in top view; all 31 electrical bodies appear present | bottom render and both single-page PDFs also inspected; human QA outstanding; assembly plot is faint at full-page zoom |
| Permanent preservation | 30 files confirmed in Git | 54739e65d0cff3e5ceea74e020210ca61d82f1b5; preservation run 47423783297 |

## What this proves and what it does not

The stable logic model and HDL agree with the specified Collatz function. Native KiCad checks establish consistency of named electrical connections and geometric rule compliance. The power and timing estimates in electrical-review.md are analytical only. No physical prototype, measured timing, emissions, temperature, switch bounce, supplier fit, reverse polarity protection, or manufacturing qualification. Output settling is required; no automatic iteration. Nix lock and local dev shell verification are not established by Ubuntu CI. Router attempted network telemetry; offline operation not established.

## Study sequence

1. Use verification/truth-table.csv and docs/logic-walkthrough.md to follow n=7 and n=14.
2. Open logic/CH04.circ in Logisim Evolution; test every input and compare binary LED weights.
3. Open the refined schematic PDF; follow N0, carry C4, and output Y0 by matching net labels.
4. Inspect native PCB, front/back SVG and assembly PDF; identify J1 pin 1, the four input switches and six LEDs.
5. Open STEP in a CAD viewer; inspect component height, mounting holes and connector.
6. Inspect both drill files and seven Gerber layers in Gerber Viewer. Run sha256sum -c SHA256SUMS in the extracted package. Do not submit these files for fabrication.

Current package download: https://github.com/sguzman/collatz-hard/actions/runs/47421210750/artifacts/15888650723

Final audit at 953df44: all seven latest workflows passed; 29/29 preserved manifest entries rechecked; split Excellon geometry matched native board; 16/16 pin-model states passed. Downloaded exact release ZIP and checked manifest again locally; inspected bottom render, schematic and assembly PDF raster previews. Schematic uses repeated named nets rather than long wire runs, and fits page. Assembly plot is native-scale and low contrast at full-page zoom; top render is clearer for placement study. No physical testing or STEP interference analysis.
