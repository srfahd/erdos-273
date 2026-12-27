#!/bin/sh
# Use absolute paths to extracted, verified archives as described in README.md.
set -eu
: "${UPDATE:?}" "${BASE_DIR:?}" "${NOTE25:?}" "${PAT:?}"
here=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
cd "$scratch"
for package in 339-odd108-34 339-odd108 stage-payments
do
  unzip -q "$BASE_DIR"/*/"Erdos-273-$package-Sergio-Perez.zip"
done
for package in 339-odd-72 339-even-108-twelve masked-direct-4 selected-masks-5
do
  unzip -q "$UPDATE"/packages/*/"Erdos-273-$package-Sergio-Perez.zip"
done
for key in odd-72 even-108-twelve
do
  if [ "$key" = odd-72 ]; then profile=masked-direct-4; else profile=selected-masks-5; fi
  dir=Erdos-273-339-$key-Sergio-Perez
  python3 -B "$dir/audit_rows.py"
  python3 -B "$dir/replay_new.py" \
      Erdos-273-339-odd108-34-Sergio-Perez "Erdos-273-$profile-Sergio-Perez" \
      Erdos-273-stage-payments-Sergio-Perez Erdos-273-339-odd108-Sergio-Perez \
      "$PAT" "$NOTE25" "$@" >"$key-recheck.txt"
  cmp "$dir/expected.txt" "$key-recheck.txt"
  cmp "$here/$key-recheck.txt" "$key-recheck.txt"
  tail -n 1 "$key-recheck.txt"
done
