# Private points at 396 and 462 when 270 lies with 30

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements of the comparison at 112 and 280](../leftHalfV/README.md#conditional-theorem). Thus the geometry is `555T` with orientation `111`, 150 and 270 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42. The first witness set $A$ is proper.

**Both 396 and 462 occur in $R_1$ and each has a private point there.** Their residues differ from those of 22 and 66 modulo 11. The class at 462 differs from 42 modulo 7. If 396 agrees with 198 modulo 9, it differs from 198 modulo 11.

## Proof

Use [the placement of 198](../place198V/README.md) in region 1, the [placement of 600](../low600V/README.md) in either region and the [half restrictions](../leftHalfV/README.md) on 112 and 280. In transformed addresses impose residue 4 modulo 6 at 198, residues 0 or 4 modulo 6 at 600, and residue 0 modulo 4 at 112 and 280.

Take the same [fourteen cases and physical comparison](../leftHalfV/README.md#proof), keeping all other placements. The physical data are still those of [the comparison at 600](../low600V/README.md#physical-comparison) with suffix `89`. In particular 198, 396 and 462 contribute no extra physical count. There is no restriction on the half of 420 within either region.

For each case use a [single list](weights.gz) to test first 396 outside region 1 with 462 unrestricted and then 462 outside region 1 with 396 unrestricted. Each test excludes transformed residue 4 modulo 6 at the indicated label, with absence included by a nominal exterior address. As before, in the search the sum of fractions assigned to region 1 at these two labels can be bounded above by one for either failure. The [verifier](check.py) separately recomputes both restricted maxima. All 28 lower bounds are positive.

Deleting either class if redundant would leave region 0, and hence $A$, unchanged. The resulting cover would contradict its required placement. This proves privacy. Each modulus is divisible by 22 and 66, so agreement with either class modulo 11 would imply containment, since all the classes in question are odd and 66 lies in region 1. Similarly $42$ divides $462$ with both in region 1. Finally, $198=2\cdot9\cdot11$ divides $396$, giving the last assertion by containment.

## Verification

The 14 lists contain 1,183 regional tests, 295 grouped, each checked twice. In units of $10^{-15}$ the minimum normalized floor is 494,946,965 at `012-3-D` for both failures in [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 881,216 projected residues, physical profiles over all nine positions of 378, retained support lengths and grouped prefixes. It checks that both failures are tested with identical lists.

Use the [external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
