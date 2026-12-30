<div align="center">

# AFRI OS 0.1

**An independent Debian-based GNOME operating system engineered for clarity, security, and practical hardware efficiency.**

[![Base](https://img.shields.io/badge/base-Debian%20live--build-071124?style=for-the-badge&logo=debian&logoColor=00E5FF)](docs/ARCHITECTURE.md)
[![Desktop](https://img.shields.io/badge/desktop-GNOME-0E1D38?style=for-the-badge&logo=gnome&logoColor=7C5CFF)](docs/ARCHITECTURE.md)
[![License](https://img.shields.io/badge/license-GPLv3-071124?style=for-the-badge)](LICENSE)
[![Status](https://img.shields.io/badge/status-0.1.0--alpha1%20source-1A163D?style=for-the-badge)](VERSION)

Founder & Author: **Diriba Abera** · Planned Portal: **[AfriOS.org](https://AfriOS.org)** · Repository: **[script-ill/Afri-OS](https://github.com/script-ill/Afri-OS)**

</div>

---

## Vision & Identity

AFRI OS is built around a cohesive visual identity—**deep African midnight blue** (`#071124`), **electric cyan** (`#00E5FF`), and **subtle violet** (`#7C5CFF`)—paired with native GNOME ergonomics rather than heavy extension stacks. It preserves Debian package management while unifying system monitoring (`afri-control`) and multi-ecosystem software handling (`afri-store`).

## Documentation Index

| Document | Focus | Status |
| :--- | :--- | :--- |
| [ARCHITECTURE.md](docs/ARCHITECTURE.md) | System layers, `live-build` layout, and component boundaries | Starter draft |
| [BUILDING.md](docs/BUILDING.md) | Host prerequisites, validation, and ISO build flow | Starter draft |
| [INSTALLATION.md](docs/INSTALLATION.md) | Checksum verification, VM/USB media, and Calamares setup | Starter draft |
| [SECURITY.md](docs/SECURITY.md) | `nftables`, AppArmor, updates, and planned privacy profiles | Starter draft |
| [PERFORMANCE.md](docs/PERFORMANCE.md) | `zram`, `sysctl`, and 2 GB / 4 GB / 8 GB VM benchmark rules | Starter draft |
| [TESTING.md](docs/TESTING.md) | Static checks, ISO integrity, security, and telemetry scripts | Starter draft |

## Screenshots & Visual Identity

Add real VM captures under `docs/screenshots/` once your QEMU/KVM boots are verified (avoid marketing mockups or unverified screenshots):

| Preview | Slot | Planned Capture Source |
| :--- | :--- | :--- |
| `branding/logo/afri-logo.svg` | Brand Mark | Vector logo asset (`#071124` / `#00E5FF` / `#7C5CFF`) |
| `branding/wallpapers/afri-midnight-wave.svg` | Desktop Backdrop | Default midnight-wave SVG wallpaper |
| `docs/screenshots/gnome-desktop.png` | GNOME Session | Pending first QEMU/KVM boot capture |
| `docs/screenshots/afri-control.png` | AFRI Control | Pending GTK4 UI screenshot |
| `docs/screenshots/afri-store.png` | AFRI Store | Pending GTK4 UI & backend view |

## Key Features

* **Lean GNOME Desktop & Branding:** Custom GTK4/CSS styling, SVG logo and wallpaper assets, and `afri-personalize` for `gsettings`-backed appearance persistence.
* **AFRI Control (`applications/afri-control`):** Python/GTK4 utility (with a CLI fallback) that reads `/proc/meminfo` and `systemctl` state safely.
* **AFRI Store (`applications/afri-store`):** Modular package detector and policy engine for `.deb`/APT, Flatpak, AppImage, and Windows `.exe`/`.msi` handoffs via Wine/Bottles—with explicit confirmation prompts and clear boundaries for unsupported formats.
* **Security Baseline:** `nftables` default-drop inbound rules, AppArmor enablement, and `unattended-upgrades` hooks.
* **Memory-Conscious Defaults:** `systemd-zram-generator` configuration and conservative `sysctl` tuning (`vm.swappiness=20`, `vm.vfs_cache_pressure=75`).
* **Live-Build Automation:** Reproducible configuration layout under `config/` plus validation, build, clean, and test scripts.

## Ecosystem Support Matrix

| Ecosystem | Formats | Handling in AFRI OS 0.1 | Notes |
| :--- | :--- | :--- | :--- |
| **Debian Native** | `.deb`, APT | Native `apt-get` / `pkexec` backend | Preserves Debian dependency and signature checks |
| **Sandboxed Linux** | `.flatpak`, `.flatpakref` | User-scope `flatpak` backend | Recommended for Bottles (`com.usebottles.bottles`) |
| **Portable Linux** | `.appimage` | Staged copy + explicit `+x` prompt | Warns user to verify publisher and SHA-256 first |
| **Windows Compat** | `.exe`, `.msi` | Isolated Wine prefix / Bottles handoff | No silent execution; compatibility varies |
| **Android (Optional)** | `.apk` | Disabled by default in 0.1 | Waydroid is not part of the base 2 GB profile |
| **macOS / iOS** | `.dmg`, `.pkg`, `.ipa` | Explicitly blocked locally | Shown as unsupported with external guidance |

## Target Hardware & Honest Expectations

* **2 GB RAM:** Basic usability only; keep heavy browser tabs, Flatpak workloads, and Wine/Bottles out of default 2 GB sessions.
* **4 GB RAM:** Practical everyday desktop and build-prep target (watch available RAM during `live-build` squashfs/chroot steps).
* **8 GB RAM:** Comfortable multitasking and VM testing.
* **Architecture & Media:** `x86_64` dual-core and newer, HDDs/SSDs, UEFI and legacy BIOS where supported by the hybrid ISO.

## Repository Layout

```text
afri-os/
├── VERSION
├── .gitignore
├── README.md
├── LICENSE
├── docs/                # Architecture, build, install, security, perf, and test guides
├── config/              # live-build auto config, package lists, hooks, chroot overlays
├── branding/            # Logo, wallpaper, and GTK4 theme assets
├── applications/
│   ├── afri-control/    # System monitor & service status utility
│   └── afri-store/      # Multi-ecosystem detector, policy, and backends
├── scripts/             # validate.sh, build.sh, clean.sh, test.sh
└── tests/               # ISO, security, and telemetry checks

```

## Quick Start

```bash
cd ~/afri-os
chmod +x scripts/*.sh config/hooks/live/*.chroot config/includes.chroot/usr/local/bin/afri-personalize tests/*/*.sh
./scripts/validate.sh
./tests/security/check_security.sh
./tests/performance/bench_host.sh

```

To build a bootable ISO, run `./scripts/build.sh` on a Debian-compatible `live-build` host (if Linux Mint's Ubuntu-derived `live-build` tooling or archive keys cause friction, prefer a clean Debian VM or container), then verify `SHA256SUMS` and test inside an isolated QEMU/KVM VM before touching physical disks.

## Development Status & Known Limitations

* **Implemented in source:** Directory skeleton, `live-build` config/hooks, starter branding/GTK4 CSS, `afri-control` collector/app, `afri-store` detector/policy/backends, and validation/check scripts.
* **Not yet verified in this repo:** Full `afri-store` GTK4 UI/unit tests, Calamares installer branding/preseed, completed GDM/Plymouth assets, real ISO build artifacts/SHA256 checksums, and side-by-side 2 GB/4 GB/8 GB VM RAM & boot benchmarks against stock Debian GNOME.
* **Security scope:** AFRI OS does not claim complete anonymity or invulnerability; optional Tor Browser, DNS privacy, and MAC randomization profiles remain planned/optional work.

## Contributing & License

Licensed under **GPLv3** (see [LICENSE](LICESE)). Push changes to `main` via SSH (`git@github.com:script-ill/Afri-OS.git`) after running `./scripts/validate.sh` and keeping build artifacts out of Git.

