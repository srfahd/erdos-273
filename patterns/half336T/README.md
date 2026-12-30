# The half of 336 in the progression of 42

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements yielding the location of 180](../even180T/README.md#conditional-theorem). Thus the geometry is `555T`, orientation `111`, witness sets `023` and `0123`, with 150 in the progression $R_0$ of 30 and both 210 and 270 in the progression $R_1$ of 42.

**The residue of 336 agrees with 28 and 112 modulo 4. Its digit at 7 differs from those of 28 and 42.**

## Proof

Use [336 in region 1 with a private point](../alsoRightT/README.md), [112 on the half of 28](../right112T/README.md) and [180 on that same half in region 0](../even180T/README.md). Suppose 336 lies on the opposite half. Exchange quarters 0 and 2 as necessary and then exchange their children to put 112 on eighth 0. Independently exchange children of the quarter containing 336 to put it on eighth $v=1$ or $3$. Transport all finer addresses by the same permutation. These operations preserve quarter 1 of 40 and both witness sets.

Use the [mixed placements of the comparison at 240](../right240T/README.md#proof) with the following changes. Prescribe only parity at 88 and 240, with even transformed address for each. Require residue zero modulo 16 at 112 and residue $2v$ modulo 16 at 336. Use the same physical counts, omitting 88 and 240 throughout the physical calculation. In particular retain the contribution of 180 on third zero of the half of 28 in region 0. Omit 150 in quarter 1 of region 0 using the first grid test and keep 70 throughout.

For a binary eighth $q$, ternary ninth $j$ and region $z$ let $p$ be the ninth of 378 in region 1. Count 112 and 336 on their own eighths, using
```math
7b=\min\big(4,[q\text{ even}]+[q=0]+z(1+[3\mid j]+[j=p]+[q=v])\big).
```
As in [the earlier count of 336](../even180T/README.md#physical-bounds), use at most four compulsory individual columns at 7 for the physical bounds and retain all the mixed prices. This leaves room for 70 and 210 in region 1. Mark 330 at 11 in that region and 70 at 7 in region 0. Use [the joint comparison](../halves02/README.md#one-pair-and-additional-marks), grouping 70 and 210 whenever allowed.

By [the common third of 126 and 378](../union126T/README.md), normalize this third to zero in region 1. For the ninths $(i,p)$ of 270 and 378 use the three representatives $(0,0),(0,3),(1,0)$ and take maxima for the high and pure bounds and a minimum for the mixed credit separately in every test. The bands of the discount at 5 are independent of these positions. Both margins are positive. This excludes the opposite half independently of the position of 240.

Finally both 28 and 42 are active throughout the binary and ternary support of 336 in its required half. Agreement modulo 7 with either would contradict its private point.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 241 regional tests including 49 grouped tests. The smallest floor in units of $10^{-15}$ occurs at eighth 1 and equals 30935223331 in [fast](fast.txt) and 30935223332 in [signed](signed.txt) arithmetic. The [audit](audit.txt) covers all 16 binary pairs and all 27 admissible pairs of ninths, checks 62,944 projected residues, and compares the physical profiles, ranks and grouped prices.

Use the [same external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
