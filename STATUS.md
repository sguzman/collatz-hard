# Durable project state

Scope: one CH-04 Rev A digital design; no fabrication. Baseline established 2026-12-03 (Mexico local date).

- G0: requirements and preliminary 31-component design; actual TI DIP pin diagrams reviewed. PASS: 16/16 pin-level states, supporting connection checks; ideal digital model only.
- G1: SystemVerilog, VHDL, tests, synthesis and formal commands authored; CI configured, execution pending. Nix flake authored; lock and package resolution pending.
- G2: native Logisim and electrical simulation pending.
- G3: generated native-format KiCad schematic candidate and custom symbol library committed. Generator emits 120 connected pin labels (including 2 virtual power flags) and 5 no-connect markers, derived from canonical JSON. This is structural generation, NOT an independent schematic verification. KiCad CLI, ERC, schematic netlist comparison, symbol appearance, pin/polarity, footprint and load review pending; CI configured.
- G4: PCB layout, routing and DRC pending.
- G5: exports/renders pending.
- G6: study guide pending.

Next: inspect both CI workflows at latest main SHA; fix observed failures. Implement independent exported-netlist comparator (ignore power flags), review schematic appearance and footprint candidates, then native Logisim circuit and PCB placement. Lock Nix inputs using a real Nix environment. Do not call this fabrication-ready.

## First CI results

At 92567cf: pin model PASS 16/16; Icarus PASS 16/16 and 256/256; GHDL failed because VHDL identifiers are case insensitive (N and n). Renamed generic WIDTH. Schematic regeneration identical; KiCad 7.0.11 failed loading newer schema. CI now requests KiCad 9 via official release PPA; parser compatibility remains to be tested. Lint, SAT, synthesis, ERC and export have not yet passed. Runs: https://github.com/sguzman/collatz-hard/actions/runs/47263353828 and https://github.com/sguzman/collatz-hard/actions/runs/47263354204.

## Second CI results

At d9fc268: Digital logic workflow PASS (Icarus, GHDL, lint, SAT, synthesis). KiCad 9.0.9 loaded schematic, exported netlist and PDF; ERC found 33 violations. Log reports missing configured footprint library table; individual violations not yet inspected. Added default table initialization, independent XML netlist comparison, and full ERC report in CI log even on failure. No ERC exemptions. Next: inspect comparator and ERC results, resolve actual violations. Artifact: https://github.com/sguzman/collatz-hard/actions/runs/47264675413/artifacts/15808431691 . Logic: https://github.com/sguzman/collatz-hard/actions/runs/47264675345 .

## Third CI results

At 7896588: digital workflow PASS again. KiCad XML independently matched all 123 physical pins, including intentional no-connects. ERC reported 0 errors and 33 warnings, all lib_symbol_issues (CH library absent from configuration). Added project file and explicit global CI registration with absolute library path; zero-warning ERC still pending. No rule waivers. Evidence: https://github.com/sguzman/collatz-hard/actions/runs/47355102346 .

Future direction requested by owner: a public project website showcasing verified schematics, interactive logic, PCB renders, documentation and downloads. Park until current hardware gates complete; no site deployment authorized yet.

## Fourth CI results

At c550091: both workflows PASS. KiCad 9.0.9 ERC 0 errors / 0 warnings, 123 physical pins match canonical map. PDF and XML exported. G3 automated electrical checks pass; visual and physical component review still required. Evidence: https://github.com/sguzman/collatz-hard/actions/runs/47358854394 . Next: native interactive logic model, followed by footprint and board design.

## Interactive logic candidate

G2: authored native Logisim Evolution CH04.circ with 49 elementary gates, named tunnels, 4 input pins and 6 output pins; 16-state vector included. Independent evaluation of the authored gate graph passed 16/16. Native file loading, exact gate terminal geometry, CLI option and test-vector execution remain unverified; CI added. Next: inspect native test results, correct geometry/tooling as needed, then advance PCB design. No physical layout yet.

## Native Logisim CI audit

At acda4f3, GitHub reported success for all three workflows, but Logisim logs actually contained a CLI error: `--tty requires at least one ...`. The old `-testvector` option was interpreted incorrectly and returned zero. Native testing has NOT passed. Changed to documented `--test-vector` and added strict positive 16-pass/0-fail output assertion, timeout, and artifact logging. Summary format may need adjustment based on actual output. G2 remains open. HDL and schematic workflows remain green. https://github.com/sguzman/collatz-hard/actions/runs/47365026148

## Native simulation evidence

At b69980c Logisim Evolution 3.9.0 actually ran all 16 vectors: `Passed: 16, Failed: 0`. The wrapper failed because its broad error search matched the AT-SPI accessibility warning, not a circuit failure. Narrowed detection to actual simulator diagnostics and require the exact positive summary. CI wrapper rerun pending. Native G2 functional acceptance met, visual review pending. Evidence: https://github.com/sguzman/collatz-hard/actions/runs/47367180751/artifacts/15857291598 . Next: physical footprint inventory and placement generation; no routing or fabrication yet.

## PCB placement kickoff

At d97586e all three workflows succeeded, including strict native Logisim test wrapper (run 47367901639). G2 functional tests complete; GUI review pending. G4: added 31-component provisional placement coordinates, 100x70 mm outline, native pcbnew generator with actual library footprint lookup, pad-number and saved-board connectivity checks, and diagnostic DRC workflow. Native board generation/footprint resolution pending CI. No routed board yet. Next inspect placement CI, correct footprint errors, review geometry and implement routing. Python is restricted to KiCad's native API glue.

## First native placement evidence

At 761a6d7: all four workflows green. Real KiCad board saved/reloaded, all 31 footprints and pad nets verified. Diagnostic DRC: 35 violations (31 footprint library registration warnings and four switch reference silkscreen edge warnings), 93 missing connections as expected for unrouted board, zero footprint errors. Evidence: https://github.com/sguzman/collatz-hard/actions/runs/47369533365/artifacts/15859182610 . Moved switches 3 mm inward, initialized footprint table, added positive zero non-connectivity DRC violation assertion and DSN routing export plus top SVG. These changes are not yet verified. Next: use DSN with routing engine, import SES, require strict final DRC and parity; mounting holes/power connector/part review still pending. No manufacturing.

## Clean placement and first routing experiment

At f8a36bd all four workflows passed. KiCad 9 placement: 0 DRC violations, 0 footprint errors, 93 unconnected pads; DSN and SVG exported. Evidence: https://github.com/sguzman/collatz-hard/actions/runs/47379073692/artifacts/15861244304 . Added pinned checksum-verified Freerouting 2.3.0 offline CLI workflow, SES import and strict DRC assertions. Native routing attempt pending; no routed result claimed. Next inspect routing logs, refine constraints, preserve final board in repository, add mechanical/power review and schematic parity. No fabrication.

## Routed baseline preservation

At b11ad06 all five workflows passed. Freerouting completed all 93 connections; KiCad imported 274 track/via items and reported zero DRC violations, zero unconnected pads, zero footprint errors. Downloaded artifact 15865010182 and verified ZIP hash and DRC report locally. Recorded exact PCB/SES SHA-256 and added narrowly triggered preservation workflow to copy the original verified artifact into hardware/rev-a/baseline on main. Workflow persistence pending; not yet claimed. Added physical review checklist. Freerouting attempted analytics despite disabled GUI/API server; offline claim withdrawn, investigate telemetry setting before next reroute. Next verify baseline commit, then mechanical and power refinement plus parity checks. No manufacturing.

## Mechanical refinement candidate

Preservation workflow 47384064289 succeeded; main 1a49e6c contains all seven original baseline files, including native PCB (199577 bytes), SES, DSN, project, SVG and reports. Added four standard M3 non-plated mounting holes at provisional 5 mm corner offsets and functional silkscreen labels; post-SES saved board pad parity check added. Native generation and DRC remain pending; hole courtyard/label collisions may require relocation. Baseline unchanged. Next inspect CI, refine clearance and power/ground. No fabrication.

## Mechanical DRC iteration 1

At 07ad49d, native generation passed with 31 electrical parts + four mechanical holes; routed board independently matched all 123 electrical pads; imported 274 track/via items, zero unconnected pads and zero footprint errors. Both placement and routed DRC failed with the same 11 issues: H4/J2 courtyard overlap, J2 silkscreen near hole mask and nine text/reference overlaps. Moved J2 4 mm upward, moved power labels to the side, reduced/moved switch labels and moved output labels away from references. No exemptions. New geometry and rerouting pending CI. Baseline unchanged. Evidence: https://github.com/sguzman/collatz-hard/actions/runs/47384442856 .

## Mechanical DRC iteration 2

At e0c4901, 10 of 11 DRC issues resolved. Only H4/J2 courtyard overlap remained; routed electrical parity 123/123, 272 track/via items, zero unconnected pads, zero footprint errors. Moved J2 from (192,96) to (195,89) mm: last pin now y=104.24 rather than 111.24, giving substantially more clearance to H4 at (195,115). No rule exemptions. Revalidation pending. Evidence: https://github.com/sguzman/collatz-hard/actions/runs/47391191972 .

## Mechanical clearance passed; ground plane experiment

At 71cf3e9 all five workflows passed, 123/123 electrical pad parity, 253 track/via items, zero DRC violations, zero unconnected pads, zero footprint errors with four mounting holes and functional markings. Evidence: https://github.com/sguzman/collatz-hard/actions/runs/47391715223/artifacts/15871495780 . Added a separate bottom GND fill candidate stage using native pcbnew, 1 mm inset and provisional 0.3 mm clearance/thermal gap/spokes. Original routed output retained; filled board subject to strict independent KiCad DRC. Native zone API compatibility, thermal connectivity and pour geometry pending. No physical performance claim; keyed connector and power review remain open. Next inspect fill CI and audit power return, then export package. No fabrication.

## Ground plane passed; virtual manufacturing kickoff

At d7fd524 all five workflows passed. Ground-filled board saved/reloaded, existing 253 track/via items retained, zero DRC violations, zero unconnected pads, zero footprint errors; bottom SVG exported. Evidence: https://github.com/sguzman/collatz-hard/actions/runs/47392959496/artifacts/15872077533 . Added virtual manufacturing workflow consuming exact run artifact (not rerouting) with strict DRC, Gerber/Excellon/STEP/SVG generation and SHA-256 manifest. Export execution pending; physical review and model completeness pending. No fabrication. Next verify export logs and preserve ground-filled candidate in Git.

## First virtual manufacturing package passed

At a9541d0 export run 47396750883 succeeded: independent strict DRC zero violations/unconnected/footprint errors; seven Gerber layers plus job file, one Excellon file, STEP (25,793 entities; all 31 electrical references logged), two SVG views, native PCB and checksum manifest. All 15 manifest entries passed. Artifact 15874021529 contains 16 files. Evidence: https://github.com/sguzman/collatz-hard/actions/runs/47396750883/artifacts/15874021529 . Added preservation workflow to commit exact package to main after manifest and DRC verification; persistence pending. Added manufacturing study guide. Remaining: drill plating classification, STEP visual completeness, actual renders, connector/power review, electrical simulation/limitations, and educational closeout. Other workflows for a9541d0 queued at inspection; do not claim all green. No fabrication.

## Permanent manufacturing draft and render review

Preserve workflow 47397489797 passed; main 329ddaa contains all 16 files. Latest six workflows green. Inspected exact Excellon header and coordinates: mixed plating explicitly declared, four NPTH 3.2 mm holes at mounting positions; tool counts {"T1":4,"T2":102,"T3":12,"T4":9,"T5":4}. Added independent native board/drill comparison of coordinate, diameter and plating, and actual KiCad top/bottom/oblique render workflow. Native audit and render commands await CI; no visual inspection yet. Next inspect render output and address component/power review and separate plating exports if needed. No fabrication.

## Native render and drill audit passed

At af05544 all six workflows passed. Run 47408552798 independently matched every drill coordinate, diameter and plating class: 127 PTH and 4 NPTH. Native KiCad top, bottom and oblique PNG rendering completed. Artifact: https://github.com/sguzman/collatz-hard/actions/runs/47408552798/artifacts/15881975759 . Added preservation workflow with PNG dimensions and positive drill-audit checks. Permanent render persistence pending; visual QA not yet performed. Next finish bounded electrical component/power/connector assessment and educational closeout; no fabrication.

## Actual render inspection and preservation correction

At 0c13d37 five engineering workflows passed; preservation failed solely on PNG dimensions. Downloaded original render artifact 15881975759 and decoded all three PNGs: actual 1568x1176 (requested 1600x1200). Updated preservation check to exact observed dimensions. Visually inspected oblique image: four DIP ICs, switches, six LEDs, resistors, capacitors, connectors and mounting holes present. Input bit labels appear obscured by switch bodies/adjacent resistors; review top view before finalizing label placement. No photorealistic or physical fit claim. Original images unchanged. Persistence rerun pending. Next finish power/connector review and educational closeout.

## Final refinement candidate

At dbd1ac9 six latest workflows green; verified three PNGs and drill audit in Git. Refined existing Rev A (not new board scope): input labels moved above switches, title moved to central open area, J1 changed to keyed JST XH 2.5 mm footprint with pin polarity unchanged, R1–R4 changed from 10k to 2.2k to improve input RC transition margin. Updated canonical netlist, BOM, generated schematic, placement, board generator, specification and electrical-review document. Stable logic unchanged. Native EDA and all export/render re-verification pending. Prior manufacturing-draft and renders intentionally preserved as earlier board, not evidence of refined design. Next: verify CI, correct actual failures, export exact new passing board with split drill files and final renders, preserve final package, finish G6 and batch visual QA. Do not initiate website until digital hardware milestone closed. No fabrication.

## Refined candidate first CI and silkscreen correction

At 0e525e0 digital logic and Logisim passed. Routing 47419042016 connected 93/93 items, imported 250 tracks/vias, matched 123 electrical pads, zero unconnected and footprint errors. Strict DRC rejected five silkscreen overlaps: four switch reference labels and C5 reference versus 2 GND. Move input bit labels from y52.5 to y51.2 (2.38 mm from switch reference centers) and C5 reference below capacitor (109,90). No placement/pin/electrical changes in this correction. Ground fill was not reached. Schematic run 47419041963 still in progress when checked. Next verify corrected placement/routing and ground fill, then export/preserve refined package. Old verified draft remains intact. Router still attempted analytics/update requests; offline claim not established.

## Refined Rev A engineering checks passed

At 8ebb079 all five engineering workflows passed. Routing run 47419978575 verified 123 physical electrical pads, 250 tracks/vias and saved/reloaded GND fill with zero DRC, unconnected and footprint errors. Schematic run 47419978746 independently verified 123 pins and zero ERC violations. Added exact-source export workflow pinned to these runs and source commit; split drill files, independent combined drill audit, assembly PDF, schematic PDF/XML/ERC, source BOM/netlist/placement, STEP, SVG and three native PNGs, manifest. Export pending. Separate split drill coordinate audit and visual QA still needed. Old draft unchanged. No fabrication.

## Refined digital package generated

At c44319d all six workflows passed. Export run 47421210750 verified zero DRC/unconnected/footprint errors, separate PTH and NPTH files and combined drill audit 127 PTH/4 NPTH, 31 component references logged and 27,076 STEP entities, schematic/assembly PDFs, SVGs and native PNGs; 29 checksum entries passed, 30 files uploaded. Artifact 15888650723. Added preservation workflow and verification ledger, updated README to clarify actual CI evidence and historical packages. Pending: permanent bot commit, independent split drill comparison, refined visual QA, final documentation closeout. No fabrication. Nix shell/lock remains unverified.

## Permanent refined release and visual review

At 54739e6 the preservation workflow 47423783297 and five engineering workflows passed; previous refined export passed too. Verified all 30 release files in Git tree. Inspected actual top and oblique images fetched from Git: all four input weights, six output weights, both power polarity labels visible in top view; four DIP ICs, switches, ten resistors, five capacitors, six LEDs, keyed J1 and J2 and four holes present. Oblique view can obscure GND label but top view clear. Added multi-file native drill auditor and final immutable-package audit workflow; pending CI. README now links permanent release and native render. Remaining: final audit, human visual QA and optional Nix local verification (not a requirement for digital board validity). No fabrication.

## Final automated closeout; human QA required

At 953df44 all seven latest workflows passed. Final audit 47425156590 checked 29 manifest entries, both split drill files against native board (127 PTH + 4 NPTH), 16/16 ideal pin-level states. All 30 files permanently present at 54739e6. Actual bottom PNG inspected; ground pour, pads, tracks and holes visible. Downloaded release artifact and rechecked checksum manifest locally; inspected both single-page PDF raster previews. Schematic fits A3 with named nets; assembly plot is low contrast at full-page zoom, use top image for easy placement study. All three board renders inspected. Added bounded docs/final-qa.md; human acceptance is next and no additional engineering scope is authorized before that. Nix lock/devshell, actual electrical performance, STEP interference and physical fit remain unverified, not fabrication authorization. Website phase follows acceptance.

## Hardware accepted; website W0 established

Owner accepted visual presentation on 2026-12-04 and explicitly noted lack of electrical expertise. Owner authorized website work on High. Hardware G0–G6 closed for digital educational scope (not physical certification). Verified five closeout workflows at ae3c709 and immutable 30-file release already stored at 54739e6. Website roadmap W0–W7 committed; static dependency-free native web stack, exact source assets, real rotatable geometry with bounded conversion attempt, comprehensive learning/QA/deploy gates. Next W1 shell/build. GitHub Pages settings not verified (connector rejected Pages endpoint); deployment may require owner configuration at W7. No new hardware changes. Nix and physical limitations remain recorded.

## Website W1 implementation

Owner narrowed website to a simple hardware asset viewer. Added responsive static gallery with native schematic PDF, four board views, actual artifact links, no external runtime dependencies; Node build verifies all 29 hashes and stages 30 frozen files, checks local HTML references. Added path-scoped site CI. W1 implementation committed, CI pending. Next verify build, add compact demonstrator and bounded genuine geometry viewer; no full lessons. Pages configuration still unverified. Hardware untouched.

## Website W2 compact demonstration

At 9110af2 all six latest workflows passed including site build 47433529885. Added four keyboard-operable bit switches, six LED indicators, decimal output, two-adder intermediate sums/carry and mux selection, explicit invalid zero, stable-state disclaimer. Shared pure logic module has exhaustive 16-row CSV tests wired into site CI; new run pending. Next compact genuine geometry viewer and basic browser/deployment checks. No hardware changes.

## Website W4 first geometry conversion attempt

At 6f60753 all six CI workflows passed, including exhaustive site logic. Added FreeCAD STEP tessellation macro with bounding-box and geometry checks, dependency-free canvas orbit viewer with mouse/keyboard-operable buttons and native-render/STEP fallback. CI conversion first attempt pending; geometry rendering/performance not yet verified. Monochrome mesh, not color/texture replica. No hardware changes. Next inspect actual conversion logs, bounded retry if needed, browser QA and deployment.

## Website W4 bounded conversion retry

First attempt at b1f4698 failed only because Ubuntu 24.04 runner has no freecad apt candidate (run 47440621712). All sixteen logic states, 29 hashes and link checks passed; five hardware workflows passed. Replaced GUI FreeCAD macro with headless OCCT STEP reader/tessellator through pinned cadquery-ocp in isolated CI venv, no runtime dependencies or npm. Validates STEP transfer, native bounds, mesh indices and finite coordinates. Second and final bounded conversion attempt pending; if unsuccessful, retain static native renders and STEP download and disclose missing interactive geometry. Hardware unchanged.

## Website W4 conversion passed; W6 smoke initiated

At 4168af5 all six workflows passed; site run 47444356298 converted genuine frozen STEP to 54,902 vertices, 62,056 triangles, bounds 100 x 70 x 11.94 mm. Artifact 15897978774. Added CI-only Playwright Chromium smoke for all 16 keyboard-controlled input states/LEDs, actual nonempty canvas rotation/reset, responsive width, no JS exceptions or external requests, desktop/mobile screenshot evidence. Added 3D nav link. Browser smoke and performance remain pending. Next verify smoke and configure Pages deploy; no hardware changes.

## Website W6 passed; deployment initiated

At fcf20f0 all six workflows passed. Website run 47445257212 verified 16 truth-table states and browser keyboard/LED behavior, actual STEP mesh rotation/reset, responsive width, no JS exceptions or external requests. Two artifacts produced (browser-review and hardware-gallery). Added Pages deployment workflow pinned to exact browser-tested artifact from run 47445257212, verifies all source checksums again and checks deployed public HTML/mesh/image after publish. Pages configuration unknown; owner may need to select GitHub Actions as source. No claim of live deployment yet. Visual screenshots not yet inspected. No hardware modifications.

## Website W7 deployed — final owner review

Owner enabled Pages GitHub Actions source after first attempt failed at configure-pages. Retried deployment 47447323808, attempt 2, completed successfully at 23:34 UTC on 2026-12-04. Deployment workflow verified public HTML, exact mesh counts (54,902 vertices, 62,056 faces) and top PNG over HTTP at https://sguzman.github.io/collatz-hard/. All 29 frozen source hashes passed before deployment. Browser verification evidence at 47445257212. No new hardware work. All automated website acceptance complete; owner visual review remains. Screenshot visual review and Firefox performance not independently verified. Stop after acceptance; no unsolicited additions. Deployment workflow pinned to tested artifact; for future maintenance rebuild and update artifact run ID before dispatch (artifact retention applies).

## Owner website QA: targeted 3D remediation

Owner liked site overall but rejected slow monochrome 3D view. Replacing CPU per-triangle sort/draw with one static WebGL2 vertex buffer, depth test, shader lighting and coalesced animation frames. Attempt native STEP material extraction via XCAF, require four distinct source colors, retain unchanged actual CAD geometry. Browser test adapted to WebGL and screenshot. CI pending; do not redeploy until verified. No other website or hardware expansion. Actual GPU performance on owner's Firefox not yet verified.

WebGL remediation first CI 47448525707 stopped in STEP color extraction: OCP binding GetColor expects a shape, not label. Corrected label overload to static GetColor_s and normalized face orientation for color lookup. All five hardware workflows passed; browser stage not reached. Existing public site unchanged. Next verify native color extraction and WebGL browser smoke.

WebGL remediation second CI 47448752137 reached color completeness check but failed (fewer than four colors); unchanged logic and 29 source checksums passed. Replaced cross-representation shape matching with XCAF free-root assembly traversal, referred definition/instance transforms, subshape color inheritance, direct face matching and mesh bounds validation. Added diagnostic part/face/color counts. CI pending. Existing deployed viewer unchanged. No hardware changes.

WebGL remediation run 47449330296 traversed 32 parts but found only two colors (native board and fallback). Inspected the entire frozen STEP source: exactly one COLOUR_RGB entity, and named component-family PRODUCT records. Native component colors cannot be recovered from this file. Preserve geometry, retain native board color, use explicitly labeled illustrative per-family palette drawn from visual KiCad conventions (not exact native material fidelity), require six distinct colors and validate bounds. Browser test pending. No changes to hardware or live site.

## Targeted WebGL remediation verified; redeployment initiated

At eee9c8a all six latest workflows passed. Website build 47451018229 extracted all 32 assembly parts (31 electrical components plus PCB), 54,902 vertices and 62,056 triangles, native dimensions unchanged, nine distinct palette colors. Chromium WebGL2 smoke passed orbit/reset, pixel variety, all 16 logic states, mobile width, no errors/external requests. Downloaded browser-review artifact 15901878016 and inspected actual site-model.png: all principal component families visibly distinct, no monochrome green appearance; dark chip bodies and board remain somewhat low contrast, component pins share family color, silkscreen not represented. Exact tested hardware-gallery artifact 15902127668 pinned in deploy workflow with public checks for nine colors and WebGL source. Deployment pending. No performance benchmark or actual owner Firefox GPU verification; ask owner to test smoothness once deployment confirmed. No other feature work.

## WebGL remediation deployed — final targeted owner QA

Deployment run 47451756869 completed successfully at 00:05 UTC 2026-12-05; public HTTP verification confirmed HTML, 62,056-triangle mesh with nine colors, WebGL2 renderer source and board image at https://sguzman.github.io/collatz-hard/. All five associated hardware workflows also passed. Owner previously accepted the rest of the website. Only targeted visual/smoothness acceptance of the new 3D viewer remains. No measured owner GPU performance, no exact component material fidelity, no silkscreen in mesh. Stop pending owner feedback; no additional work authorized.

## Project closed — owner acceptance, 2026-12-05 UTC

Owner reviewed deployed colored WebGL board and explicitly approved its improved appearance (screenshot and positive feedback). Earlier general site presentation was already accepted. Hardware and website campaigns are complete for the approved digital scope. Deployment 47451756869 and browser build 47451018229 passed. Owner did not separately report measured frame rate or explicitly confirm rotation smoothness; no quantitative GPU performance claim. No further work planned. Nix lock/devshell and physical hardware qualification remain unverified; illustrative component colors and absent interactive silkscreen are documented limitations. Resume only on new owner authorization.
