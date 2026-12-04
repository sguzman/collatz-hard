module formal(input wire [3:0] n, output wire ok);
    wire [5:0] result;
    wire valid;
    reg [5:0] expected;
    collatz dut(n,result,valid);
    always @* begin
        case(n)
            4'd0: expected = 6'd0;
            4'd1: expected = 6'd4;
            4'd2: expected = 6'd1;
            4'd3: expected = 6'd10;
            4'd4: expected = 6'd2;
            4'd5: expected = 6'd16;
            4'd6: expected = 6'd3;
            4'd7: expected = 6'd22;
            4'd8: expected = 6'd4;
            4'd9: expected = 6'd28;
            4'd10: expected = 6'd5;
            4'd11: expected = 6'd34;
            4'd12: expected = 6'd6;
            4'd13: expected = 6'd40;
            4'd14: expected = 6'd7;
            4'd15: expected = 6'd46;
        endcase
    end
    assign ok = (result == expected) && (valid == (n != 0));
endmodule
