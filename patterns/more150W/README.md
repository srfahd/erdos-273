# Locating 112, 240 and 396 after cutting 70

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the same hypotheses as for the cut of 70](../ninth150W/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `101`, take 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. Suppose 40 and 150 agree modulo 5.

**The classes at 112 and 240 have odd residues and 396 lies in $R_1$. All three have private points.**

## Proof

Use [the preceding placements and comparisons](../ninth150W/README.md#removing-a-covered-part). The first character of each tag gives the normalized quarter $q=0,1,3$ of 88. The next three characters specify the independent test. For 112 or 240 allow that class on the small parity and for 396 allow every location outside region 1. This includes absence via a nominal address. In all but the last two comparisons keep the prices and physical counts of the preceding proof, without restricting 336 or 378.

For `33960` and `33961` we have $q=3$ and are testing 396 outside region 1. Apply the result of that proof. With 40 on quarter 1 and 88 on quarter 3, permute the two even quarters and their respective pairs of eighths to take 336 on eighth zero of $t$ in region 1. In transformed coordinates this is $x\equiv16\bmod48$. With 126 on third zero in region 1 we can permute the two other thirds and all ninths within a third. The ninth $k$ of 378 therefore has representatives 0 and 1, given by the last character. Transport all descendants. The ninth of 270 in region 0 is unchanged. No third for 198 has been fixed.

In these two comparisons retain the address of 336 and the region of 378 in the mixed prices. In region 1 replace the individual count at 7 for the physical bounds and their credit by

```math
\min\left(4,\ [t\text{ even}]+1+[3\mid j]+[t\bmod8=0]+[j=k]\right).
```

If five contributions coincide on a fibre, keep only four as compulsory singleton contributions. This uses a lower bound on their count in the [joint calculation](../halves02/README.md#one-pair-and-additional-marks), leaving room for the grouped pair and retaining the full mixed price list. The [cut of 70 and interpolation](../ninth150W/README.md#mixed-prices-in-region-0) in region 0 are unchanged.

All margins are positive. Removing a redundant class among these three preserves the hypotheses and would contradict its placement.

## Verification

The [verifier](check.py) uses [nine lists](weights.gz) for ten comparisons and 1,025 regional tests per mode, 298 grouped. The least margin at `33961` equals 14359605308 units of $10^{-15}$ in [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.py) checks [11,664 nominal placements, 314,720 projections and 26,154 physical cells](audit.txt) with multiplicity. The [price review](review.py) checks [276,078 prices](review.txt) by direct integration. Use [the same external files and evaluators](../same60W/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
