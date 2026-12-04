"""Import a routing session into the exact placement that generated its DSN."""
import sys
from pathlib import Path
import pcbnew as pcb
base, session, out = map(Path, sys.argv[1:])
board = pcb.LoadBoard(str(base))
assert pcb.ImportSpecctraSES(board, str(session)), "SES import failed"
tracks = list(board.GetTracks())
assert tracks, "No routed copper imported"
pcb.SaveBoard(str(out), board)
print(f"Imported {len(tracks)} track/via items")
