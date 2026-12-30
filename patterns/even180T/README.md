# Locating 180 when 270 lies in the progression of 42

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements excluding 180 in the second region](../right180T/README.md#conditional-theorem). In particular we are in `555T` with orientation `111`, witness sets `023` and `0123`, 150 with 30 in $R_0$ and 210 and 270 with 42 in $R_1$.

**180 lies in the progression of 30 modulo 6 and on the half of 28 modulo 4.** In particular its residue is determined modulo 12 relative to these two classes.

## Proof

By [the regional exclusion](../right180T/README.md) it suffices to rule out an even residue at 180. Suppose it is even. Use [the same mixed prices and prerequisites](../low180T/README.md#proof), giving 180 an odd transformed address and omitting its physical contribution. Keep 150 off quarter 1 of region 0 using the first grid test, with no other omission from the nominal supports.

### Binary choices

By [the restriction on 112](../right112T/README.md), it lies on the half of 28. Put it on eighth 0 by exchanging quarters 0 and 2 as needed and then exchanging their children as needed. Transport the other positions at the same time. The quarter $r$ of 88 now takes **all four values**. Use transformed addresses 0 modulo 16 and $2r$ modulo 8, respectively.

When $r\ne1$, split by the half $h$ of 396, using transformed address $2h$ modulo 4 in region 1. Only for $(r,h)=(3,1)$ prescribe also the eighth $v$ of [336 in region 1](../alsoRightT/README.md), using transformed address $2v$ modulo 16. The exchange of children in quarters 1, 2 and 3 remains free. Hence $v=0,1,2,3,4$ suffice, including both possibilities in the quarter of 112.

A tag records these digits in order, followed in two cases by a letter for the ternary positions.

### Ternary choices

Put the [common third of 126 and 378](../union126T/README.md) at zero in region 1. Denote the [common third of 198 and 396](../union198T/README.md) by $d$ and the ninths of 270 and 378 by $i,p$. Thus $3\mid p$. Up to permutations of the nonzero thirds and permutations inside each third the possible pairs $(i,p)$ are $(0,0),(0,3),(1,0)$. Transport $d$ by the same permutation. Keep only the region restriction for these ternary addresses in the mixed prices.

For `312` and `314` separate three cases before taking extrema.

| Suffix | Condition | Representatives $(d,i,p)$ |
|---|---|---|
| A | $d=0$ | $(0,0,0),(0,0,3),(0,1,0)$ |
| B | $d\ne0$ and $i\not\equiv d\pmod3$ | $(1,0,0),(1,0,3),(2,1,0)$ |
| C | $d\ne0$ and $i\equiv d\pmod3$ | $(1,1,0)$ |

For every other tag allow all three values of $d$ for each of the three representative pairs. In B, if $i$ is outside third zero and outside $d$, take the third of $i$ to be 1 and $d$ to be 2. This explains why two nonzero thirds cannot always be identified independently.

### Physical bounds

In region $z$ with binary eighth $q$ and ternary ninth $j$, start from the [physical counts with 270](../meet270T/README.md#proof) before any change for the digit of 270. Make no digit assumption here. Use
```math
\begin{aligned}
1000a &=208+200[z=0]+40[q\text{ odd}]+200[q\bmod4=1]\\[1pt]
&\quad+200[z=0][q\text{ odd}]+40[z=0][q\bmod4\ne1]+200z[j=i],\\[1pt]
B&=[q\text{ even}]+[q=0]+z(1+[3\mid j]),\\[1pt]
11c&=1+z+[q\bmod4=r].
\end{aligned}
```
If $h$ is prescribed, add $z[j\equiv d\pmod3]\cdot(1+[q\bmod2=h])$ to $11c$ for 198 and 396. If $v$ is prescribed, add $z([j=p]+[q=v])$ to $B$ for 378 and 336.

Take $7b=\min(4,B)$. Whenever the count exceeds four, use just four of the individual columns as compulsory inputs to the physical bound. Keep all labels in the mixed prices. This leaves room for both marks of 70 and 210 at 7 in region 1. Keep the mark of 330 at 11 there and the mark of 70 at 7 in region 0. Use the [joint comparison](../halves02/README.md#one-pair-and-additional-marks), grouping 70 and 210 whenever allowed. Within each case all representatives give the same bands at 5. Take maxima of the high and pure bounds and a minimum of the mixed credit separately in every test. All fifteen margins are positive, excluding an even 180.

## Verification

The [verifier](check.py) reads [integer weights](weights.gz) on 1,280 regional tests including 350 grouped tests. The smallest floor in units of $10^{-15}$ occurs in `30` and equals 1034269538 in [fast](fast.txt) and 1034269539 in [signed](signed.txt) arithmetic. The [audit](audit.txt) covers 20,736 placements after normalizing the third of 126, checks 472,080 projected residues and computes ranks and credits using the full lists of ternary positions in place of representatives. It checks the three-quarter averages and the grouped prices separately.

Use [the external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
