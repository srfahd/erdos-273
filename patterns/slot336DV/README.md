# Excluding 3F by the eighth of 336 when 112 is even

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates in the restoration theorem](../restore112DV/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose 112 has even residue.

**If 270 lies in $R_0$ on the common digit modulo 5 of 100 and 150, then 88 lies on the half of 28.**

## Proof

Use [the eight tags remaining after restoration](../restore112DV/README.md#three-comparisons). In case F, where 270 has the stated position, they give `0FL9` or `3FL9`. In the first of these the quarter of 88 is 0, on the half of 28. We exclude `3FL9`.

On the transformed large parity write $x=2t$. By [the location of 336](../even112DV/README.md#six-simultaneous-requirements) the class of 336 has transformed residue 4 modulo 12. Its eighth $r=t\bmod8$ is therefore 0, 2, 4 or 6. Append this eighth to the tag and impose the two conditions

```math
x\equiv4\pmod6,\qquad x\equiv2r\pmod{16}
```

in the price of 336. These give the full projected address modulo $\gcd(144,336)=48$.

Keep the S comparison of `3FL9`. Since $336=16\cdot3\cdot7$, on its eighth in $R_1$ increase the individual count at 7 by one. The new count is

```math
b=1+[t\equiv0\bmod2]+[j\equiv0\bmod3]+[t\equiv r\bmod8],
```

where $x\equiv1+3j\bmod27$. This counts 42, 28, 126 and 336. The count is at most four, so both marks of 70 and 210 fit in the [same high and pure bounds](../markRightFV/README.md#additional-marks-at-7-and-11), with the same rectangle from 462. Keep the full mixed price of 336. All individual lengths at 5, credits, clipped prefixes and mixed price orders stay unchanged. All four margins are positive.

## Verification

The [verifier](check.py) uses the [restoration list](../restore112DV/weights.gz) in all four comparisons, with 488 regional tests per mode. The least margin divided by total test weight, rounding down the base and credit separately in units of $10^{-15}$, is 16303299 in [fast mode](fast.txt) and 16303300 in [signed mode](signed.txt).

The [audit](audit.py) checks [125,888 projected addresses and 13,320 physical cells](audit.txt) as well as equality of the old and new mixed price requests. The [direct integration](review.py) checks [14,476 clipped prices](review.txt) with multiplicity.

Reproduce [the restoration comparison](../restore112DV/README.md#verification) first. Use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
