# Locating 198 using 330 in 101-023-0123

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements of the comparison at 330](../other023W/README.md#conditional-theorem). The word is `0100100`, the geometry `555T` and the orientation `101`. The classes of 150 and 210 lie with 30 and 42 in $R_0$ and $R_1$ modulo 6 respectively. The [witness sets](../liftR1/README.md#two-tests-on-the-same-grid) are $A=\lbrace0,2,3\rbrace$, $B=\lbrace0,1,2,3\rbrace$.

**The class of 198 lies in $R_1$ and has a private point.**

## Proof

Suppose 198 is absent or outside $R_1$, using a nominal address on the small parity when absent. In the [comparison at 330](../other023W/README.md#proof) impose transformed residue 4 modulo 6 at 330 and exclude 4 modulo 6 at 198. Keep 250 and 280 odd, and 420 in either large region. Take the quarter of 88 as first character and the following alternatives for 270.

* `1N` and `3N` use only its location in the two large regions, without a physical contribution at 5.
* `0L`, `0B` and `0C` are the [three alternatives relative to the third of 126](../initial023W/README.md#proof) when 88 lies on the half of 28. Add 200 to the nominal length in thousandths at 5 on ninth 0 of region 0, ninth 0 of region 1 or ninth 1 of region 1 respectively. The prices of 270 only use its region.

The [normalization of the quarters](../try023/README.md#proof) still applies. In every case add a mark at 11 in region 1 for 330. Use [the joint calculation](../halves02/README.md#one-pair-and-additional-marks) for the group of 70 and 210 and this further mark. The [cell evaluator](../left198T/check.py) is shared with another orientation. Its inputs here use the even half for 60 and no additional mark at 7 for 420. The label of 198 is not used in the physical counts.

All five margins are positive after downward rounding. This proves the placement. Deletion of a redundant class in $R_1$ would preserve $A$ and hence force $B$ full again by [the same argument as for 330](../other023W/README.md#proof). This proves the private point.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) for 489 regional tests per mode, 152 grouped. The least margin at scale $10^{-15}$ occurs at `3N` and equals 10917629527 in [both](fast.txt) [modes](signed.txt). The [audit](audit.py) checks [157,360 projected residues, 156 physical profiles and 184 rank profiles](audit.txt) together with 55,836 split prices and 1,034 averaged prices. Use [the same external files and evaluators](../initial023W/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -Bu audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
