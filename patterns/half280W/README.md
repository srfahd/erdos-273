# Locating 280 in orientation 101

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates used to locate 270](../rightDistinctW/README.md#conditional-theorem). Thus the word is `0100100`, the geometry `555T` and the orientation `101`. The class of 150 lies in the progression $R_0$ of 30 modulo 6, the class of 210 in the progression $R_1$ of 42, and 70 and 210 have distinct digits modulo 5.

**The class of 280 agrees with 28 modulo 4.**

## Proof

By [the digit restriction](../end400W/README.md), 70 and 270 agree modulo 5. By [the location of 88](../match88W/README.md) and [the placement of 240](../narrow240W/README.md), the latter class lies in $R_0$ on the same quarter as 88. Use the coordinates $x=2t$ on the large parity with 40 on quarter 1 and 88 on quarter 3. Let $H$ be the half of 28, with $t$ even, and $K$ the other half. The [odd class at 280](../unionOdd/README.md) lies in one of these halves. Suppose it lies in $K$.

Normalize 112 to eighth 0 and 240 to eighth 3. This uses just the exchanges on $H$ and of the sibling eighths in quarter 3, always carrying descendants. The quarter of 280 stays odd. In the mixed price for 280 keep both $x\equiv2,6\bmod8$. Use the [placement `L309`](../support101W/README.md#the-seven-comparisons) and the [prices for the digit of 270 at 70](../match88W/README.md#prices), with the tag `039x9` for the eighths of 112 and 240 and no further restrictions on 336, 352 or 396. In particular 352 and 600 remain unrestricted. The quarter of 88 in the physical counts is 3 throughout.

In $R_0$ mark 240 at 5 on eighth 3. The length at 5 in thousandths is at most 888, so there is no clipping credit. Omit the event of 70 on ninth 0, where it is covered by 270. No price reduction is taken at 280. The resulting comparison has positive margin, excluding $K$.

## Verification

The [verifier](check.py) uses [one list](weights.gz) with 121 regional tests per mode. The margins in units of $10^{-15}$ are 48520694423 in [fast mode](fast.txt) and 48520694427 in [signed mode](signed.txt). The [audit](audit.py) checks [16 placements, 31,472 projections, 1,908 cells and 318 endpoints](audit.txt). The [literal integration](split.py) checks [7,755 prices](split.txt). Use [the same external files and evaluators](../batchDistinctV/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B split.py "$NOTE25" "$UPDATE" --signed | diff -u split.txt -
~~~
