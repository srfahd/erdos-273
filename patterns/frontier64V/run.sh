#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
"${PYTHON:-python3}" -B product.py "$tmp/input.json" "$tmp/residual.txt" > "$tmp/product.txt"
diff -u product.txt "$tmp/product.txt"
diff -u residual.txt "$tmp/residual.txt"
cat "$tmp/product.txt"
"${PYTHON:-python3}" -B symmetry.py > "$tmp/symmetry.txt"
diff -u symmetry.txt "$tmp/symmetry.txt"
cat "$tmp/symmetry.txt"
backend=${1:-cpu}
if [ "$#" -gt 0 ]; then shift; fi
EP273_EXPECTED="$(pwd)/screen.txt" sh ../batch111/run.sh "$backend" --input "$tmp/input.json" "$@"
