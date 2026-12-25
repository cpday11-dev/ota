# Coolpad CPDAY11 — Nura Duranium Changelog

## 20261225.2105 (2026-12-25) — Hardware Video Decode/Encode (VDEC/VENC), CONNSYS GPS + `opengps-mtk` & USB-Awake

- **MediaTek MT6789 Hardware Video Codec Suite (`linux-postmarketos-mediatek-g99 7.4-r13`, `cpday11-dev/linux` `7fc1658b4`)**:
  - **`mt6789-vdec` (`/dev/video3`)**: Full stateful V4L2 M2M hardware video decoder supporting **H.264 / HEVC / VP9 / VP8** (`NV12` / `NM12`) with zero-copy `VIDIOC_EXPBUF` DMA-BUF export and direct **Firefox V4L2 / `libavcodec`** hardware decoding (`gfxtest v4l2 -d /dev/video3` → `V4L2_SUPPORTED=TRUE`, `H264 HEVC VP90 VP80` → `NV12 NM12`).
  - **`mt6789-venc` (`/dev/video2`)**: Full V4L2 M2M hardware video encoder supporting **H.264 / HEVC / VP8** paired with packaged VPU firmware (`cpday11-venc-fw`).
  - **Real-Hardware Verification**: End-to-end VENC→VDEC hardware loopback at **720p H.264 (100.2 fps)** & **720p HEVC (104.0 fps)** plus **1080p VP9 (50.9 fps)** & **720p VP8 (99.1 fps)** via `/usr/lib/libavcodec.so.63` with 100% bit-exact output and 0 VDEC/VENC IOMMU faults.
- **In-Tree MT6789 CONNSYS GPS + Open-Source `opengps-mtk` & Geoclue Integration (`opengps-mtk 0_git20261110-r1`, `device-coolpad-cpday11 1-r33`)**:
  - Added in-tree `mtk-connsys-gps` (`/dev/stpgps`) driver managing CONNSYS EMI, `VCN28`, `WMT_OP_FUNC_CTRL(GPS)`, and `GPIO25` external GPS LNA.
  - Packaged and enabled open-source `opengps-mtk` (`opengps.service`) driving MT6789 `MOET_L1_DSP_0007_0115` firmware with safe minimal MT6789 `FE08` configuration (avoiding MT6755 RF tuning fields that disrupt shared `MT6631` A-die Wi-Fi/Bluetooth RF), broadcasting NMEA to `/run/opengps/gps0` (pty) and `/run/opengps/nmea.sock` (Geoclue Unix socket).
  - Configured Geoclue (`/etc/geoclue/conf.d/90-cpday11-opengps.conf`) with `network-nmea` (`/run/opengps/nmea.sock`) and disabled unsupported `modem-gps`. Verified live with `where-am-i` (end-to-end `GPS GGA+RMC` + GeoIP/3GPP/Wi-Fi fallback) and full concurrent 5 GHz/2.4 GHz Wi-Fi (0% loss, 1.6–13.1 ms) + BlueZ BLE scanning across warm reboots.
- **USB-Connected Suspend Inhibitor (`device-coolpad-cpday11 1-r33`)**:
  - Added `cpday11-usb-awake.service` + udev sync rules (`95-cpday11-usb-awake.rules`) holding a `systemd-inhibit --what=sleep` lock automatically whenever USB power/data is attached.
- **Alpine `edge` Dependency Sync**:
  - Rebuilt `mesa-vulkan-panfrost 999927.0.0_git20261216-r7` against Alpine `edge` `libdisplay-info 0.4.0`.

## 20261225.0518 (2026-12-25) — Full In-Tree MT6789 CONNSYS Stack & Default EDK2 UEFI Boot

- **In-Tree MT6789 CONNSYS Kernel Driver Stack (`linux-postmarketos-mediatek-g99 7.4-r12`, `cpday11-dev/linux` `c735927d8`)**:
  - Replaced all 6 out-of-tree `mt6789-connsys` modules and userspace `mtk-wmt-init` / `mtk-connsys.service` character-device initialization with a clean 5-patch in-tree Linux 7.4 driver stack (`0` `checkpatch.pl` errors, `0` `W=1` warnings):
    - `mtk_ccci`: Exported `mtk_ccci_wait_modem_ready()` so CONNSYS automatically defers `CON_PWR_ON` until MD1 completes HS1/HS2, eliminating MCIF exceptions with zero userspace ordering hacks.
    - `mtk-connsys` (`drivers/soc/mediatek/mtk_connsys/` + DT binding `mediatek,mt6789-connsys.yaml`): Native BTIF UART/APDMA transport with IRQ-safe `dpidle` clock gating (zero IRQ storms), A-die `MT6631` detection, EMI firmware loader, STP full-mode framing, WMT PSM state machine, autonomous sleep statistics, and auxiliary bus child registration.
    - `btmtk_stp` (`drivers/bluetooth/btmtk_stp.c`): Native BlueZ HCI driver over CONNSYS STP supporting Classic + BLE 5.0, per-device factory BD_ADDR loading (`mediatek/mt6789/BT_Addr`), and clean `s2idle` suspend/resume.
    - `mtk-connsys-wifi` (`drivers/net/wireless/mediatek/mtk_connsys_wifi/`): Native `mac80211` Wi-Fi driver for `MT6789 SOC2_2` (`MT6631` A-die) with AXI/PDMA ring engine over LK-reserved Wi-Fi EMI DMA pool (`memremap_wc`), N9 RAM firmware & NVRAM (`mediatek/mt6789/WIFI`) loading, Ring 0 802.3 header translation, HW CCMP/GCMP crypto, dual-band 2.4 GHz & 5 GHz HT40 STA support, A-MPDU, and `s2idle` suspend/resume (experimental VHT80 opt-in via `vht_enable=1`).
  - Upstreamed the MT6789 `MFG_TIMESTAMP` (`0x130`) and Panfrost DRM explicit `VM_BIND` v1.8 patches directly into `cpday11-dev/linux` (`cpday11-7.4`), restoring zero local kernel `.patch` files in `pmaports`.
- **Real-Hardware Verification (Coolpad CPDAY11, in-tree `7.4` stack)**:
  - **5 GHz Wi-Fi (Ch 44 / 5220 MHz HT40, WPA3-SAE)**: Auto-connect, DHCPv4 + IPv6 SLAAC, IPv4 Ping min **7.17 ms**, IPv6 Ping min **5.54 ms**, HTTPS download **66.7 Mbps** (`20 MB / 2.40 s`), `14,197/14,197` RX (`fcs=0, icv=0`), `6,945/6,945` TX tokens freed (`0` leaks).
  - **2.4 GHz Wi-Fi (Ch 11 HT40, WPA3-SAE)**: Auto-connect, IPv4/IPv6 0% loss, `0` RX errors, `0` TX token leaks.
  - **BlueZ Bluetooth (`hci0`) & 4G LTE Coexistence (`wwan0`)**: Factory BD_ADDR (`DA:08:46:24:30:8A`), live BLE scanning, and concurrent 4G LTE (`state=ready`, `wdt_count=0`, `wwan0` ping 0% loss).
  - **PSCI `s2idle` Deep Standby (`rtcwake -m freeze -s 8`)**: Clean suspend/resume with ticking CONNSYS sleep counters (`bt`/`wf`), automatic Wi-Fi reconnect, intact BT scanning and 4G LTE connectivity, and zero kernel warnings/errors.
- **Immutable Device Integration (`device-coolpad-cpday11 1-r30`)**:
  - Removed obsolete `mtk-connsys.service`, `cpday11-connsys-init`, and `mtk-wmt-init` binary; wired per-device read-only factory NVRAM symlinks (`/usr/lib/firmware/mediatek/mt6789/{WIFI,BT_Addr}` → `/run/ccci_fs/.lower/nvdata/APCFG/APRDEB/{WIFI,BT_Addr}`).
  - Includes KeePassXC default config (`keepassxc.ini`) and Firefox/desktop MIME defaults (`mimeapps.list`).
- **Default EDK2 / Project Mu UEFI Bootloader (`boot_edk2.img` + `vendor_boot_edk2.img`)**:
  - Switched the Android → Nura Duranium first-flash bundle (`package_first_flash.sh`, `flash_nura.sh` / `flash_nura.bat`) from U-Boot to LK-chainloaded **EDK2 / Project Mu (Silicium UEFI)** (`boot_edk2.img` + freshly packed `7.4-r12` `vendor_boot_edk2.img`) with Project Renegade boot logo, native MT6789 UFS HCI, EBBR `EFI_DT_FIXUP_PROTOCOL`, nested `super` GPT auto-discovery (`systemd-boot`), and UEFI Shell / Reboot-to-Fastboot menu.

## 20261225.0148 (2026-12-25) — PanVK Vulkan 1.4 CTS 100% Pass, Kernel VM_BIND & GPU Timestamps, Ubuntu glibc PanVK & Browser/Passkey Stack

- **PanVK Vulkan 1.4 Valhall v9 JM Conformance Fixes (`mesa-vulkan-panfrost 999927.0.0_git20261216-r7`, Mali-G57 MC2)**:
  - **P0 Crash Fixes**: Fixed sparse attachment NULL dereference and Valhall v9 `vkCmdEndRendering2KHR` NULL function pointer SIGSEGVs (21 crashes resolved).
  - **Queries & Multiview**: Fixed multiview query pooling/propagation, pipeline statistics, and concurrent queries on v9 JM (202 failures/DeviceLost resolved).
  - **YCbCr & Descriptor Heap**: Guarded `lower_heap_tex` so non-heap multiplane YCbCr shaders never lose `nir_tex_src_plane` (YCbCr 102/102 + 85/85 pass).
  - **Geometry / Tessellation / Clip-Cull / Index Bounds**: Fixed empty-VS GS/Tess pipelines, instanced vertex attributes, user clip/cull distances (`PANVK_CULL_IND_SLOT0/1`), 16-bit I/O across GS/TCS/TES, and 64-bit index buffer bounds validation (eliminating kernel `AS0/AS2` GPU page faults).
  - **Robustness2 (`VK_EXT_robustness2`)**: Added runtime descriptor-aware `va_lower_robust_image2_instr()` on Valhall v9+ inspecting Texture word 0 / Buffer word 7 `RGB Component Order` for exact `(0,0,0,1)` vs `(0,0,0,0)` out-of-bounds and `nullDescriptor` reads (`84/84` pass).
  - **BC5 Blit Exactness**: Defaulted `VK_FORMAT_BC5_UNORM_BLOCK` compute decode to exact `VK_FORMAT_R8G8_UNORM` via `BC_OUT_UNORM8` (`PANVK_BC7_COMPACT=1` preserves `EAC_R11G11`).
  - **SPIR-V Large Constant Data (`spirv_assembly.constant_data`)**: Eliminated O(N²) NIR copy-prop / dead-write / load-store-vectorize bottlenecks on 32k–131k element stores and fixed upstream `SpvOpSpecConstantDataKHR` inline-word buffer over-read `SIGBUS` (`8/8` cold-compile pass under `--deqp-watchdog=enable`).
  - **Arm Mali Waiver #4936 Software Workaround (Valhall v9 NIR)**: Added zero-overhead-when-unused NIR lowering (`va_lower_mirrored_repeat_offset_instr`) detecting `MALI_WRAP_MODE_MIRRORED_REPEAT` at runtime and reducing large texel offsets modulo `2 * mip_extent` (mapping `r == ext` losslessly to `coord + 1.0, off' = 0`), resolving the Mali-G57 hardware erratum across all 504 Khronos Waiver #4936 cases.
- **Verified Khronos Vulkan CTS `1.4.7.2` & `vkpeak` Results (live installed `20261225.0148`, `/usr/lib/libvulkan_panfrost.so`, 0 kernel GPU faults)**:
  - **Pass 1 (`cts_new_features.txt`, 5,576 cases / 13 categories)**: **`3,488 / 3,488 (100.00%)`** (`2,088 NotSupported`, `0 Fail`, `0 Crash`, `0 Waived`; up from `3,291 / 3,488 = 94.35%`).
  - **Pass 2 (`cts_broad_sample.txt`, 6,190 cases / 34 categories)**: **`2,298 / 2,298 (100.00%)`** (`3,892 NotSupported`, `0 Fail`, `0 Crash`, `0 Waived`; up from `2,188 / 2,298 = 95.21%`).
  - **Arm Mali Waiver #4936 full regression (`waivers.xml`, 504 cases)**: **`504 / 504 (100.00%)`** (`0 Fail`).
  - **Custom Vulkan 1.4 suite (`vk_full_test` 43 + `vk_test_r2` 9 + `vk_test_r3` 18 non-root & root)**: **`70 / 70 (100.00%)`**, `0` dmesg GPU faults.
  - **`vkpeak` (Mali-G57 MC2 @ 1.10 GHz)**: `fp32-scalar 70.27 GFLOPS` (99.8% theoretical), `fp16-vec4 138.11 GFLOPS` (98.1%), `int8-dotprod 281.36 GIOPS` (99.9%), `copy-h2d 6.45 GB/s`, `copy-d2d 6.27 GB/s`.
- **Mainline Linux 7.4 Kernel (`linux-postmarketos-mediatek-g99 7.4-r11`)**: Enabled MT6789 `MFG_TIMESTAMP` (`0x130`) routing into Mali `GPU_TIMESTAMP` (supporting `VK_KHR_calibrated_timestamps`, `VK_KHR_shader_clock`, and `VK_QUERY_TYPE_TIMESTAMP`) and added Panfrost DRM explicit `VM_BIND` UAPI v1.8 for sparse resources and asynchronous VA binding.
- **Ubuntu 24.04 glibc PanVK Sync (`nura-tricks 1.1.0-r1`)**: Cross-compiled matching `r7` Ubuntu 24.04 glibc `/usr/lib/nura-glibc-vulkan/libvulkan_panfrost.so` (`GLIBC <= 2.38`, SHA-256 `5e1fb00084bb9d40d8ecfd12c5731104e12c2c58c8306593e783e88afd50ccb9`) for Steam / DXVK / container apps.
- **Browser, Password Manager & Passkey Stack (`device-coolpad-cpday11 1-r29`, `cable-uhid-bridge 0.1.3`)**: Preinstalled Firefox (`mobile-config-firefox`), KeePassXC (`keepassxc-browser` + Firefox native messaging manifest + default config), `cable-uhid-bridge` virtual USB FIDO2/WebAuthn caBLE v2 passkey bridge, updated default MIME handlers, and refreshed Plasma Mobile Folio homescreen defaults.

## 20261224.1800 (2026-12-24) — Dual Cameras, PanVK Vulkan, Modem/Plasma Fixes & Chinese/English OOBE IME

- **Dual Camera Subsystem (`cpday11-dev/linux` + `libcamera` SoftISP)**: Added MediaTek MT6789 `SENINF` / `CAMSV` CSI-2 capture pipeline, `ET5907` camera PMIC, rear `SC5000CS` (4096×3072) + `GT9772` AF VCM, and front `OV8856` (3280×2464) drivers with corrected Linux DT sensor rotations (`270°` rear / `90°` front), `OV8856` format validation fix, and Panfrost Mali-G57 GPU SoftISP tuning configs. Verified live in `plasma-camera` on both rear and front cameras with full power-domain (`cam`/`cam_rawa`/`cam_rawb`) `off-0` idle recovery.
- **PanVK Vulkan 1.4 (`cpday11-dev/mali-panvk`)**: Added standalone `mesa-vulkan-panfrost` ICD with Mali Valhall v9 (JM / Mali-G57) and Panfrost DRM fixes plus `vulkan-tools`.
- **Cellular Modem & Network UI Fixes (`cpday11-dev/ModemManager`, `cpday11-dev/plasma-nm`, `cpday11-dev/plasma-mobile`)**: Fixed `mtk-ccci` PDN retry, APN lock, and redundant `CFUN`/`COPS` resets; deduplicated `cpday11-apn-autoprov` logs; fixed `kcm_wifi_mobile` rfkill toggle storm, `kcm_cellularnetwork` mobile data toggle, unmanaged `wlan1` scan/hotspot skipping, Qt 6.12 task switcher, action drawer quick-settings shadowing, and `SignalStrengthIndicator` `wirelessStatus` ReferenceError.
- **Nura OOBE (`cpday11-dev/nura-oobe`)**: Marks `plasma-mobile-initial-start` complete after OOBE (avoiding cellular PDN re-activation loops), and automatically configures both Chinese and English virtual keyboard layouts (`enabledLocales=zh_CN,en_US` / `zh_TW,en_US`) in `plasmakeyboardrc` when selecting Chinese during first-boot setup.
- **KDE Discover OTA AppStream Metadata**: Added `eco.nura.duranium.cpday11.metainfo.xml` to OTA releases and `cpday11-ota-source.conf` for native Discover system update display.
- **Zero-Patch Git Repository Policy**: All modified packages (`linux`, `mali-panvk`, `ModemManager`, `nura-oobe`, `nura-tricks`, `plasma-mobile`, `plasma-nm`) are maintained as clean `cpday11-dev` GitHub forks/repos with full upstream history and zero local `.patch` files in `pmaports`.

## 20261224.0650 (2026-12-24) — Initial Hardware-Verified Clean Release & First OTA

- **Hardware-Verified First-Boot Flow**: Verified end-to-end on Coolpad CPDAY11 from wiped `userdata` through `cpday11-userdata-init` (automatic per-device LUKS2 + ext4 initialization), non-interactive `systemd-firstboot` (`99-cpday11-non-interactive.conf`), `plymouth.enable=0`, split-DRM KMS auto-detect in `nura-oobe-session`, Chinese Nura OOBE, Chinese Plasma Mobile, and Nura Tricks.
- **Clean Reproducible Source Tree**: All modified upstream forks (`linux`, `u-boot-mtk-g99`, `ModemManager`, `pmaports`, `pmbootstrap`) published under `https://github.com/cpday11-dev` with full upstream Git history preserved; zero local `.patch` files in `pmaports`.
- **Mainline Linux 7.4**: KVM VHE virtualization (paired with KVM-patched `lk.img`), MT6789 CONNSYS Wi-Fi/BT, CCCI/DPMAIF 4G LTE + VoLTE, audio (AFE + MT6366 + AW88394), 60/90/120Hz display, Panfrost GPU, battery/thermal/RTC/sensors/torch, and PSCI deep standby.
- **Custom Chinese/English OOBE (`nura-oobe`)**: Touch-first first-boot wizard with built-in touch keyboard, instant 简体中文/繁體中文/English switching, Plasma Mobile Chinese locale setup, optional LUKS2 passphrase enrollment, and container mirror preset.
- **Nura Tricks (`nura-tricks`)**: Refactored for immutable `/usr` — replaced host APK mirror switching with rootless **container internal Tsinghua TUNA mirror toggle**, alongside AI apps and native ARM64 Steam.
- **Signed A/B OTA (`systemd-sysupdate`)**: Configured KDE Discover (`discover-backend-sysupdate`) & `updatectl` against `https://cpday11-ota.hcgstudio.com/nura/duranium/coolpad-cpday11/edge/immutable/plasma-mobile/` with Ed25519 GPG verification (`E5DA5799A2A1357510EEDEAAFB6140FAD5760500`).
- **First-Flash Bundle**: Includes KVM-patched `lk.img`, U-Boot (`boot_uboot.img` / `vendor_boot_uboot.img`), AVB-disabled `vbmeta*`, empty `dtbo`/`init_boot`, MTK-safe `super_duranium.simg`, first-boot per-device LUKS2 `userdata_init.img`, and `flash_nura.sh` / `flash_nura.bat`.
