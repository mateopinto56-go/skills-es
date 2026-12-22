#!/usr/bin/env bash
# Copy the skills into a destination folder given as the only argument. Never overwrites.
set -euo pipefail
unset CDPATH  # with CDPATH set, "cd" prints the folder and DEST would hold it twice

usage() { echo "usage: bash install.sh <destination-folder>"; }
die() { usage >&2; exit 2; }

case "${1:-}" in
  -h|--help) usage; exit 0 ;;
esac
[ $# -eq 1 ] || die
case "$1" in -*) die ;; esac
if [ -e "$1" ] && [ ! -d "$1" ]; then
  echo "install.sh: not a folder: $1" >&2
  exit 2
fi

DEST="$(mkdir -p -- "$1" && cd -- "$1" && pwd)"
cd "$(dirname "$0")"
mkdir -p "$DEST"
for d in skills/*/; do
  n=$(basename "$d")
  if [ -e "$DEST/$n" ] || [ -L "$DEST/$n" ]; then echo "skip (exists): $n"; else cp -R "$d" "$DEST/$n"; echo "installed: $n"; fi
done
