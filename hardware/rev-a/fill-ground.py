"""Add a bottom-layer GND pour to a routed candidate, preserving existing tracks."""
import sys
from pathlib import Path
import json
import pcbnew as pcb

src, dst = map(Path, sys.argv[1:])
board = pcb.LoadBoard(str(src))
layout = json.loads((Path(__file__).resolve().parent / "placement.json").read_text())
x1,y1,x2,y2 = layout["outline"]
def pt(x,y):
    return pcb.VECTOR2I(pcb.FromMM(x),pcb.FromMM(y))
zone = pcb.ZONE(board)
zone.SetLayer(pcb.B_Cu)
zone.SetNetCode(board.FindNet("GND").GetNetCode())
zone.SetLocalClearance(pcb.FromMM(0.3))
zone.SetThermalReliefGap(pcb.FromMM(0.3))
zone.SetThermalReliefSpokeWidth(pcb.FromMM(0.3))
zone.SetMinThickness(pcb.FromMM(0.25))
outline = zone.Outline()
outline.NewOutline()
for x,y in [(x1+1,y1+1),(x2-1,y1+1),(x2-1,y2-1),(x1+1,y2-1)]:
    outline.Append(int(pcb.FromMM(x)),int(pcb.FromMM(y)))
board.Add(zone)
board.BuildConnectivity()
pcb.ZONE_FILLER(board).Fill(board.Zones())
assert zone.IsFilled(), "Ground zone not filled"
pcb.SaveBoard(str(dst),board)
saved = pcb.LoadBoard(str(dst))
assert len(list(saved.Zones())) == 1
assert list(saved.Zones())[0].GetNetname() == "GND"
assert len(list(saved.GetTracks())) == len(list(board.GetTracks()))
print("PASS: filled bottom GND zone saved and reloaded")
