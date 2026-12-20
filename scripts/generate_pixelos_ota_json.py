#!/usr/bin/env python3
"""Generate a PixelOS 17 Updater JSON entry for a signed A/B OTA zip.

Usage:
  python3 scripts/generate_pixelos_ota_json.py \
    --zip /path/to/PixelOS_cpday11-17.2-YYYYMMDD-HHMM.zip \
    --url https://github.com/cpday11-dev/ota/releases/download/pixelos-17.2-YYYYMMDD/PixelOS_cpday11-17.2-YYYYMMDD-HHMM.zip \
    --version 17.2 \
    --os-patch-level 2026-12-05 \
    --os-sdk-level 37 \
    --datetime 1797700000 \
    --out pixelos/seventeen/API/updater/cpday11.json
"""
import argparse
import hashlib
import json
import os
import struct
import zipfile


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(4 * 1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def zip_data_offset(path: str, info: zipfile.ZipInfo) -> int:
    with open(path, "rb") as f:
        f.seek(info.header_offset)
        hdr = f.read(30)
        if hdr[:4] != b"PK\x03\x04":
            raise RuntimeError(f"Bad local file header for {info.filename}")
        fname_len, extra_len = struct.unpack_from("<HH", hdr, 26)
        return info.header_offset + 30 + fname_len + extra_len


def build_ota_property_files(zip_path: str) -> str:
    targets = [
        "payload_metadata.bin",
        "payload.bin",
        "payload_properties.txt",
        "care_map.pb",
        "compatibility.zip",
    ]
    entries = []
    with zipfile.ZipFile(zip_path, "r") as z:
        names = {i.filename: i for i in z.infolist()}
        for name in targets:
            if name not in names:
                continue
            info = names[name]
            off = zip_data_offset(zip_path, info)
            entries.append(f"{name}:{off}:{info.compress_size}")
    return ",".join(entries)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--zip", required=True, help="Path to signed OTA zip")
    p.add_argument("--url", required=True, help="HTTPS download URL")
    p.add_argument("--version", required=True, help="ROM version, e.g. 17.2")
    p.add_argument("--os-patch-level", required=True, help="Security patch date, e.g. 2026-12-05")
    p.add_argument("--os-sdk-level", type=int, required=True, help="SDK level, e.g. 37")
    p.add_argument("--datetime", type=int, required=True, help="ro.build.date.utc timestamp")
    p.add_argument("--out", required=True, help="Output JSON file path")
    p.add_argument("--append", action="store_true", help="Prepend to existing array instead of replacing")
    args = p.parse_args()

    if not args.url.startswith("https://"):
        raise SystemExit("ERROR: --url must use https://")

    size = os.path.getsize(args.zip)
    digest = sha256_file(args.zip)
    prop_files = build_ota_property_files(args.zip)

    entry = {
        "datetime": args.datetime,
        "version": args.version,
        "files": [
            {
                "filename": os.path.basename(args.zip),
                "os_patch_level": args.os_patch_level,
                "os_sdk_level": args.os_sdk_level,
                "ota_property_files": prop_files,
                "sha256": digest,
                "size": size,
                "url": args.url,
            }
        ],
    }

    data = []
    if args.append and os.path.exists(args.out):
        with open(args.out, "r", encoding="utf-8") as f:
            data = json.load(f)
    data.insert(0, entry)

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
        f.write("\n")
    print(f"Wrote {args.out}: {entry['files'][0]['filename']} ({size} bytes, sha256={digest[:16]}...)")


if __name__ == "__main__":
    main()
