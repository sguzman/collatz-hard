# Learning from the virtual manufacturing package

The verified engineering draft is available at https://github.com/sguzman/collatz-hard/actions/runs/47396750883/artifacts/15874021529 . It is not approved for fabrication.

## Inspection sequence

1. Open CH04.kicad_pcb in KiCad PCB Editor. Toggle F.Cu and B.Cu to study routed signals and ground copper. Use the net highlight tool to follow N0 and GND.
2. Open KiCad Gerber Viewer and load all seven Gerber layers plus the Excellon file. Inspect the board outline, copper, solder mask openings and silkscreen separately.
3. Open mechanical/CH04.step in FreeCAD or another STEP-capable mechanical CAD program. Inspect the overall board and individual component bodies; check the four mounting holes. The export log lists 31 components and 25,793 STEP entities; entity count is not a count of physical parts.
4. Compare views/top.svg and views/bottom.svg. They are plots of PCB layers, not photorealistic 3D renders.
5. Run sha256sum -c SHA256SUMS from the package root. This checks artifact integrity, not circuit correctness.

## Manufacturing concepts

Copper forms electrical connections; solder mask protects copper while exposing pads; silkscreen identifies components and operation; the outline defines the milled perimeter. Excellon describes drill tool sizes and positions. STEP expresses three-dimensional mechanical geometry, not electrical connectivity. A Gerber job file accompanies the layer files.

The current Excellon export produced one drill file. Plated and non-plated hole classification needs a dedicated audit and possibly separate exports before a final manufacturing package. KiCad DRC reports zero violations but does not guarantee supplier-specific manufacturability, actual electrical behavior, or component fit. No purchases or physical production are authorized.
