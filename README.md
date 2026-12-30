# AFRI OS 0.1

AFRI OS is an independent Debian-based Linux distribution founded by Diriba Abera (`AfriOS.org`), designed around a lean GNOME desktop, deep African midnight blue/cyan/violet visual identity, `nftables` + AppArmor defaults, zram support, and the `afri-control` system utility.

## Target Hardware
- 2 GB RAM: Basic usability (lightweight workflows)
- 4 GB RAM: Comfortable everyday operation
- 8 GB RAM: Smooth multitasking
- x86_64 dual-core CPUs, HDDs and SSDs, UEFI and legacy BIOS (where supported)

## Quick Start
1. Extract `afri-os-skeleton.zip` and populate files.
2. Run `./scripts/validate.sh`.
3. On a Debian build host with `live-build`, run `./scripts/build.sh`.
