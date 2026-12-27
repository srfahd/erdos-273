#!/bin/sh
# From this directory. Use a fresh output directory.
set -eu
: "${NOTE25:?}" "${UPDATE:?}" "${1:?Provide an output directory}"
mkdir "$1"
dir=$(cd "$1" && pwd)
search() {
    tag=$1
    shift
    python3 -Bu search.py "$NOTE25" "$dir/$tag" "$UPDATE" "$@"
}
search all 0 1 0 3 6-22 6-10 6-66 3-x 10-6 10-3 6-30 6-3 10-34
for n in 28 40; do
    search "x$n-" 0 1 "$n" 4 3-x-01 3-x-00 6-22-01 6-30-01
    search "d$n-" 1 1 "$n" 5 3-x-0101 6-30-0101
done
search two 0 2 68 3 3-x 6-30 6-22 6-3 6-10 6-66 10-34 10-6 10-3
search twoend 1 2 68 4 3-x-010
python3 -B pack.py "$dir" "$dir"
