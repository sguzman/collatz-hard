# CH-04 Rev A engineering review
Source candidate: refined Rev A (same 31 electrical references, pin nets and 100 x 70 mm outline). The preserved manufacturing-draft and renders represent the preceding verified unkeyed version and are NOT outputs of this change.

## Datasheet-based checks
TI CD74HC283 SCHS176E sections 4 and 5.4: DIP pinout agrees with canonical adder map (S1=1, S0=4, CIN=7, GND=8, COUT=9, S3=10, S2=13, VCC=16). TI SN74HC157 SCLS113F sections 3 and 4: select=1, enable=15 (active low), GND=8, VCC=16, outputs=4,7,9,12. The pin table has apparent direction typos for channels; rely on signal descriptions and functional diagram. The stable-state pin test uses the correct channel connections. Both HC families support 5 V; at 4.5 V the data sheets give VIH=3.15 V and VIL=1.35 V; loaded VOH >=3.7 V at respective 4 mA and 6 mA test currents, VOL <=0.4 V. These are specified test conditions, not a continuous interpolation across supplies and temperatures. Inter-IC loads are CMOS inputs only.

## DC budget
Design assumptions: regulated 4.75–5.25 V at J1, resistors ±5%, J2 unloaded or high-impedance CMOS input only, all LEDs conservatively treated as on. Each 2.2k branch is bounded by 5.25/2090 = 2.512 mA even with zero LED forward drop. Four closed switches plus six LEDs therefore draw <=25.12 mA. Add four times 160 µA no-load rail-to-rail static ICC (6 V datasheet test), yielding a conservative 25.76 mA static planning figure, excluding transitions, leakage of other parts and external loads. A regulated current-limited 5 V supply with at least 100 mA available gives planning headroom; not a measured consumption guarantee. Each resistor dissipates at most 5.25²/2090 = 13.2 mW; 0.125 W or 0.25 W axial resistors are suitable on power grounds. Nominal LED estimate with 1.7–2.1 V forward drop and ideal 5 V output: 1.32–1.50 mA; actual VOH, VF and brightness vary. Worst conservative U3 LED loading 4×2.512=10.05 mA, U4 2×2.512=5.02 mA; each output below 6 mA characterization point. No external driver, hot-plug or long cable qualification.
 
## Input transition refinement
N0 drives four HC input pins; each family specifies up to 10 pF input capacitance for the mux (adder input capacitance/board parasitics need validation). Illustrative 50 pF lumped load: 10k yields 1.1 µs 10–90% RC fall time, 2.2k yields 242 ns nominal (254 ns with +5% resistance), below mux 500 ns transition specification at 4.5 V in this model. This is an engineering margin improvement, not timing proof: switch bounce, distributed parasitics, actual supply conditions and slow transitions require physical testing. No RC debounce added; stable combinational outputs only.

## Candidate part selection and limits
- U1/U2 TI CD74HC283E PDIP-16 and U3/U4 TI SN74HC157N PDIP-16 (package and availability to confirm at procurement; no purchases).
- D1–D6 Kingbright L-7104LID low-current red 3 mm LED is a candidate; confirm lead pitch and polarity against chosen footprint and real brightness. Pin 1 cathode, pin 2 anode.
- J1 JST B2B-XH-A vertical 2.5 mm keyed header; use matching XHP-2 housing and appropriate contacts; pin 1 +5 V, pin 2 GND. Keying prevents reversed mating only with a correctly wired harness; no electrical reverse-polarity, transient or ESD protection. J2 remains a 7-pin signal/test header, pin 1 GND, pins 2–7 Y0–Y5.
- C1–C4 100 nF ceramic, C5 10 µF polarized, voltage rating >=10 V, confirm actual dimensions; each IC has a local bypass and C5 is at power entry. Inspect routed bypass and return geometry after re-routing.
- Do not claim physical operation, signal integrity, EMC, brightness, thermal qualification or supplier-specific manufacture readiness.

## Source references
- https://www.ti.com/lit/ds/symlink/cd74hc283.pdf (sections 4, 5.4)
- https://www.ti.com/lit/ds/symlink/sn74hc157.pdf (sections 3, 4.2, 4.4)
- https://kicad.github.io/footprints/Connector_JST.html
- https://www.jst-mfg.com/product/pdf/eng/eXH.pdf (manufacturer reference for subsequent fit review)
- https://www.kingbright.com/attachments/file/psearch/000/00/00/L-7104LID%28Ver.17A%29.pdf (candidate datasheet; retrieval partial, fit not verified)
