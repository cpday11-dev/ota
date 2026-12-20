# PixelOS 17.2 — Coolpad CPDAY11 (`cpday11`)

## Initial Clean Bringup (`pixelos-17-qpr2`)
- **Kernel**: Self-compiled stamped GKI `6.12.92-android16-6-ga4392e362871-4k` (100% KMI symbol & CRC match against all 362 vendor modules, ZRAM enabled).
- **Tablet Mode & Display**: Native 120Hz (`720x1158`, `240dpi`), calibrated `display_id_4627039422300187648.xml` auto-brightness curve, cutout-aware `AppHandle` pill.
- **Power**: Live OPP-calibrated `power_profile.xml` (`2946 mAh` design capacity, 6×A55 + 2×A76).
- **eSIM (Removable eUICC)**: Built-in headless `OpenEUICC` integration with native Android Settings switching fixes.
- **IMS**: Clean stock MTK `ImsService` (`VoLTE` / `VoWiFi`) with Android 17 compatibility shims and full SELinux `Enforcing` policy.
- **Recovery & Security**: Clean PixelOS 17 Recovery inside `vendor_boot` (`fastbootd`, `update_engine_sideload`), clean `init_boot` (header v4, `Coolpad`/`CPDAY11`), certified stock fingerprint, `ro.adb.secure=1`, `ro.debuggable=0`.
- **OTA**: Native PixelOS `Updater` pre-configured for `cpday11-dev/ota`.
