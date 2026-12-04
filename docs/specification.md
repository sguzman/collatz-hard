# CH-04 Rev A requirements

| ID | Requirement |
|---|---|
| F01 | 4-bit unsigned n; valid domain 1..15. |
| F02 | For even n, output n >> 1; for odd n, output 3n+1 (not the accelerated Collatz map). |
| F03 | Six-bit unsigned output; no truncation or overflow for valid inputs. |
| F04 | n=0 produces 0, the unique invalid-output sentinel. |
| F05 | One combinational step, no clock, state, feedback or firmware. |
| E01 | Nominal regulated external 5 V DC supply, JST XH keyed, polarity-marked interface (pin 1 +5 V, pin 2 GND); no mains or onboard charging. |
| E02 | Four switch inputs, each pulled down with 2.2 kΩ; open=0, closed=1. |
| E03 | Six high-efficiency LEDs, each with 2.2 kΩ series resistor, plus output header with ground. |
| E04 | 100 nF ceramic local bypass at every IC and 10 µF bulk capacitor near power entry. |
| E05 | All unused CMOS inputs tied to defined logic levels. Unused outputs are unconnected. |
| M01 | Through-hole components, two-layer board, readable silkscreen, test points, mounting holes; proposed target 100 x 70 mm. |
| V01 | Exhaustive mathematical and pin-level checks of 16 states; RTL tests and equivalence; ERC, schematic/PCB parity and DRC before digital release. |
| V02 | Manufacturing package is for review only; no actual board ordering or assembly in this project. |

## Architecture

Zero-extend n to eight bits. U1 adds low nibble of n and (n<<1) with carry-in tied high. U2 adds high nibble of n (zero) and high nibble of (n<<1) (n3 at bit 0), with U1 carry-out into carry-in. Sum bits 0..5 suffice. U3 selects output bits 0..3; U4 selects bits 4..5. Both multiplexers use n0 as select and active-low enable tied low. A inputs receive n>>1, B inputs receive the sum. Unused mux inputs tied low, unused outputs open. Note LED outputs may glitch while switches change; evaluate only after settling. No claim of glitch-free operation.

## Electrical decisions

Four CD74HC283/SN74HC157-family ICs (two of each) in DIP-16, using datasheet pin numbering, 5 V logic. Proposed LED current about 1.4 mA for 2 V forward drop, not a guaranteed brightness/current specification; verify selected part and output voltage/load. External supply is not included. Do not connect active external drivers to LED outputs. Selected power connector and revised pull-downs are pending native EDA verification. See [electrical review](electrical-review.md) for loading calculations, component recommendations and remaining analog limitations. No hot-plug or production certification claims.

## References

- TI CD74HC283 datasheet, SCHS176E, section 4: https://www.ti.com/lit/ds/symlink/cd74hc283.pdf
- TI SN74HC157 datasheet, SCLS113F, sections 4, 6 and 7: https://www.ti.com/lit/ds/symlink/sn74hc157.pdf
- KiCad CLI: https://docs.kicad.org/9.0/en/cli/cli.html
