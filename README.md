# cpday11-dev OTA Repository

Multi-ROM OTA metadata and release index for **Coolpad CPDAY11** (`MT6789`).

## Directory Layout (Multi-ROM)
Each ROM uses its own top-level namespace so multiple OS ports can coexist cleanly:

```text
pixelos/
  seventeen/
    API/
      updater/
        cpday11.json
        changelogs/
          cpday11.md
# Future ports:
# lineageos/
#   lineage-23.2/
#     ...
```

## Release Tag Convention
- PixelOS: `pixelos-17.2-YYYYMMDD`
- LineageOS (future): `lineage-23.2-YYYYMMDD`

## Publishing a PixelOS OTA Build
1. Upload the signed A/B OTA ZIP (`payload.bin`) to a GitHub Release (or HTTPS object store if >2 GB).
2. Generate metadata matching PixelOS 17 `Updater` (`net.pixelos.ota`) schema:
   ```bash
   python3 scripts/generate_pixelos_ota_json.py \
     --zip /path/to/PixelOS_cpday11-17.2-YYYYMMDD-HHMM.zip \
     --url https://github.com/cpday11-dev/ota/releases/download/pixelos-17.2-YYYYMMDD/PixelOS_cpday11-17.2-YYYYMMDD-HHMM.zip \
     --version 17.2 \
     --os-patch-level 2026-12-05 \
     --os-sdk-level 37 \
     --datetime <ro.build.date.utc> \
     --out pixelos/seventeen/API/updater/cpday11.json
   ```
3. Update `pixelos/seventeen/API/updater/changelogs/cpday11.md` and push to `main`.

## Alternative Install Methods
- **Local update**: In **Settings → System → System update**, pick **Install local update**.
- **Recovery sideload**: `adb reboot recovery` → **Apply update → Apply from ADB** → `adb sideload <ota.zip>`.
- **Fastbootd single-partition flash** (development): `adb reboot fastboot` → `fastboot flash system_ext system_ext.img`.
