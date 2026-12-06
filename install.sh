#!/usr/bin/env bash
# Copy the skills into a destination folder given as the only argument. Never overwrites.
set -euo pipefail
[ $# -eq 1 ] || { echo "usage: bash install.sh <destination-folder>" >&2; exit 2; }
DEST="$(mkdir -p "$1" && cd "$1" && pwd)"
cd "$(dirname "$0")"
mkdir -p "$DEST"
for d in skills/*/; do
  n=$(basename "$d")
  if [ -e "$DEST/$n" ]; then echo "skip (exists): $n"; else cp -R "$d" "$DEST/$n"; echo "installed: $n"; fi
done
