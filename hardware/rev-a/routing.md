# Routing candidate

The placement baseline at f8a36bd passed native KiCad DRC with zero placement violations and zero footprint errors, but 93 unconnected pads. The next experiment uses the pinned Freerouting 2.3.0 release, SHA-256 checked, offline CLI, one worker, 20 passes and a five-minute process limit. DSN exports and SES imports use native KiCad APIs. Routing is an engineering candidate, not a production signoff.

Acceptance: nonempty SES, nonempty imported copper, native DRC report with zero violations, zero unconnected pads and zero footprint errors. Additional schematic parity, mounting holes, power/ground design, component review and visual review still required. Routing output is currently a CI artifact, not yet checked into main. See https://github.com/freerouting/freerouting/blob/master/docs/command_line_arguments.md for CLI details.
