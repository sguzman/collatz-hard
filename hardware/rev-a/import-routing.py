"""Import a routing session into the exact placement that generated its DSN."""
import sys
import json
from pathlib import Path
import pcbnew as pcb
base, session, out = map(Path, sys.argv[1:])
board = pcb.LoadBoard(str(base))
assert pcb.ImportSpecctraSES(board, str(session)), "SES import failed"
tracks = list(board.GetTracks())
assert tracks, "No routed copper imported"
pcb.SaveBoard(str(out), board)
# Verify that importing copper did not change any electrical pad assignments.
source = json.loads((Path(__file__).resolve().parent / "netlist.json").read_text())
expected = {p["ref"]:p["pins"] for p in source["parts"]}
saved = pcb.LoadBoard(str(out))
seen = set()
count = 0
for fp in saved.GetFootprints():
    ref = fp.GetReference()
    if ref in {f"H{i}" for i in range(1,5)}:
        assert all(not pad.GetNetname() for pad in fp.Pads())
        continue
    assert ref in expected and ref not in seen, ref
    seen.add(ref)
    numbers = set()
    for pad in fp.Pads():
        num = int(pad.GetNumber())
        assert 1 <= num <= len(expected[ref])
        assert pad.GetNetname() == (expected[ref][num-1] or ""), (ref,num)
        numbers.add(num)
        count += 1
    assert numbers == set(range(1,len(expected[ref])+1))
assert seen == set(expected)
print(f"PASS: routed board electrical parity ({count} physical pads)")
print(f"Imported {len(tracks)} track/via items")
