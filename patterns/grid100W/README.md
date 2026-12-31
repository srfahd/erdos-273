# Screening all 35 relative placements of UWU and FWF

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Reproduction on a GPU

Run one of these commands from the repository root with Python 3.10 or later, NumPy and the [compiler for the selected backend](../rankScreen/README.md#reproduction).

~~~sh
sh patterns/grid100W/run.sh cuda
sh patterns/grid100W/run.sh metal
sh patterns/grid100W/run.sh host
~~~

The [launcher](run.sh) uses the attached hardware and a temporary directory. The first command targets an RTX 4090 by default and requires a working driver and `nvcc`. The [Metal tests](metal.txt) and the [non-device C++ build](host.txt) ran on an M2 Max. The NVIDIA device test remains pending.

## Experiment

Start from [the two pilot experiments](../rank100W/README.md#experimental-scope). They assume [a proper first witness set and the shared digit of 100](../spare100W/README.md#conditional-theorem). Extend the same rules to the [seven pairs](../proper100W/README.md#cases) of quarter $q$ of 88 and omitted quarter $s$ and the [five pairs](../place100W/README.md#representatives) of ninth $h$ of 378 and third $y$ of 198. Thus each triple has 35 placements. In a tag $qhdys$ without spaces, the internal letter $d$ is G for UWU and U for FWF. The [orbit check](audit.py) recovers the 70 tags from 1,944 nominal placements and [verifies 20,160 physical cells](audit.txt).

The [exporter](export.py) projects the same eight moduli as the pilots. It recomputes gains and bases with four earlier lists for the corresponding positions. They are the lists at $qh\mathrm{F}ys$ in [spare100W](../spare100W/README.md), $qh\mathrm{X}9s$ in [place100W](../place100W/README.md), and $q\mathrm{A}s$ and $qhs$ in [more100W](../more100W/README.md). For $s=0$ we also use the two [pilot lists](../rank100W/weights.gz). These two lists were prepared for omission of quarter 0, so we leave them out for $s=3$. The omitted quarter receives no shortening of 70 in region 0.

## Results and exact validation

| Triple | Original tuples | Representatives | Undecided representatives | Undecided original tuples | Tables with no undecided tuple |
|---|---:|---:|---:|---:|---:|
| UWU | 2,642,411,520 | 3,715,992 | 1,738,885 | 9,649,216 | 16 |
| FWF | 2,642,411,520 | 14,925,636 | 5,955,092 | 44,903,016 | 1 |
| Total | 5,284,823,040 | 18,641,628 | 7,693,977 | 54,552,232 | 17 |

The [driver](screen.py) applies the [individual tests and grouping](../rank100W/README.md#reduction-before-screening) before launching the GPU. This also avoids the single-dispatch limit on the number of output bytes. The 17 tables that disappear have a strictly positive base. The other 53 run in one dispatch. Two runs of seven repetitions on the reduced inputs gave median screening times of 10.821 and 11.781 ms for Metal and 72.420 and 73.346 ms for CPU bitsets. These figures include GPU rank preparation and transfers. They exclude the construction of the inequalities, grouping, compilation, file I/O and verification.

The [detailed output](results.txt) gives the best base and all four counts for each tag. We check the first matching row of every original tuple with integer bitsets in both the [fast](fast.gz) and [signed](signed.gz) tables. For the grouped signed tables, every GPU byte is checked against bitsets and direct sums. The verifier then expands the undecided decisions, inserting false for the removed coordinates, and compares every expanded bit with the original bitsets.

**This experiment tests a particular family of inequalities.** Counts refer to projected addresses with multiplicities. They do not give a percentage of the covering problem solved. The verification of the screen concerns the supplied integer tables. Mathematical deductions from the underlying hypotheses require separate proofs.

## Rebuilding the inputs

From this directory use the [external inputs and compiled evaluators](../same60W/README.md#verification).

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -B export.py "$NOTE25" "$UPDATE" "--$mode" > "$mode.json"
    gzip -dc "$mode.gz" | diff -u "$mode.json" -
done
~~~

For a reusable binary output, use new paths and the following commands. The first keeps `groups.json` alongside the compact table so that original addresses can be recovered. Use `metal` in place of `cuda` on a Mac.

~~~sh
python3 -B screen.py --prepare reduced
sh ../rankScreen/run.sh cuda --input reduced/compact.json --repeat 7 --save reduced/out.bin
python3 -B screen.py --check reduced/out.bin | diff -u results.txt -
~~~
