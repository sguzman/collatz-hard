"""Create an unrouted KiCad board with genuine installed footprints.
Run using KiCad's system Python (pcbnew), not a pip package.
"""
import json
from pathlib import Path
import os
import pcbnew as pcb

here = Path(__file__).resolve().parent
source = json.loads((here / "netlist.json").read_text())
layout = json.loads((here / "placement.json").read_text())
root = Path(os.environ.get("KICAD9_FOOTPRINT_DIR", "/usr/share/kicad/footprints"))
board = pcb.BOARD()
board.SetCopperLayerCount(2)
def point(x,y):
    return pcb.VECTOR2I(pcb.FromMM(x), pcb.FromMM(y))
nets = {}
for name in sorted({n for p in source["parts"] for n in p["pins"] if n}):
    net = pcb.NETINFO_ITEM(board, name)
    board.Add(net)
    nets[name] = net
assert set(layout["placements"]) == {p["ref"] for p in source["parts"]}
for part in source["parts"]:
    ref = part["ref"]
    lib, name = part["footprint"].split(":")
    path = root / (lib + ".pretty")
    fp = pcb.FootprintLoad(str(path), name)
    if fp is None:
        raise RuntimeError(f"Missing footprint {part['footprint']}")
    fp.SetFPID(pcb.LIB_ID(lib, name))
    fp.SetReference(ref)
    fp.SetValue(part["part"])
    x,y,angle = layout["placements"][ref]
    fp.SetPosition(point(x,y))
    fp.SetOrientationDegrees(angle)
    board.Add(fp)
    found = set()
    for pad in fp.Pads():
        number = pad.GetNumber()
        assert number.isdecimal() and 1 <= int(number) <= len(part["pins"]), (ref,number)
        found.add(number)
        net = part["pins"][int(number)-1]
        if net is not None:
            pad.SetNet(nets[net])
    assert found == {str(i+1) for i in range(len(part["pins"]))}, (ref,found)
x1,y1,x2,y2 = layout["outline"]
corners = [(x1,y1),(x2,y1),(x2,y2),(x1,y2)]
for a,b in zip(corners,corners[1:]+corners[:1]):
    edge = pcb.PCB_SHAPE()
    edge.SetShape(pcb.SHAPE_T_SEGMENT)
    edge.SetStart(point(*a))
    edge.SetEnd(point(*b))
    edge.SetLayer(pcb.Edge_Cuts)
    edge.SetWidth(pcb.FromMM(0.05))
    board.Add(edge)
out = here / "collatz-hard.kicad_pcb"
pcb.SaveBoard(str(out),board)
# Export a Specctra DSN for the next routing stage. No traces added yet.
if not pcb.ExportSpecctraDSN(board, str(here / 'collatz-hard.dsn')):
    raise RuntimeError('DSN export failed')
check = pcb.LoadBoard(str(out))
expected = {p["ref"]:p["pins"] for p in source["parts"]}
for fp in check.GetFootprints():
    ref = fp.GetReference()
    for pad in fp.Pads():
        n = expected[ref][int(pad.GetNumber())-1]
        assert pad.GetNetname() == (n or ""), (ref,pad.GetNumber(),pad.GetNetname(),n)
    del expected[ref]
assert not expected
print("PASS: 31 footprints loaded; saved board pad nets match source. UNROUTED.")
