# A private point at 330 in 101-023-0123

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements of the comparison at 280](../next023W/README.md#conditional-theorem). Thus the word is `0100100`, the geometry `555T` and the orientation `101`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. The [witness sets](../liftR1/README.md#two-tests-on-the-same-grid) are $A=\lbrace0,2,3\rbrace$, $B=\lbrace0,1,2,3\rbrace$.

**The class of 330 lies in $R_1$ and has a private point.**

## Proof

Use [odd 280](../next023W/README.md) together with the other placements in that proof. Suppose 330 is absent or lies outside $R_1$, using a nominal address on the small parity when absent. In the mixed prices take all transformed residues other than 4 modulo 6 for 330. Keep both large regions available to 270 and 420 and restrict 250 and 280 to odd residues in the original coordinates.

In the physical calculation use exactly the [lengths and marks of the parity test at 280](../next023W/README.md#proof). No mark for 420 or 330 is needed. There is no restriction at 198. The quarter of 88 can again be taken to be 0, 1 or 3. Use the same support for 150, the same grouped pair in region 1 and the [average for whole-region tests](../sixQuarters/README.md#three-quarters-in-a-mixed-test) in region 0. All three margins are positive. This proves the placement.

If 330 had no private point, delete it. Since the deleted class lies in $R_1$, the test in $R_0$ is unchanged, so $A$ is still missing quarter 1. By [the full-set theorem](../oneFull/README.md#conditional-theorem), $B$ is full in the resulting cover as well. This contradicts the proved placement.

## Verification

The [verifier](check.py) reads [integer weights](weights.gz) for 404 regional tests per mode, 106 grouped. The smallest floor at scale $10^{-15}$ occurs at `O3303` and equals 18736433812 in [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.py) checks [94,416 projected residues, 109 physical profiles and 135 rank profiles](audit.txt) together with 47,564 split prices. Among the 4,136 prices in the eight distinct averages, one is rounded up by one unit. Use [the same external files and evaluators](../initial023W/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -Bu audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
