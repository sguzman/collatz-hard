module collatz #(parameter integer N = 4)(
    input wire [N-1:0] n,
    output wire [N+1:0] result,
    output wire valid
);
    wire [N+1:0] x = {{2{1'b0}},n};
    wire [N+1:0] one = {{(N+1){1'b0}},1'b1};
    assign valid = |n;
    assign result = n[0] ? x + (x << 1) + one : x >> 1;
endmodule
