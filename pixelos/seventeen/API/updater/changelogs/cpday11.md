# PixelOS 17.2 — Coolpad CPDAY11 (`cpday11`)

## `pixelos-17.2-20261220` (2026-12-20)
- **Release**: https://github.com/cpday11-dev/ota/releases/tag/pixelos-17.2-20261220
- **Direct Single-File OTA (Cloudflare R2)**: https://cpday11-ota.hcgstudio.com/pixelos/seventeen/PixelOS_cpday11-17.2-20261220-0938.zip
- **Online In-App Updater**: Live via `pixelos/seventeen/API/updater/cpday11.json` (HTTP Range enabled on Cloudflare R2).
- **Flashing Guide**: https://github.com/cpday11-dev/docs/blob/main/pixelos/install.md
- **Build From Scratch**: https://github.com/cpday11-dev/docs/blob/main/build.md
- **Package**: Full signed A/B OTA `PixelOS_cpday11-17.2-20261220-0938.zip` (`2.57 GiB` / `2,757,514,397` bytes, 14 partitions in `payload.bin`), hosted directly as a single file on Cloudflare R2 (`cpday11-ota.hcgstudio.com`). Bootstrap/recovery images and `copy-partitions-cpday11.zip` are hosted on the GitHub Release.
- **ZIP SHA-256**: `7d0e6176d736e13b9794cacf53b0430ff4a278b9e18d26bc903c1e62689ae072`
- **Build ID**: `CP4A.261205.010` (Android 17 QPR2, SDK 37, Security Patch `2026-12-05`)
- **Kernel**: Self-compiled stamped GKI `6.12.92-android16-6-ga4392e362871-4k` (`KMI_GENERATION=6`, 362/362 vendor modules verified, ZRAM enabled).
- **Hardware-Verified A/B OTA & Recovery**:
  - Live-verified full `adb sideload` install (`Total xfer: 1.00x`) → boot to slot `_b` (`slot1_successful=1`) → Virtual A/B snapshot merge (`MergeCompleted → none`) with user data retained.
  - Added full A/B runtime (`update_engine`, `update_engine_client`, `update_verifier`, `otapreopt_script`, `bootctl`).
  - Fixed Recovery `vendor_ramdisk01` SELinux context clobbering (`BOARD_RECOVERY_IMAGE_PREPARE` now preserves stock MTK `vendor_file_contexts`, `vendor_property_contexts`, `vendor_service_contexts`, and `odm_property_contexts`, resolving `hal_bootctl_default` access to `/dev/block/sdc1` and `/dev/ufs-bsg0`).
  - Included signed `copy-partitions-cpday11.zip` (mandatory once from factory stock to sync all 11 zero-filled `_b` firmware partitions).
- **Tablet Mode & Display**: Native 120Hz (`720x1158`, `240dpi`), calibrated `display_id_4627039422300187648.xml` auto-brightness curve, cutout-aware `AppHandle` pill.
- **Power**: Live OPP-calibrated `power_profile.xml` (`2946 mAh` design capacity, 6×A55 + 2×A76).
- **eSIM (Removable eUICC)**: Built-in headless `OpenEUICC` integration with native Android Settings switching fixes.
- **IMS**: Clean stock MTK `ImsService` (`VoLTE` / `VoWiFi`) with Android 17 compatibility shims (`isBound=true`, SELinux `Enforcing`).
- **Recovery & VINTF**: PixelOS 17 Recovery inside `vendor_boot.img` (`fastbootd`, `update_engine_sideload`, build-time merged `202504` recovery SELinux), `android.hidl.allocator@1.0-service` VINTF compliance, header v4 `init_boot.img` (`Coolpad`/`CPDAY11` + `snapuserd`).
