# PixelOS 17.2 — Coolpad CPDAY11 (`cpday11`)

## `pixelos-17.2-20261220` (2026-12-20)
- **Release**: https://github.com/cpday11-dev/ota/releases/tag/pixelos-17.2-20261220
- **Flashing Guide**: https://github.com/cpday11-dev/docs/blob/main/pixelos/install.md
- **Build From Scratch**: https://github.com/cpday11-dev/docs/blob/main/build.md
- **Package**: Full signed A/B OTA `PixelOS_cpday11-17.2-20261220-0756.zip` (`2.57 GiB`, 14 partitions in `payload.bin`, split into `.part00` + `.part01` for GitHub Releases 2 GiB limit). `cpday11.json` stays `[]` until hosted as a single direct URL.
- **Merged ZIP SHA-256**: `414b6f37ec7d43beb50011faec9324ba94781021c5a3041b182dbbed13f65ef4`
- **Build ID**: `CP4A.261205.010` (Android 17 QPR2, SDK 37, Security Patch `2026-12-05`)
- **Kernel**: Self-compiled stamped GKI `6.12.92-android16-6-ga4392e362871-4k` (`KMI_GENERATION=6`, 362/362 vendor modules verified, ZRAM enabled).
- **Tablet Mode & Display**: Native 120Hz (`720x1158`, `240dpi`), calibrated `display_id_4627039422300187648.xml` auto-brightness curve, cutout-aware `AppHandle` pill.
- **Power**: Live OPP-calibrated `power_profile.xml` (`2946 mAh` design capacity, 6×A55 + 2×A76).
- **eSIM (Removable eUICC)**: Built-in headless `OpenEUICC` integration with native Android Settings switching fixes.
- **IMS**: Clean stock MTK `ImsService` (`VoLTE` / `VoWiFi`) with Android 17 compatibility shims and full SELinux `Enforcing` policy.
- **Recovery & VINTF**: PixelOS 17 Recovery inside `vendor_boot.img` (`fastbootd`, `update_engine_sideload`, build-time merged `202504` recovery SELinux), `android.hidl.allocator@1.0-service` VINTF compliance, header v4 `init_boot.img` (`Coolpad`/`CPDAY11` + `snapuserd`).
