library ieee;
use ieee.std_logic_1164.all;
use ieee.numeric_std.all;
entity collatz is
  generic (WIDTH : positive := 4);
  port (n : in unsigned(WIDTH-1 downto 0);
        result : out unsigned(WIDTH+1 downto 0);
        valid : out std_logic);
end entity;
architecture rtl of collatz is
  signal x : unsigned(WIDTH+1 downto 0);
begin
  x <= resize(n, x'length);
  valid <= '0' when n = 0 else '1';
  result <= x + shift_left(x, 1) + 1 when n(0) = '1' else shift_right(x, 1);
end architecture;
