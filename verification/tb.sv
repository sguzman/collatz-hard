`timescale 1ns/1ps
module tb;
    parameter N=4;
    reg [N-1:0] n;
    wire [N+1:0] result;
    wire valid;
    integer i, expected;
    collatz #(.N(N)) dut(n,result,valid);
    initial begin
        $dumpfile("build/collatz.vcd");
        $dumpvars(0,tb);
        for (i=0;i<(1<<N);i=i+1) begin
            n=i[N-1:0]; #10;
            expected=(i%2==0)?i/2:3*i+1;
            if (result !== expected[N+1:0] || valid !== (i!=0))
                $fatal(1,"n=%0d got=%0d expected=%0d valid=%b",i,result,expected,valid);
        end
        $display("PASS: %0d states at N=%0d",1<<N,N);
        $finish;
    end
endmodule
