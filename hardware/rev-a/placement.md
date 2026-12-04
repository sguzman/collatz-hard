# Placement candidate

100 × 70 mm two-layer through-hole board. Input switches across the top, pull-down resistors below, two adders followed by two multiplexers in the center, and output resistor/LED rows below. Power entry on the left, output header on the right. Decoupling capacitors near IC supply pins. Positions are provisional; courtyard clearance, mounting holes, connector polarity/keying, actual pin mapping, trace routing, ground plane and silkscreen require further work.

The generator uses KiCad's own pcbnew Python API to load real installed library footprints and assign pad nets from the verified schematic's canonical netlist. Python is used here solely because it is KiCad's native scripting API; no pip dependencies. The output is a native .kicad_pcb candidate, not a routed design. DRC is diagnostic at this stage and expected to show unconnected nets. No DRC waiver is authorized.

Run with the system Python that ships pcbnew, or use the CI artifact. Set KICAD9_FOOTPRINT_DIR if the installed library lives elsewhere. Native generation is pending CI. No manufacturing.
