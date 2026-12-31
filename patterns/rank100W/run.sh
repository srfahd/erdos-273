#!/bin/sh
set -eu
cd "$(dirname "$0")"
backend=$1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
py=$(command -v "${PYTHON:-python3}")
export PYTHON="$py"
"$py" -B compact.py cuts.json "$tmp/reduced"
cmp "$tmp/reduced/compact.json" compact.json
cmp "$tmp/reduced/groups.json" groups.json
sh ../rankScreen/run.sh "$backend" --input cuts.json --repeat 7 --save "$tmp/full.bin"
sh ../rankScreen/run.sh "$backend" --input compact.json --repeat 21 --save "$tmp/small.bin"
"$py" -Bu verify.py --raw "$tmp/full.bin" --compact "$tmp/small.bin" > "$tmp/result.txt"
diff -u verify.txt "$tmp/result.txt"
cat "$tmp/result.txt"
"$py" -B boxes.py --compact "$tmp/small.bin" --save "$tmp/boxes.json" > "$tmp/boxes.txt"
cmp "$tmp/boxes.json" boxes.json
diff -u boxes.txt "$tmp/boxes.txt"
cat "$tmp/boxes.txt"
"$py" -B four.py > "$tmp/four.txt"
diff -u four.txt "$tmp/four.txt"
cat "$tmp/four.txt"
