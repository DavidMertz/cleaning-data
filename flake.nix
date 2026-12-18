{
  description = "Dev environment for Cleaning Data";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";

  outputs =
    { self, nixpkgs }:
    let
      systems = [
        "x86_64-linux"
        "aarch64-linux"
        "x86_64-darwin"
        "aarch64-darwin"
      ];
      forAllSystems = f: nixpkgs.lib.genAttrs systems (system: f nixpkgs.legacyPackages.${system});
    in
    {
      devShells = forAllSystems (
        pkgs:
        let
          # R packages mirroring v1/setup.R plus libraries `library()`ed in the notebooks.
          # tibble and fs are tidyverse components but listed explicitly for clarity.
          rEnv = pkgs.rWrapper.override {
            packages = with pkgs.rPackages; [
              tidyverse
              tibble
              fs
              RPostgreSQL
              smotefamily
              imager
              gridExtra
              haven
              RcppTOML
              rjson
            ];
          };
        in
        {
          default = pkgs.mkShell {
            packages = [
              rEnv
              pkgs.uv
              pkgs.ruby
            ];
            shellHook = ''
              name="nix-cleaning-data"
              export R_LIBS_USER="$PWD/.Rlibs"
              export R_HISTFILE="$PWD/.Rhistory"
              export IN_NIX_DEVELOP=1
              source $HOME/bin/nix-env/bashrc
            '';
          };
        }
      );
    };
}
