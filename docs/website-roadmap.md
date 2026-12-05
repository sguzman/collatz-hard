# CH-04 educational website — bounded execution plan

Authorized 2026-12-04 after acceptance of digital hardware milestone. Audience: mathematically inclined beginners with no assumed circuit knowledge. The site teaches how a positive integer becomes a stable hardware result. No new PCB, physical ordering, account creation, payments, or unrelated Collatz research.

## Architecture

Static, accessible HTML/CSS and native JavaScript modules in site/. No npm, framework, remote CDN, API or runtime network dependency. Build with a small dependency-free Node script (existing project uses Node for its generators). Source data: frozen 30-file refined-release package at commit 54739e65d0cff3e5ceea74e020210ca61d82f1b5, existing HDL and Logisim sources, truth table and verification docs. Generated dist/ is not source; build copies only allowlisted public files, verifies SHA256SUMS and fails on missing files. Relative URLs work under /collatz-hard/ and local hosting. No implicit claims of deployed Pages until deployment and HTTP check. GitHub Pages preferred, source GitHub Actions; if repository Pages settings require owner action, batch that at deploy gate.

## Gates (one bounded implementation sequence)

| Gate | Scope | Acceptance |
|---|---|---|
| W0 | freeze hardware; architecture and public asset policy | roadmap and owner acceptance committed |
| W1 | site shell, visual identity, navigation, artifact staging/build | static build succeeds, all artifact links resolve, no external requests |
| W2 | interactive board demonstrator and signal path | all 16 states match frozen truth table; zero marked invalid; bit order explicit; two adders, carry and mux selection shown; keyboard accessible; no claim of analog simulation |
| W3 | schematic and PCB explorer | native schematic PDF and zoomable vector preview if generated from PDF; top/bottom copper SVG and native renders; named net/component explanations; original downloads |
| W4 | rotatable 3D board | genuine geometry converted from frozen STEP (preferred offline FreeCAD CLI or compatible open-source converter, no new hardware); local mesh and source provenance; pointer/keyboard controls and static fallback; verify dimensions/model completeness; if conversion blocked after two bounded attempts, report blocker rather than mislabel a mockup |
| W5 | guided lessons and artifact library | beginner sequence: binary -> adders -> mux -> LEDs -> PCB -> verification; downloadable HDL/Logisim/native files/manufacturing package; no fabrication instructions; limitations visible |
| W6 | automated and human website QA | exhaustive logic tests, static link and integrity tests, desktop/mobile browser smoke via Playwright if available in CI (no npm project dependency), keyboard checks and screenshots; record unverified checks |
| W7 | deploy and close | static Pages deploy, actual URL/HTTP and smoke verification, one final human review; no further features without authorization |

## Interaction design

Landing page: large actual perspective board render, concise explanation, prominent interactive demo. Demo four toggles N0..N3 with binary weight, decimal input, parity, odd sum and even shift, six output LED indicators Y0..Y5 with numeric output; explicit zero sentinel. Stable-state logic only; no propagation or electrical analog behavior. Teach with n=7 and 14 and expose full 16-state truth table. Schematic explorer is an explanation of original named-net schematic, not a substitute. PCB layer controls show actual exported artwork. 3D view is interactive geometry, not a rotating picture; distinguish component bodies vs copper display. Artifact index uses exact immutable source package, no new routing runs. Include meaningful text alternatives, visible focus, contrast, responsive layout, reduced-motion handling, no autoplay.

## Scope and stopping

Hardware G0–G6 are closed for the digital scope. No physical safety or electrical claims beyond documented checks. Nix environment, real electrical behavior and mechanical fit unverified. Website uses independent tests and avoids rerunning hardware jobs for website-only changes where practical; existing checks must still trigger on hardware changes. W0 now complete; next W1 implementation. After W7, stop. Medium for implementation; High only for architectural changes or actual difficult blockers.

## Owner scope refinement — 2026-12-04

Keep website small: hardware asset gallery and visualization, not a full educational course. W5 becomes concise artifact index and brief component explanations only. W2 compact switch/LED demo; W3 actual schematic and layer views; W4 bounded actual geometry viewer with STEP download and static fallback; W6/W7 basic functional checks and deploy. W1 implemented initial responsive shell and immutable-asset build, CI pending. No additional lessons or features.

## Verification and deployment checkpoint

W1–W5 implemented; W6 automated Chromium smoke passed in 47445257212. Screenshot inspection and final human review outstanding. W7 deployment workflow consumes the exact tested artifact, not a rebuilt approximation. Deployment requires Pages enabled with GitHub Actions source; actual public HTTP check pending. After launch and review, stop.

## W7 deployment result

Public site successfully deployed at https://sguzman.github.io/collatz-hard/ via run 47447323808 attempt 2. All automated checks complete. Owner review pending. Known limits: monochrome STEP tessellation, Chromium smoke only, no performance benchmark, screenshot visual review outstanding. For maintenance, rebuild/test and update the pinned artifact run ID in deploy-site.yml; Actions artifact retention applies. No new features planned.

## Targeted owner QA remediation

Owner accepted general website presentation, rejected original monochrome CPU viewer. Replacement WebGL2 renderer uses one static GPU buffer, depth buffer, scheduled frames, original STEP geometry and nine colors (native substrate, illustrative component-family palette; STEP lacks original component colors). CI 47451018229 and actual model screenshot review passed. New deployment pending. Owner must verify perceived smoothness/appearance; no new features beyond this remediation.

WebGL remediation public deployment verified in run 47451756869. Final owner QA is limited to appearance and rotation responsiveness of the updated model. Remaining website already accepted. No further features planned.

## Final acceptance

Owner approved the revised colored WebGL model after live review on 2026-12-05 UTC. General website presentation previously accepted. W0–W7 closed for approved compact hardware gallery scope. No measured frame-rate claim; no further work planned. Hardware remains frozen.
