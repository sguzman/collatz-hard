# Physical review — routed baseline

The first routed candidate has 31 components, 274 track/via items and no KiCad DRC violations, missing connections or footprint errors. This is not final release signoff. The actual downloaded artifact ZIP SHA-256 was verified against the upload log: 0580796a98cb609472c1084b88c6254d10aac04bada52588c1cf2fbe5667f643. The exact PCB and SES hashes are recorded in baseline.sha256.

Next physical iteration:
- Add four mechanical mounting holes with board-edge and copper keepout review.
- Add readable input/output bit weights and supply polarity labels.
- Resolve requirement for a keyed power connector; existing two-pin header is not keyed.
- Review local bypass placement and power/ground return paths; implement ground fill where appropriate and re-run DRC.
- Compare routed board pad nets against canonical netlist independently, not just routing connectivity.
- Review actual orderable parts and LED current/loading; no physical test claims.
- Export STEP, board images, Gerbers, drill files and assembly documentation only after the revised board passes.

The first candidate remains an immutable reference, not the final design.
