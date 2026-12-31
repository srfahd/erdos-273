#!/bin/sh
set -eu
here=$(cd "$(dirname "$0")" && pwd)
backend=${1:-host}
if [ "$#" -gt 0 ]; then shift; fi
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
lib="$tmp/rank.so"
case "$backend" in
    cuda)
        nvcc -O3 -std=c++17 -arch="${CUDA_ARCH:-sm_89}" -Xcompiler=-fPIC -shared "$here/table.cu" -o "$lib" ;;
    metal)
        xcrun clang++ -O3 -std=c++17 -fobjc-arc -dynamiclib "$here/metal.mm" \
            -framework Foundation -framework Metal -o "$lib" ;;
    host)
        "${CXX:-c++}" -std=c++17 -O3 -x c++ -fPIC -shared "$here/table.cu" -o "$lib" ;;
    *) echo "Use cuda, metal or host" >&2; exit 2 ;;
esac
"${PYTHON:-python3}" -Bu "$here/bench.py" "$lib" "$@"
