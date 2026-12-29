# The digit of 70 at 7 throughout the twelve-pair family

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem). **The residue of 70 modulo 7 differs from those of both 28 and 42.** No restriction on 210, 126 or 150 is needed for this proof.

## Proof

The [point private to 70 in the progression of 42](../near0100/README.md) already excludes agreement with 42 at 7. Suppose 70 and 28 agree at 7. Use the [exact shortening to 140](../halve70/README.md#the-exact-replacement). The proof there excludes `555T` and `553T`. Use the same eight comparisons per geometry, with [the same compulsory lengths](../halve70/README.md#eight-comparisons-per-geometry), on the remaining 33 geometries.

The six auxiliary labels 108, 162, 486, 96, 192 and 256 define [the same partition](../loss0100/README.md#geometry) as before. The first three allow whole rows to be removed and the other three allow [column deletions in the small regions](../columns1100/README.md#simultaneous-rows-and-columns). All retained rows in each large region have their full binary width. Each physical profile depends on the binary coordinate alone. Thus the binary permutations fixing the orientations preserve the large diagrams, even if some ternary rows are missing.

More explicitly, when $d$ rows are removed from a large diagram, use the [deleted-row comparison](../other210L/README.md#deletions). At a given binary rank let the nine values over ternary ninths all equal $v$. The upper estimates for the outer high band and for the pure average then reduce to

```math
\frac{9\cdot6v-dv}{54-d}=v,\qquad
\frac{9\cdot9v-dv}{81-d}=v.
```

The corresponding constant lower bounds for the mixed discount are unchanged as well. The actual row counts enter the masses, the rank histograms and the prices. Use each geometry's own restrictions on the retained auxiliary moduli. No agreement or placement information from `0101100` enters these tests.

The [verifier](check.py) uses 255 local files and nine applications of weights from `555T`. These are `001` and `010` in `555D`, `001`, `010` and `100` in `553D`, and `001`, `010`, `100` and `110` in `551T`. All prices are recomputed. The [fast](fast.txt) and [signed](signed.txt) minimum normalized floors in units of $10^{-15}$ are 1047407434 and 1047407435, both in `35X` at `111`. All final floors are positive, giving a contradiction in every geometry.

The [audit](audit.txt) checks 8,330,560 projections and 1,091 distinct profiles on 2,046 nominal placements in this step. With [the preceding two placements](../halve70/audit.txt) this gives 280 comparisons, 23,905 regional tests and 5,091 local omissions of the shortened class per mode across all 35 geometries.

## Consequence for 280

In a [normalized cover](../move210/README.md#a-normalization-involving-280), if the private points of 70 occupy a single binary quarter, **280 must have a different residue modulo 7 from 28**. Indeed the exchange puts the projection of the old 280 at 70, preserving 28, the geometry and all frame assumptions. This is now valid in all 35 geometries.

## Verification

Use the [external inputs](../choice389/README.md#replay) and [ordinary price evaluators](../more198Z/README.md#replay). Use separate processes as the binary depth of the auxiliary label changes for these comparisons. The last argument gives the number of workers. Append `--minimum` for just the minimum of one mode.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" 2 | diff -u "$mode.txt" -
done
~~~
