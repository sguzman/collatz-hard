# Collatz Hard

**CH-04 Rev A — educational, discrete-logic Collatz successor board**

A digital hardware engineering laboratory, following one mathematical operation from requirements through RTL, gate synthesis, chip-level schematics, PCB layout, simulation and virtual manufacturing outputs. No physical purchases or fabrication are authorized.

Input: unsigned four-bit integer 1–15, entered via switches. Output: six binary LEDs and header, showing exactly one application of C(n) = n/2 for even n or 3n+1 for odd n. Zero is invalid and yields zero; no automatic feedback, clock, microcontroller or firmware. The largest result is 46 (15 → 46). See [specification](docs/specification.md).

## Study order

1. [Mathematical and electrical specification](docs/specification.md)
2. [Truth table](verification/truth-table.csv) and [pin-level design](hardware/rev-a/netlist.json).
3. [HDL](rtl/) and [verification](verification/): run simulations and synthesize gates.
4. [Hardware roadmap and acceptance gates](docs/roadmap.md).
5. [Tool guide](docs/toolchain.md) and [project state](STATUS.md).

## Quick start

```sh
nix develop
make test
make synth
```

External simulator and native KiCad checks pass in GitHub Actions; Nix lock and local dev shell verification remain pending. make pin-test uses standalone Node.js with no dependencies or npm. See [verification ledger](docs/verification-report.md) and STATUS.md for evidence and limitations. Do not manufacture this educational design.

## Refined digital package

[Download verified 30-file package](https://github.com/sguzman/collatz-hard/actions/runs/47421210750/artifacts/15888650723) — native PCB, schematic PDF, assembly drawing, Gerbers, separate drill files, STEP and three 3D renders. [Electrical engineering review](docs/electrical-review.md). Earlier manufacturing-draft and renders directories are preserved historical artifacts, not the refined board. [Permanent refined package](hardware/rev-a/refined-release/) is now available in Git.

[![CH-04 refined board](hardware/rev-a/refined-release/views/oblique.png)](hardware/rev-a/refined-release/views/top.png)

## Final digital QA

All automated engineering and artifact checks passed. See [final review checklist](docs/final-qa.md) and [verification report](docs/verification-report.md). Owner accepted the digital milestone; the design is not qualified for physical manufacture.

## Website

Educational presentation phase authorized. See [website roadmap](docs/website-roadmap.md). Hardware artifacts remain frozen.

## Live hardware gallery

[Open Collatz Hard](https://sguzman.github.io/collatz-hard/) — interactive stable-state circuit, native schematic and board views, genuine rotatable STEP-derived mesh and engineering files. Published and HTTP verified on 2026-12-04 ([deployment](https://github.com/sguzman/collatz-hard/actions/runs/47447323808)). [Browser verification](https://github.com/sguzman/collatz-hard/actions/runs/47445257212). Digital study only. Owner accepted the website, including the revised colored WebGL viewer.

Final owner acceptance recorded 2026-12-05 UTC. [Live gallery](https://sguzman.github.io/collatz-hard/) · [Final deployment](https://github.com/sguzman/collatz-hard/actions/runs/47451756869). Project closed for the approved digital scope.
