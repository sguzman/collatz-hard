#!/usr/bin/env bash
set -euo pipefail
src=build/verified/ground/collatz-hard.kicad_pcb
out=build/refined
mkdir -p "$out"/{gerber,drill,mechanical,views,schematic,source}
mkdir -p ~/.config/kicad/9.0
cp /usr/share/kicad/template/fp-lib-table ~/.config/kicad/9.0/fp-lib-table
test -s "$src"
kicad-cli pcb drc --exit-code-violations -o "$out/drc.rpt" "$src"
for line in '** Found 0 DRC violations **' '** Found 0 unconnected pads **' '** Found 0 Footprint errors **'; do
    grep -Fx "$line" "$out/drc.rpt"
done
kicad-cli pcb export gerbers --layers F.Cu,B.Cu,F.Mask,B.Mask,F.Silkscreen,B.Silkscreen,Edge.Cuts -o "$out/gerber/" "$src"
kicad-cli pcb export drill --format excellon --excellon-separate-th -o "$out/drill/" "$src"
kicad-cli pcb export step --subst-models -o "$out/mechanical/CH04.step" "$src"
kicad-cli pcb export svg --layers F.Cu,F.Silkscreen,Edge.Cuts -o "$out/views/top.svg" "$src"
kicad-cli pcb export svg --layers B.Cu,Edge.Cuts -o "$out/views/bottom.svg" "$src"
kicad-cli pcb export pdf --layers F.Fab,F.Silkscreen,Edge.Cuts -o "$out/views/assembly.pdf" "$src"
for side in top bottom; do
    kicad-cli pcb render --side "$side" --width 1600 --height 1200 -o "$out/views/$side.png" "$src"
done
kicad-cli pcb render --side top --rotate '35,0,25' --width 1600 --height 1200 -o "$out/views/oblique.png" "$src"
cp "$src" "$out/CH04.kicad_pcb"
cp build/schematic/{collatz.pdf,collatz.xml,erc.rpt} "$out/schematic/"
cp hardware/rev-a/{collatz-hard.kicad_sch,CH.kicad_sym,bom.csv,netlist.json,placement.json} "$out/source/"
test "$(find "$out/gerber" -type f -size +0c | wc -l)" -ge 7
test "$(find "$out/drill" -name '*.drl' -type f -size +0c | wc -l)" -eq 2
grep -l 'TF.FileFunction,Plated' "$out"/drill/*.drl
grep -l 'TF.FileFunction,NonPlated' "$out"/drill/*.drl
# Repeat the independent geometry comparison on a temporary combined drill export.
mkdir -p build/audit
kicad-cli pcb export drill --format excellon -o build/audit/ "$src"
/usr/bin/python3 hardware/rev-a/audit-drills.py "$src" build/audit/collatz-hard.drl | tee "$out/drill-audit.txt"
for f in "$out"/views/{top,bottom,oblique}.png "$out"/views/assembly.pdf "$out"/mechanical/CH04.step "$out"/schematic/collatz.pdf; do test -s "$f"; done
printf '%s\n' 'CH-04 REFINED REV A — DIGITAL STUDY ONLY — NOT RELEASED FOR FABRICATION' 'Source commit: 8ebb0791ea662fe27c707ef738fb58cde280b9e7' 'Routing run: 47419978575; schematic run: 47419978746' > "$out/README.txt"
(cd "$out" && find . -type f ! -name SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS && sha256sum -c SHA256SUMS)
