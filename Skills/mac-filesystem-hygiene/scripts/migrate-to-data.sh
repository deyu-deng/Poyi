#!/usr/bin/env bash
# ~/Data/ migration helper
# Usage: bash migrate-to-data.sh "/Users/$USER/Bad Brand Folder" AppName
# Use when: moving a software-generated folder (cache, runtime state) into ~/Data/
# Side effect: prints contents/size BEFORE moving, so the user can see what they're migrating.
#
# NOTE: ~/Data/ is PascalCase with capital D (not ~/data/). This matches the
# user's house style and the mac-filesystem-hygiene skill.

set -euo pipefail

SOURCE="${1:?Usage: $0 <source-folder> <destination-name>}"
DEST_NAME="${2:?Usage: $0 <source-folder> <destination-name>}"

if [[ ! -e "$SOURCE" ]]; then
  echo "ERROR: source folder does not exist: $SOURCE" >&2
  exit 1
fi

echo "=== BEFORE MOVING ==="
echo "Source: $SOURCE"
echo "Size:   $(du -sh "$SOURCE" | cut -f1)"
echo "Files:  $(find "$SOURCE" -type f | wc -l)"
echo ""
echo "Top-level contents:"
ls -la "$SOURCE"
echo ""

mkdir -p ~/Data

DEST="$HOME/Data/$DEST_NAME"

echo "Moving to: $DEST"
mv "$SOURCE" "$DEST"

echo ""
echo "=== AFTER MOVING ==="
ls -la ~/Data/
echo ""
echo "Custom root dirs now:"
ls -la ~ | grep -E "^d" | grep -vE "Desktop|Documents|Downloads|Library|Movies|Music|Pictures|Public|\.Trash"
