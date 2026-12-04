{
  description = "Collatz Hard digital hardware lab";
  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-25.11";
  outputs = { nixpkgs, ... }: let
    systems = [ "x86_64-linux" "aarch64-linux" ];
    each = f: nixpkgs.lib.genAttrs systems (system: f (import nixpkgs { inherit system; }));
  in {
    devShells = each (pkgs: let
      common = with pkgs; [ gnumake nodejs iverilog verilator yosys ghdl ];
    in {
      default = pkgs.mkShell { packages = common; };
      eda = pkgs.mkShell { packages = common ++ (with pkgs; [ kicad logisim-evolution gtkwave ngspice ]); };
    });
  };
}
