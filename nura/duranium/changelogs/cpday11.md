# Coolpad CPDAY11 — Nura Duranium Changelog

## 20261224.0650 (2026-12-24) — Initial Hardware-Verified Clean Release & First OTA

- **Hardware-Verified First-Boot Flow**: Verified end-to-end on Coolpad CPDAY11 from wiped `userdata` through `cpday11-userdata-init` (automatic per-device LUKS2 + ext4 initialization), non-interactive `systemd-firstboot` (`99-cpday11-non-interactive.conf`), `plymouth.enable=0`, split-DRM KMS auto-detect in `nura-oobe-session`, Chinese Nura OOBE, Chinese Plasma Mobile, and Nura Tricks.
- **Clean Reproducible Source Tree**: All modified upstream forks (`linux`, `u-boot-mtk-g99`, `ModemManager`, `pmaports`, `pmbootstrap`) published under `https://github.com/cpday11-dev` with full upstream Git history preserved; zero local `.patch` files in `pmaports`.
- **Mainline Linux 7.4**: KVM VHE virtualization (paired with KVM-patched `lk.img`), MT6789 CONNSYS Wi-Fi/BT, CCCI/DPMAIF 4G LTE + VoLTE, audio (AFE + MT6366 + AW88394), 60/90/120Hz display, Panfrost GPU, battery/thermal/RTC/sensors/torch, and PSCI deep standby.
- **Custom Chinese/English OOBE (`nura-oobe`)**: Touch-first first-boot wizard with built-in touch keyboard, instant 简体中文/繁體中文/English switching, Plasma Mobile Chinese locale setup, optional LUKS2 passphrase enrollment, and container mirror preset.
- **Nura Tricks (`nura-tricks`)**: Refactored for immutable `/usr` — replaced host APK mirror switching with rootless **container internal Tsinghua TUNA mirror toggle**, alongside AI apps and native ARM64 Steam.
- **Signed A/B OTA (`systemd-sysupdate`)**: Configured KDE Discover (`discover-backend-sysupdate`) & `updatectl` against `https://cpday11-ota.hcgstudio.com/nura/duranium/coolpad-cpday11/edge/immutable/plasma-mobile/` with Ed25519 GPG verification (`E5DA5799A2A1357510EEDEAAFB6140FAD5760500`).
- **First-Flash Bundle**: Includes KVM-patched `lk.img`, U-Boot (`boot_uboot.img` / `vendor_boot_uboot.img`), AVB-disabled `vbmeta*`, empty `dtbo`/`init_boot`, MTK-safe `super_duranium.simg`, first-boot per-device LUKS2 `userdata_init.img`, and `flash_nura.sh` / `flash_nura.bat`.
