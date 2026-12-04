"""Audit the one or more Excellon files against board geometry."""
import collections
import re
import sys
from pathlib import Path
import pcbnew as pcb

board = pcb.LoadBoard(sys.argv[1])
assert len(sys.argv) >= 3
observed = collections.Counter()
for filename in sys.argv[2:]:
    lines = Path(filename).read_text().splitlines()
    tools = {}
    plating = None
    current = None
    for line in lines:
        if "TA.AperFunction," in line:
            plating = "NPTH" if ",NonPlated," in line else "PTH"
        m = re.fullmatch(r"T(\d+)C([\d.]+)",line)
        if m:
            assert plating
            tools[m[1]] = (plating,round(float(m[2]),3))
        m = re.fullmatch(r"T(\d+)",line)
        if m:
            current = tools[m[1]]
        m = re.fullmatch(r"X(-?[\d.]+)Y(-?[\d.]+)",line)
        if m:
            assert current
            observed[(*current,round(float(m[1]),3),round(-float(m[2]),3))] += 1

def key(plating,diam,pos):
    return (plating,round(pcb.ToMM(diam),3),round(pcb.ToMM(pos.x),3),round(pcb.ToMM(pos.y),3))
expected = collections.Counter()
for fp in board.GetFootprints():
    for pad in fp.Pads():
        d = pad.GetDrillSize()
        if d.x:
            assert d.x == d.y, "Slot requires explicit audit"
            expected[key("NPTH" if pad.GetAttribute()==pcb.PAD_ATTRIB_NPTH else "PTH",d.x,pad.GetPosition())] += 1
for track in board.GetTracks():
    if isinstance(track,pcb.PCB_VIA):
        expected[key("PTH",track.GetDrillValue(),track.GetPosition())] += 1
assert expected == observed, (expected-observed,observed-expected)
print("PASS: every drill coordinate, diameter and plating class matches board")
print(collections.Counter({kind:sum(n for k,n in observed.items() if k[0]==kind) for kind in ("PTH","NPTH")}))
