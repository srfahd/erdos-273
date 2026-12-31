#!/bin/sh
set -eu
cd "$(dirname "$0")"
backend=$1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
py=$(command -v "${PYTHON:-python3}")
export PYTHON="$py"
"$py" -B screen.py --prepare "$tmp/reduced"
sh ../rankScreen/run.sh "$backend" --input "$tmp/reduced/compact.json" --repeat 7 --save "$tmp/out.bin"
"$py" -Bu screen.py --check "$tmp/out.bin" > "$tmp/log"
diff -u results.txt "$tmp/log"
tail -4 "$tmp/log"
