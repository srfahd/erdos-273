# Locating 280 with simultaneous ninths of 270 and 378

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements of the comparison at 280](../even280T/README.md#conditional-theorem) and suppose 270 lies in the progression $R_1$ of 42. The word is `0100100`, the geometry is `555T`, the orientation is `111` and the witness sets are `023` and `0123`.

**The class at 280 agrees with 28 modulo 4 and differs from it modulo 7.** Its residue modulo 7 also differs from that of 42. If 280 shares the digit of 70 and 210 at 5, its residue modulo 7 differs from both of theirs.

## Proof

Use [odd 280](../even280T/README.md), [the half of 420 if it lies with 30](../half420T/README.md), [the placements of 250, 198 and 330](../right270T/README.md) and [the four further placements](../moreRightT/README.md). In the mixed prices use only parity for 112, 240 and 250 and only region 1 for 126, 198, 270, 330, 378 and 396.

Suppose 280 is in quarter $s=1$ or $3$, using transformed address $2s$ modulo 8. Both choices are invariant under interchanging quarters 0 and 2. Hence for each choice we may again use the nine pairs consisting of quarter $r=0,1,3$ of 88 and region and half $vh=00,10,11$ of 420. The tags record $r$, $vh$ and $s$ in that order.

Use [the physical comparison of the four further placements](../moreRightT/README.md#proof). Keep the omission of 150 on quarter 1 of region 0, the mark for 330 in region 1 and the normalization of 126 to third zero. On each physical fibre of region $z$ with binary eighth $q$ and ternary ninth $j$, let $i,p$ be the ninths of 270 and 378 in region 1. Before sorting take

```math
\begin{aligned}
1000a &=208+200[z=0]+40[q\text{ odd}]+200[q\bmod4=1]\\[1pt]
&\quad+200[z=0][q\text{ odd}]+40[z=0][q\bmod4\ne1]+200z[j=i],\\[1pt]
7b&=[q\text{ even}]+z(1+[3\mid j]+[j=p]),\\[1pt]
11c&=1+z+[q\bmod4=r],\\[1pt]
n&=\min(6-7b,1+z+[q\bmod4=s]+[z=v][q\bmod2=h]).
\end{aligned}
```

Mark in order 70, then 210 in region 1, then 280 and 420 where active, stopping after $n$ marks. Since $7b\le4$ the pair in region 1 always fits. When another mark is dropped its mixed price is still charged. Apply [the comparison with one pair and additional marks](../halves02/README.md#one-pair-and-additional-marks).

### Simultaneous ninths

Inside region 1, permute the two nonzero thirds and permute the three ninths inside each third. These operations preserve the support of 126. With $i$ in third zero we can put it at 0 and then take $p=0,1,3$. Otherwise put $i=1$ and take $p=0,1,2,4$. These seven choices account for every pair, including equality of the ninths and distinct ninths in the same third.

For each choice form the entire physical profile before [compression](../octQ0/README.md#tests-at-depth-four). The bands at 5 are independent of the choice because only 270 distinguishes the ninths there. Use the maximum high and pure coefficients and minimum credit separately over the seven choices. All 18 base floors are positive, excluding the two proposed quarters.

In the resulting quarter of 280 take a [second-test witness](../liftR1/README.md#two-tests-on-the-same-grid) in region 1. The labels 28, 42, 70, 210 and 280 are all active there. The cell of 280 must have a private point, so its column differs from the columns of 28 and 42. If 280 also lies in the row of 70 and 210, then its column must differ from both of theirs to keep the three cells distinct.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 1,898 regional tests including 413 grouped tests. The minimum floor in units of $10^{-15}$ occurs at `0-11-1`. It is 8252118450 in [fast](fast.txt) and 8252118451 in [signed](signed.txt) arithmetic. The [audit](audit.txt) checks the reduction of 81 pairs to seven, 566,496 projected residues, physical and rank profiles and the averaged and grouped prices.

Use [the external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
