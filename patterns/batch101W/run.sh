#!/bin/sh
set -eu
cd "$(dirname "$0")"
backend=${1:-cpu}
if [ "$#" -gt 0 ]; then shift; fi
EP273_EXPECTED="$(pwd)/screen.txt" sh ../batch111/run.sh "$backend" --input "$(pwd)/cuts.json" "$@"
