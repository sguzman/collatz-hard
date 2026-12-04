# Gate-level interactive model

Open CH04.circ in Logisim Evolution. Use the poke tool to toggle N0–N3, and read Y0–Y5. The lower area exposes every XOR, AND, OR and NOT gate in the ripple-carry and parity selection paths. Named tunnels join matching signal labels. This is a pedagogical six-bit ripple implementation, not a literal package model of the four physical ICs.

Use Simulate > Test Vector (or the equivalent menu in your installed release) with test-vector.txt. All 16 states should match. The authored gate graph was exhaustively evaluated during generation; native Logisim Evolution 3.9.0 loaded and evaluated all 16 vectors successfully (Passed: 16, Failed: 0). See https://github.com/sguzman/collatz-hard/actions/runs/47367180751 . The CI wrapper initially flagged a benign AT-SPI warning; its correction is pending rerun. Visual inspection remains pending.

