# Locating 270 when 396 is on the half of 28

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates used to locate 420](../even396Q/README.md#conditional-theorem) with word `0100100`, geometry `555T`, orientation `111`, 150 with 30 and 210 with 42 modulo 6. Write $R_0,R_1$ for these progressions and $H$ for the half of 28. Suppose 396 is on $H$.

**The class at 270 lies in $R_1$.**

## Proof

Of the [eight normalized positions](../end0CQ/check.txt), the only ones with 396 on $H$ and 270 in $R_0$ are `3DL01010` and `3FL01010`. In both, 420 lies in $R_0$ on $H$ by [the preceding comparison](../even396Q/README.md). As there put 352 on sixteenth 3 in the transformed coordinate $x=2t$. This preserves eighth 0 of 112. By [the location of 336](../three336Q/README.md) its eighth $i$ is even. By interchanging the sibling eighths 2 and 6 with their descendants, take $i=0,2,4$. No quarter of 280 or eighth of 400 is prescribed.

Append `9i39` using [the previous four binary indices and comparison](../close02Q/README.md#physical-counts-and-prices). The 9s keep 280 on $H$ and 400 on the large parity. Use the same marks with the following positions.

* Use quarter 3 of 88 and sixteenth 3 of 352. Their conditions at 11 are distinct [by the quarter theorem](../third352DV/README.md). Count 352 in both progressions on $t\equiv3\bmod16$ and take $x\equiv6\bmod16$ in its price.
* Count 336 at 7 on its eighth of $R_1$ with the count capped at five. Take $x\equiv2i\bmod16$ in its price. Omit 336 and 352 from the [additional deductions](../all296DV/README.md).
* In $R_0$ count 180 on $H$ on two ninths of its third outside the ninth of 270. The representatives 3 and 6 preserve the row histogram since the other new marks depend only on $t$. Keep 240 free within $R_0$. Use 420 only as an extra event at 7 for the high and pure bounds on $H$ in $R_0$, retaining its mixed price there.

All six comparisons are positive. This excludes 270 in $R_0$ as required.

## Verification

The [verifier](check.py) reuses [one integer list](weights.gz) for all six comparisons, recomputing 1,080 regional tests per mode. It normalizes the base, intersection saving and individual deductions by the total regional weight, floors each in units of $10^{-15}$ and adds. The least resulting margin at `3DL010109239` is 608450414 in [fast mode](fast.txt) and 608450415 in [signed mode](signed.txt).

The [audit](audit.py) checks [512 binary placements, 18 ternary placements, 188,832 addresses and 13,392 cells](audit.txt) as well as the deductions. The [price review](review.py) checks [3,619 clipped prices](review.txt) by direct integration. From this directory use [the external inputs and evaluators](../even420V/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
