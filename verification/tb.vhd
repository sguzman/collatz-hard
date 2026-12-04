library ieee;
use ieee.std_logic_1164.all;
use ieee.numeric_std.all;
entity tb_vhdl is end entity;
architecture test of tb_vhdl is
  signal n : unsigned(3 downto 0);
  signal result : unsigned(5 downto 0);
  signal valid : std_logic;
begin
  dut: entity work.collatz port map(n, result, valid);
  process
    variable expected : natural;
  begin
    for i in 0 to 15 loop
      n <= to_unsigned(i,4);
      wait for 10 ns;
      if i mod 2 = 0 then expected := i/2; else expected := 3*i+1; end if;
      assert result = to_unsigned(expected,6) report "wrong result" severity failure;
      assert (valid = '1' and i /= 0) or (valid = '0' and i = 0)
        report "wrong valid" severity failure;
    end loop;
    report "PASS: 16 VHDL input states";
    wait;
  end process;
end architecture;
