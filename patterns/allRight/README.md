# A required half for 210 when the digits at five differ

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses for four witnessing quarters of 150](../allLeft/README.md#conditional-theorem). Thus the geometry is `555T`, orientation `101` or `111`, 150 lies in the progression $R_0$ of 30, 210 in the progression $R_1$ of 42 and the digits of 70 and 210 at 5 are distinct.

**Either $B$ contains both quarters of the half of 28, or $B$ has at least three elements.** Here $B$ denotes the set of [second-test witnesses](../sixQuarters/README.md#conditional-theorem). Consequently 28, 42, 70 and 210 have simultaneous private points on some fibre in $R_1$ on the half of 28. In particular 210 and 42 each differ from 28 modulo 7.

Indeed at least one of quarters 0 and 2 belongs to $B$ in either alternative, so [the second test](../liftR1/README.md#private-lifts-in-the-progression-of-42) supplies these private points. Coincidence with 28 at 7 would cover the corresponding cell of 210 or column of 42 there.

## Proof

Keep region 0 unchanged. Assume $B$ is contained in two quarters other than the pair 0 and 2. Interchanging those two even quarters when necessary, retain 210 on `01`, `03` or `13`. Use the failing choices of the second test to omit 210 in all remaining quarters of region 1. This covers all five possible pairs. A second-test witness is known to exist on at least two quarters by [the five-quarter theorem](../fiveQuarters/README.md#conditional-theorem).

Use [the same mixed prices and physical bounds](../unionMasks/README.md#physical-bounds) with two changes. Count 150 throughout region 0 at its original binary depth one. Count 210 in region 1 only in the two retained quarters. The latter occupy binary length $1/4$ on the full axis. In each test clip the width to its actual intersection with their union as in [the six-quarter comparison](../sixQuarters/README.md#three-quarters-in-a-mixed-test). No fractional rank averages occur with these two quarters. Use the union comparison exactly when the test lies entirely in the retained part of region 1. In all other tests use ordinary prices. The compulsory placements and ternary lengths are unchanged. The six positive comparisons exclude the five pairs in both orientations.

## Verification

The [verifier](check.py) uses 843 regional tests, 73 with union prices. The [audit](audit.txt) checks the addresses, the shortened lengths, the physical coefficients and the union bands. The minimum normalized floor is 873637210 in both [fast](fast.txt) and [signed](signed.txt) arithmetic, in units of $10^{-15}$ at `111-01`.

Use the [external inputs and price evaluators](../sixQuarters/README.md#verification) and run in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
