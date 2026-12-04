.PHONY: test pin-test rtl-test vhdl-test lint synth formal clean
test: pin-test rtl-test vhdl-test lint formal
build:
	mkdir -p build
pin-test:
	node verification/pin-test.mjs
rtl-test: | build
	iverilog -g2012 -s tb -o build/tb rtl/collatz.sv verification/tb.sv
	vvp build/tb
	iverilog -g2012 -s tb -Ptb.N=8 -o build/tb8 rtl/collatz.sv verification/tb.sv
	vvp build/tb8
vhdl-test: | build
	cd build && ghdl -a --std=08 ../rtl/collatz.vhd ../verification/tb.vhd && ghdl -e --std=08 tb_vhdl && ghdl -r --std=08 tb_vhdl --assert-level=error
lint:
	verilator --lint-only -Wall --top-module collatz rtl/collatz.sv
synth: | build
	yosys -Q -p 'read_verilog -sv rtl/collatz.sv; synth -top collatz; stat; write_json build/collatz.json; write_verilog build/collatz-gates.v'
formal: | build
	yosys -Q -p 'read_verilog -sv rtl/collatz.sv verification/formal.sv; prep -top formal -flatten; memory_map; opt; sat -verify -prove ok 1 -show n'
clean:
	rm -rf build
