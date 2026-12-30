# Locating 240 when 270 lies with 42

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements yielding the location of 180](../even180T/README.md#conditional-theorem). Thus the geometry is `555T`, orientation `111`, witness sets `023` and `0123`, with 150 in the progression $R_0$ of 30 and both 210 and 270 in the progression $R_1$ of 42.

**The class at 240 lies in quarter 3 of $R_0$. The residues of 180, 240 and 40 agree modulo 5 and those of 150 and 100 agree modulo 5.**

## Proof

Use [odd 240](../moreRightT/README.md) with its [private point](../spot240/README.md). It cannot be in the progression of 6. The [two omissions of 70](../omit240T/README.md) already give the conclusion if 240 lies in $R_0$. It suffices to exclude $R_1$.

Suppose 240 lies in $R_1$. Let $v$ be its binary eighth and $r$ the quarter of 88. Interchange children within its quarter and, for even $v$, exchange quarters 0 and 2 as necessary to put $v=0$. Otherwise take $v=1$ or $3$. Transport all the other addresses simultaneously. For $v=0$ use just parity at 88. For odd $v$ the exchange of quarters 0 and 2 is still free, so take $r=0,1,3$. These changes preserve quarter 1 of 40 and both witness sets.

Use [the same mixed positions as in the other region](../low240T/README.md#proof) with the following changes. Prescribe residue 4 modulo 6 and $2v$ modulo 16 at 240 in transformed coordinates. If $v$ is odd prescribe $2r$ modulo 8 at 88. The tag is $v$ followed by $r$ when prescribed. In particular use [180 with 30 on the half of 28](../even180T/README.md), [112](../right112T/README.md) and [280](../half280T/README.md) on that same half. Keep 70 on the entire odd parity. Omit 150 on quarter 1 of region 0 using the [first grid test](../liftR1/README.md#two-tests-on-the-same-grid).

Normalize the third of 180 to zero in region 0 and the [common third of 126 and 378](../union126T/README.md) to zero in region 1. On the [physical counts with 270](../meet270T/README.md#proof) before any change for its digit, add
```math
200[z=0][q\text{ even}][3\mid j]+200[z=1][q=v]
```
to $1000a$ for 180 and 240, respectively, where $q$ is the binary eighth and $j$ the ternary ninth in region $z$. Count 88 at 11 only for odd $v$. Make no adjustment of the singleton lengths for repeated digits. Mark 70 in both regions, adding 210 at 7 and 330 at 11 in region 1. Use [the joint comparison](../halves02/README.md#one-pair-and-additional-marks), grouping 70 and 210 when allowed and keeping [all four binary bands](../spot240/README.md#comparison) for the discount at 5.

Write $i,p$ for the ninths of 270 and 378 in region 1. Since $3\mid p$, the simultaneous representatives are $(0,0),(0,3),(1,0)$. These distinguish equal ninths, distinct ninths in the same third and different thirds. In each test take separate maxima of high and pure bounds and the minimum of the mixed credit over these representatives. All seven margins are positive. This excludes $R_1$ and proves the theorem.

## Verification

The [verifier](check.py) reads [integer weights](weights.gz) on 747 regional tests including 138 grouped tests. The smallest floor in units of $10^{-15}$ occurs in `10` and equals 25247438897 in [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) covers all 32 simultaneous binary placements of 240 and 88, all 27 admissible pairs of ninths, 220,304 projected residues, physical and rank profiles and the grouped prices.

Use [the same external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
