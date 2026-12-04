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
    if ref == "C5":
        fp.Reference().SetPosition(point(x+1,y+4.0))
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
# Mechanical holes use standard non-plated M3 clearance footprints.
for i,(x,y) in enumerate(layout["mounting_holes"],1):
    fp = pcb.FootprintLoad(str(root / "MountingHole.pretty"), "MountingHole_3.2mm_M3")
    assert fp is not None
    fp.SetFPID(pcb.LIB_ID("MountingHole","MountingHole_3.2mm_M3"))
    fp.SetReference(f"H{i}")
    fp.SetValue("M3")
    fp.SetPosition(point(x,y))
    fp.Reference().SetVisible(False)
    board.Add(fp)

def label(s,x,y,size=1.2):
    item = pcb.PCB_TEXT(board)
    item.SetText(s)
    item.SetPosition(point(x,y))
    item.SetLayer(pcb.F_SilkS)
    item.SetTextSize(point(size,size))
    item.SetTextThickness(pcb.FromMM(0.18))
    board.Add(item)

label("CH-04  REV A",150,99.5)
for i in range(4):
    x,y,_ = layout["placements"][f"SW{i+1}"]
    label(f"N{i} / {2**i}",x+3.81,y-5.8,0.9)
for i in range(6):
    x,y,_ = layout["placements"][f"D{i+1}"]
    label(f"Y{i} / {2**i}",x+1.27,y-6.0,0.9)
label("1 +5V",108,69,0.9)
label("2 GND",108,81.5,0.9)
out = here / "collatz-hard.kicad_pcb"
pcb.SaveBoard(str(out),board)
# Export a Specctra DSN for the next routing stage. No traces added yet.
if not pcb.ExportSpecctraDSN(board, str(here / 'collatz-hard.dsn')):
    raise RuntimeError('DSN export failed')
check = pcb.LoadBoard(str(out))
expected = {p["ref"]:p["pins"] for p in source["parts"]}
for fp in check.GetFootprints():
    ref = fp.GetReference()
    if ref in {f"H{i}" for i in range(1,5)}:
        assert all(not pad.GetNetname() for pad in fp.Pads())
        continue
    for pad in fp.Pads():
        n = expected[ref][int(pad.GetNumber())-1]
        assert pad.GetNetname() == (n or ""), (ref,pad.GetNumber(),pad.GetNetname(),n)
    del expected[ref]
assert not expected
print("PASS: 31 electrical footprints loaded; four mechanical holes added; saved electrical pad nets match source. UNROUTED.")
