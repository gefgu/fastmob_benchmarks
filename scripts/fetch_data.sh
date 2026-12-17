#!/usr/bin/env bash
# Download the official datasets, verify their sha256 against scripts/data_manifest.json,
# and build every derived benchmark input (scripts/build_derived_data.py).
#
#   scripts/fetch_data.sh [--quick | --full] [--data-dir DIR] [--dry-run] [--yjmob PATH]
#
#   --quick        Brightkite only (SNAP download, ~60 MB): the sorted/unsorted Brightkite files.   (default)
#   --full         Brightkite + GeoLife (Microsoft Research, ~313 MB zip, ~25M-row derived files),
#                  the brightkite_users_* tiers, GeoLife sorted/unsorted/locid files, MoveTK inputs.
#   --data-dir DIR Where data lives (default: $FASTMOB_BENCH_DATA, else <repo>/data). Raw downloads go in DIR/raw/.
#   --dry-run      Print what would happen and HEAD the source URLs; download and write nothing.
#   --yjmob PATH   YJMob100K WGS84 parquet (manual download, scripts/convert_yjmob.py); copied to DIR/raw/ and tiered.
#
# Memory: building --full derived files needs RAM: the GeoLife shuffle holds the whole sorted CSV (~1.9 GB) plus
# index arrays (about 6 GB peak) and the sorted-tier build parses all PLT files into one frame (several GB).
# YJMob100K is a MANUAL download; convert it with scripts/convert_yjmob.py (see the manifest).
#
# Idempotent: a verified download is never fetched again and an existing file is never overwritten.
# A checksum mismatch, or a manifest entry without a checksum, aborts with a non-zero exit status.
# Needs: bash, curl, sha256sum (or shasum), python3 with pandas and numpy (override with PYTHON=...).
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
MANIFEST="$ROOT/scripts/data_manifest.json"
PY="${PYTHON:-python3}"
TIER=quick
DRY_RUN=0
YJMOB=""
DATA_DIR="${FASTMOB_BENCH_DATA:-$ROOT/data}"

usage() { sed -n '2,20p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//'; }
die() { echo "ERROR: $*" >&2; exit 1; }

while [ $# -gt 0 ]; do
  case "$1" in
    --quick) TIER=quick ;;
    --full) TIER=full ;;
    --dry-run) DRY_RUN=1 ;;
    --data-dir) [ $# -ge 2 ] || die "--data-dir needs a value"; DATA_DIR="$2"; shift ;;
    --data-dir=*) DATA_DIR="${1#*=}" ;;
    --yjmob) [ $# -ge 2 ] || die "--yjmob needs a value"; YJMOB="$2"; shift ;;
    --yjmob=*) YJMOB="${1#*=}" ;;
    -h|--help) usage; exit 0 ;;
    *) usage >&2; die "unknown argument: $1" ;;
  esac
  shift
done

case "$DATA_DIR" in /*) ;; *) DATA_DIR="$PWD/$DATA_DIR" ;; esac
RAW_DIR="$DATA_DIR/raw"
export FASTMOB_BENCH_DATA="$DATA_DIR"
export PYTHONUNBUFFERED=1

[ -f "$MANIFEST" ] || die "manifest not found: $MANIFEST"
command -v curl >/dev/null || die "curl is required"

manifest_get() { # <source name> <field>  (prints empty string for null/missing)
  "$PY" -c '
import json, sys
name, field = sys.argv[2], sys.argv[3]
for entry in json.load(open(sys.argv[1]))["sources"]:
    if entry["name"] == name:
        value = entry.get(field)
        print("" if value is None else value)
        break
else:
    sys.exit("no source named " + name)
' "$MANIFEST" "$1" "$2"
}

sha256_of() {
  if command -v sha256sum >/dev/null; then sha256sum "$1" | cut -d' ' -f1
  elif command -v shasum >/dev/null; then shasum -a 256 "$1" | cut -d' ' -f1
  else die "need sha256sum or shasum"; fi
}

fetch_source() { # <manifest source name>
  local name="$1" filename url expected size dest actual
  filename="$(manifest_get "$name" filename)"
  url="$(manifest_get "$name" url)"
  expected="$(manifest_get "$name" sha256)"
  size="$(manifest_get "$name" size_bytes)"
  dest="$RAW_DIR/$filename"
  [ -n "$expected" ] || die "manifest has no sha256 for '$name'; refusing to download an unverifiable file"

  if [ -e "$dest" ]; then
    actual="$(sha256_of "$dest")"
    [ "$actual" = "$expected" ] || die "$dest exists but its sha256 does not match the manifest
  expected $expected
  actual   $actual
Refusing to overwrite it. Move or delete the file yourself if you want it re-downloaded."
    echo "[ok] $name: $dest verified (sha256 $expected)"
    return 0
  fi

  if [ "$DRY_RUN" = 1 ]; then
    echo "[dry-run] $name: would download $url (${size} bytes) -> $dest and verify sha256 $expected"
    if status="$(curl -sIL --max-time 30 -o /dev/null -w '%{http_code} %{size_download}' "$url")"; then
      echo "[dry-run] $name: HEAD $url -> HTTP ${status%% *}"
    else
      echo "[dry-run] $name: HEAD $url failed" >&2
    fi
    return 0
  fi

  mkdir -p "$RAW_DIR"
  echo "[download] $name: $url"
  local progress=(-sS)
  if [ -t 2 ]; then progress=(--progress-bar); fi
  curl -fL "${progress[@]}" --retry 3 --retry-delay 5 -o "$dest.part" "$url" || { rm -f "$dest.part"; die "download failed for $url"; }
  actual="$(sha256_of "$dest.part")"
  if [ "$actual" != "$expected" ]; then
    rm -f "$dest.part"
    die "sha256 mismatch for $name ($url)
  expected $expected
  actual   $actual
The upstream file changed or the download is corrupt; nothing was written. Update scripts/data_manifest.json only after checking the new file."
  fi
  mv "$dest.part" "$dest"
  echo "[ok] $name: downloaded and verified -> $dest"
}

echo "data dir: $DATA_DIR  (tier: $TIER, dry-run: $DRY_RUN)"

fetch_source brightkite
if [ "$TIER" = full ]; then fetch_source geolife; fi

if [ "$TIER" = full ]; then
  for name in yjmob100k osm_beijing overture_maps; do
    echo "[manual] $name: $(manifest_get "$name" instructions)"
  done
  if [ -n "$YJMOB" ] && [ ! -f "$YJMOB" ] && [ "$DRY_RUN" != 1 ]; then die "--yjmob file not found: $YJMOB"; fi
fi

if [ -n "$YJMOB" ] && [ "$DRY_RUN" != 1 ]; then "$PY" "$ROOT/scripts/verify_yjmob.py" "$YJMOB"; fi

BUILD=("$PY" "$ROOT/scripts/build_derived_data.py" --tier "$TIER" --data-dir "$DATA_DIR")
if [ -n "$YJMOB" ]; then BUILD+=(--yjmob "$YJMOB"); fi

if [ "$DRY_RUN" = 1 ]; then
  echo "[dry-run] would run: ${BUILD[*]}"
  "$PY" "$ROOT/scripts/build_derived_data.py" --tier "$TIER" --data-dir "$DATA_DIR" --list | sed 's/^/[dry-run]   /'
  exit 0
fi

"${BUILD[@]}"
echo "done: derived files are in $DATA_DIR"
