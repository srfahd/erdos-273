#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
"${PYTHON:-python3}" -B product.py "$tmp/input.json" > "$tmp/product.txt"
diff -u product.txt "$tmp/product.txt"
cat "$tmp/product.txt"
backend=${1:-cpu}
if [ "$#" -gt 0 ]; then shift; fi
EP273_EXPECTED="$(pwd)/screen.txt" sh ../batch111/run.sh "$backend" --input "$tmp/input.json" "$@"
