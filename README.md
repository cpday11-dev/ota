# cpday11-dev OTA Repository

Multi-OS OTA metadata, signing public keys, and release index for **Coolpad CPDAY11** (`MT6789`).

## Directory Layout (Multi-OS)

Each OS / ROM uses its own top-level namespace so Android and mainline Linux ports coexist cleanly:

```text
pixelos/
  seventeen/
    API/
      updater/
        cpday11.json
        changelogs/
          cpday11.md
nura/
  duranium/
    cpday11-duranium-ota.pub.asc
    changelogs/
      cpday11.md
    coolpad-cpday11/
      edge/
        immutable/
          plasma-mobile/
            latest.json
```

## Release Tag Conventions

- **Nura Duranium (Mainline Linux 7.4)**: `nura-duranium-YYYYMMDD.HHMM`
- **PixelOS 17.2 (Android 17 QPR2)**: `pixelos-17.2-YYYYMMDD`
- **LineageOS (future)**: `lineage-23.2-YYYYMMDD`

## Nura Duranium (`systemd-sysupdate`) OTA

- **Live OTA Endpoint (Cloudflare R2)**:
  `https://cpday11-ota.hcgstudio.com/nura/duranium/coolpad-cpday11/edge/immutable/plasma-mobile/`
- **Signing Key**: Ed25519 `E5DA5799A2A1357510EEDEAAFB6140FAD5760500` (`nura/duranium/cpday11-duranium-ota.pub.asc`, embedded into Duranium images at `/usr/lib/systemd/import-pubring.pgp` and `/etc/systemd/import-pubring.pgp`).
- **Frontend**: Built-in KDE **Discover** (`discover-backend-sysupdate`) and CLI `updatectl`.
- **Publishing**: Built and signed via [cpday11-dev/nura-duranium-build](https://github.com/cpday11-dev/nura-duranium-build) (`build_duranium.sh` + `publish_ota_r2.sh`).

## Publishing a PixelOS OTA Build

1. Upload the signed A/B OTA ZIP (`payload.bin`) to Cloudflare R2 (`https://cpday11-ota.hcgstudio.com/pixelos/seventeen/...`) or a GitHub Release.
2. Generate metadata matching PixelOS 17 `Updater` (`net.pixelos.ota`) schema:
   ```bash
   python3 scripts/generate_pixelos_ota_json.py \
     --zip /path/to/PixelOS_cpday11-17.2-YYYYMMDD-HHMM.zip \
     --url https://cpday11-ota.hcgstudio.com/pixelos/seventeen/PixelOS_cpday11-17.2-YYYYMMDD-HHMM.zip \
     --version 17.2 \
     --os-patch-level 2026-12-05 \
     --os-sdk-level 37 \
     --datetime <ro.build.date.utc> \
     --out pixelos/seventeen/API/updater/cpday11.json
   ```
3. Update `pixelos/seventeen/API/updater/changelogs/cpday11.md` and push to `main`.
