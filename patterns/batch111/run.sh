#!/bin/sh
# Use a private temporary directory. No generated libraries in the checkout.
set -eu
cd "$(dirname "$0")"
backend=${1:-cpu}
if [ "$#" -gt 0 ]; then shift; fi
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
case "$backend" in
    cpu) ;;
    host)
        ${CXX:-c++} -std=c++17 -O3 -x c++ -DEVALUATE_SELFTEST cuda.cu -o "$tmp/test"
        ${CXX:-c++} -std=c++17 -O3 -x c++ -fPIC -shared cuda.cu -o "$tmp/libhost.so"
        set -- --library "$tmp/libhost.so" "$@" ;;
    metal)
        xcrun clang++ -O3 -std=c++17 -fobjc-arc -DEVALUATE_SELFTEST metal.mm \
            -framework Foundation -framework Metal -o "$tmp/test"
        xcrun clang++ -O3 -std=c++17 -fobjc-arc -dynamiclib metal.mm \
            -framework Foundation -framework Metal -o "$tmp/libmetal.dylib"
        set -- --library "$tmp/libmetal.dylib" "$@" ;;
    cuda)
        nvcc -O3 -std=c++17 -arch="${CUDA_ARCH:-sm_89}" -DEVALUATE_SELFTEST \
            cuda.cu -o "$tmp/test"
        nvcc -O3 -std=c++17 -arch="${CUDA_ARCH:-sm_89}" -Xcompiler=-fPIC -shared \
            cuda.cu -o "$tmp/libcuda273.so"
        set -- --library "$tmp/libcuda273.so" "$@" ;;
    *) echo "Use cpu, host, metal or cuda" >&2; exit 2 ;;
esac
if [ "$backend" != cpu ]; then "$tmp/test"; fi
"${PYTHON:-python3}" -B screen.py "$@" > "$tmp/results"
cat "$tmp/results"
diff -u "${EP273_EXPECTED:-check.txt}" "$tmp/results"
