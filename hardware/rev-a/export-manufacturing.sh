#!/usr/bin/env bash
set -euo pipefail
src=build/verified/ground/collatz-hard.kicad_pcb
out=build/manufacturing
mkdir -p "$out"/{gerber,drill,mechanical,views}
mkdir -p ~/.config/kicad/9.0
cp /usr/share/kicad/template/fp-lib-table ~/.config/kicad/9.0/fp-lib-table
test -s "$src"
kicad-cli pcb drc --exit-code-violations -o "$out/drc.rpt" "$src"
for line in '** Found 0 DRC violations **' '** Found 0 unconnected pads **' '** Found 0 Footprint errors **'; do
    grep -Fx "$line" "$out/drc.rpt"
done
kicad-cli pcb export gerbers --layers F.Cu,B.Cu,F.Mask,B.Mask,F.Silkscreen,B.Silkscreen,Edge.Cuts -o "$out/gerber/" "$src"
kicad-cli pcb export drill --format excellon -o "$out/drill/" "$src"
kicad-cli pcb export step --subst-models -o "$out/mechanical/CH04.step" "$src"
kicad-cli pcb export svg --layers F.Cu,F.Silkscreen,Edge.Cuts -o "$out/views/top.svg" "$src"
kicad-cli pcb export svg --layers B.Cu,Edge.Cuts -o "$out/views/bottom.svg" "$src"
test -s "$out/mechanical/CH04.step"
test -s "$out/views/top.svg"
test -s "$out/views/bottom.svg"
test "$(find "$out/gerber" -type f -size +0c | wc -l)" -ge 7
test "$(find "$out/drill" -name '*.drl' -type f -size +0c | wc -l)" -ge 1
cp "$src" "$out/CH04.kicad_pcb"
printf '%s\n' 'DIGITAL ENGINEERING DRAFT — NOT RELEASED FOR FABRICATION' 'Source: routing run 47392959496, commit d7fd524.' > "$out/README.txt"
(cd "$out" && find . -type f ! -name SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS && sha256sum -c SHA256SUMS)
