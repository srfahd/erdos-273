# The half of 420 if it lies with 30 in orientation 111

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements of the comparison at 280](../even280T/README.md#conditional-theorem). Thus the geometry is `555T`, orientation `111`, 150 is in the progression $R_0$ of 30, 210 is in the progression $R_1$ of 42 and the two witness sets are `023` and `0123` respectively.

**If 420 lies in $R_0$, it lies on the half of 28.**

## Proof

Use [the placement of 420](../try023/README.md) and [the odd residue at 280](../even280T/README.md). Suppose 420 is in region 0 on the other half. This requires transformed residue 6 modulo 12. In the mixed prices now require even transformed parity at 280. Do not prescribe its quarter or impose any restriction at 270.

Retain [the physical comparison for 280](../even280T/README.md#proof) with $(v,h)=(0,1)$, testing each quarter $r=0,1,3$ of 88 after interchanging 0 and 2 as necessary. Keep the same counts with only the marks at 70, 210 and 420 where active. In particular 280 is retained in the mixed prices but contributes no additional mark. The three base floors are positive. This excludes every proposed placement.

## Verification

The [verifier](check.py) reads [integer weights](weights.gz) for 353 regional tests, including 81 grouped tests. The smallest base floor in units of $10^{-15}$ occurs at `0-01` and is 44216783488 in [fast](fast.txt) and 44216783489 in [signed](signed.txt) arithmetic. The [audit](audit.txt) checks projections, physical profiles, rank profiles, mixed supports and grouped prices.

Use [the same inputs and accelerators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
