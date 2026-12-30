# AFRI OS Architecture

- **Base**: Debian live-build (`amd64`, `iso-hybrid`)
- **Desktop**: Minimal GNOME Core + custom GTK4/CSS branding (`afri-personalize`)
- **Security**: AppArmor, default-drop `nftables`, `unattended-upgrades`
- **Management**: `afri-control` Python/GTK4 utility reading `/proc` and `systemctl`
