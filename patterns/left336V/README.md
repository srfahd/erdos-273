# Half restrictions at 336 and 600 when 270 lies with 30

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements of the comparison at 396 and 462](../leftPairV/README.md#conditional-theorem). Thus the geometry is `555T` with orientation `111`, 150 and 270 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42. The first witness set $A$ is proper.

**336 agrees with 28 modulo 4. If 600 is in $R_1$, it agrees with 100 modulo 4 and differs from 100 modulo 25.**

## Proof

Use the [fourteen cases of the previous comparison](../leftPairV/README.md#proof) with 396 and 462 now in region 1. Keep all other restrictions, including the region of 198, the halves of 112 and 280, and [the location of 600](../low600V/README.md) in one of the two regions. Also apply [the half restriction on 420](../cross420V/README.md), so its transformed residue modulo 12 is one of 0, 4 and 10.

The [physical comparison](../low600V/README.md#physical-comparison) is unchanged, with the suffix `89` throughout. There are no physical marks or lengths from 336 or 600. For each case use a [single list](weights.gz) against the following two restrictions separately.

| Field | Restriction in transformed addresses | Other label |
|---|---|---|
|336|6 or 10 modulo 12|600 in either region|
|600|4 modulo 12|336 in either region|

By [the placement of 336](../place336V/README.md), 336 is in one of the regions. Thus the first field tests every position of 336 on the half opposite to 28. The second tests 600 in region 1 on the half of 28. In the search one may require that the fractions assigned to these two forbidden sets sum to at least one, since this holds in every assignment violating either conclusion. The [verifier](check.py) recomputes all weighted price maxima separately for each restriction.

All 28 lower bounds are positive. Therefore 336 lies on the half of 28. In region 1 the only remaining half for 600 is that of 100. In that case equality modulo 25 would imply containment of 600 in 100, since $100=4\cdot25$ divides $600$. This would contradict [the private point at 600](../locate270T/quarter.md#consequences-for-additional-moduli).

## Verification

The 14 lists contain 1,255 regional tests, 240 grouped, each checked twice. In units of $10^{-15}$ the minimum normalized floor is 1,582,944,035 in [fast](fast.txt) and 1,582,944,036 in [signed](signed.txt) arithmetic, at `013-3-F` for both failures. The [audit](audit.txt) checks 881,216 projected residues, physical profiles over all nine positions of 378, retained support lengths and grouped prefixes. It checks that both failures are tested with identical lists.

Use the [external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
