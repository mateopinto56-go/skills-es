#!/usr/bin/env bash
# Copy the skills into a destination folder. A copy that is already there stays as it is.
# With --update, a copy that is an earlier version without changes is replaced. An edited one never is.
set -euo pipefail
unset CDPATH  # with CDPATH set, "cd" prints the folder and DEST would hold it twice

usage() { echo "usage: bash install.sh [--update] <destination-folder>"; }
die() { usage >&2; exit 2; }
# A path to paste in a terminal. Not with %q: the bash 3.2 of macOS cuts the letters with an accent in two.
quoted() { local s=${1//\'/\'\\\'\'}; printf "'%s'" "$s"; }

update=""
case "${1:-}" in
  -h|--help) usage; echo "  --update  also replace the older copies that have no changes of yours"; exit 0 ;;
  --update) update=1; shift ;;
esac
[ $# -eq 1 ] || die
case "$1" in -*) die ;; esac
if [ -e "$1" ] && [ ! -d "$1" ]; then
  echo "install.sh: not a folder: $1" >&2
  exit 2
fi

# Is the copy $1/SKILL.md, of the skill $2, a version that was in this repository, without any change?
# (--path: git compares it with the line endings that it stores, for a clone that converts them.)
# Only the git history can tell. Without it (a ZIP, a shallow clone) the answer is no, and the copy is kept.
earlier_version() {
  local id
  [ -e .git ] && [ ! -L "$1" ] && [ ! -L "$1/SKILL.md" ] || return 1
  id=$(git hash-object --path "skills/$2/SKILL.md" --stdin < "$1/SKILL.md") && [ -n "$id" ] || return 1
  case "$(git log --full-history --format= --raw --no-abbrev -- "skills/$2/SKILL.md")" in
    *"$id"*) return 0 ;;
  esac
  return 1
}

DEST="$(mkdir -p -- "$1" && cd -- "$1" && pwd)"
cd "$(dirname "$0")"
mkdir -p "$DEST"
# Copy under another name first: a copy cut halfway must not look installed on the next run.
tmp=""
trap 'if [ -n "$tmp" ]; then echo "install.sh: unfinished copy, you can delete it: $tmp" >&2; fi' EXIT
older="" kept=""
for d in skills/*/; do
  n=$(basename "$d")
  if [ ! -e "$DEST/$n" ] && [ ! -L "$DEST/$n" ]; then
    tmp="$DEST/.$n.partial.$$"
    cp -R "$d" "$tmp"
    mv "$tmp" "$DEST/$n"
    tmp=""
    echo "installed: $n"
  elif [ ! -f "$DEST/$n/SKILL.md" ]; then
    echo "skip (exists, but has no SKILL.md): $n"
  elif cmp -s "skills/$n/SKILL.md" "$DEST/$n/SKILL.md"; then
    echo "up to date: $n"
  elif ! earlier_version "$DEST/$n" "$n"; then
    kept=1
    echo "kept (not the same as the new one): $n"
    printf '  compare: diff -u %s %s\n' "$(quoted "$DEST/$n/SKILL.md")" "$(quoted "$PWD/skills/$n/SKILL.md")"
  elif [ -z "$update" ]; then
    older=1
    echo "older version: $n"
  else
    # Only SKILL.md: a skill is that one file, and anything else in the folder belongs to the user.
    tmp="$DEST/.$n.partial.$$"
    cp "skills/$n/SKILL.md" "$tmp"
    mv -f "$tmp" "$DEST/$n/SKILL.md"
    tmp=""
    echo "updated: $n"
  fi
done
if [ -n "$older" ]; then printf '\nTo replace the ones marked "older version":\n  bash %s --update %s\n' "$(quoted "$0")" "$(quoted "$1")"; fi
if [ -n "$kept" ]; then
  printf '\nThe ones marked "kept" were not touched. To take the new one, move your folder out of\n%s and run this again.\n' "$DEST"
fi
