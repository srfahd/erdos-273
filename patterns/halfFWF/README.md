# Locating the half of 420 when 70 and 100 use the digit of 150

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the fifth digit theorem](../spare100W/README.md#conditional-theorem). Thus the geometry is `555T` in word `0100100`, orientation `101`. The class of 150 lies in the progression $R_0$ of 30 modulo 6 and 210 lies in the progression $R_1$ of 42. The first witness set $A$ is proper. Suppose 70, 100, 150 and 210 agree modulo 5, the [row FWF](../choices101W/README.md#six-surviving-triples).

**The residues of 420 and 28 agree modulo 4.** This restriction applies in both possible regions of 420.

## Representatives

By [the placement of 270](../proper100W/README.md), [the six placements](../more100W/README.md), [the position of 198](../place100W/README.md) and [the fifth digit theorem](../spare100W/README.md), the classes of 198, 330, 336 and 378 lie in region 1, the classes of 250 and 280 are odd, and 240 and 420 lie in the two large regions. The class of 270 lies in region 0 and uses the digit outside those of 10, 30, 60 and 150. The digit of 40 is that of 60.

Write $x=2t$ on the large parity and $x\equiv z+3j\bmod27$ in region $R_z$. Suppose 420 is on the half of 100, with odd $t$. Use tags $qhvyuis$.

* Use [the seven quarter pairs](../proper100W/README.md#cases) $(q,s)$ for the quarter of 88 and omission of 150 respectively. These are $(0,0),(1,0),(2,0),(3,0),(0,3),(1,3),(3,3)$. Set 126 in third 0 of region 1 and 270 in ninth 0 of region 0. By [the ternary permutations](../place100W/README.md#representatives), the ninth $h$ of 378 and third $y$ of 198 can be $(0,0),(0,1),(1,0),(1,1),(1,2)$.
* The region $v$ of 420 can be 0 or 1. Its transformed residue is $6+4v$ modulo 12. This gives 70 possibilities for the five characters $qhvys$.
* For $qhvys$ among `30010`, `30110`, `31120`, `00110`, `01120`, `30013` and `31023`, give 280 its quarter $u$ of $t$. Use all four choices. Otherwise set $u=9$ and leave the quarter free.
* Only in the first four of these seven cases with $u=0$, give 336 its eighth $i$ of $t$. Use all eight choices. Otherwise set $i=9$ and leave the eighth free.

The binary permutations for $(q,s)$ transport both finer positions. The prices keep each quarter or eighth when specified, requiring transformed residue $2u$ modulo 8 at 280 and $2i$ modulo 16 at 336 respectively. There are $70+7\cdot3+4\cdot7=119$ comparisons.

## Physical counts and prices

Retain [the physical placements at 198](../place100W/README.md#physical-counts) with [the support of 150 on three quarters](../proper100W/README.md#physical-counts-and-prices). A [first witness occurs on quarter 1](../proper100W/README.md#cases). There both 100 and 150 are active, so [the private column argument](../liftR1/README.md#private-columns-in-the-progression-of-30) distinguishes their two lifts modulo 25. Thus 150 excludes one lift of the digit of 70 in every retained quarter of region 0. The lift of 100 gives an additional exclusion wherever active on those quarters. In region 1 only 100 contributes an excluded lift. Take no such exclusion on the omitted quarter of region 0 since there the local replacements can change the digits of 70 and 100.

With $D=[z=0][t\bmod4\ne s]$, the lengths before marking at 5, 7 and 11 are $a/1000,b/7,c/11$ and the number of excluded lifts is $k$, where

```math
\begin{aligned}
a&=208+200[z=0]+40[t\text{ odd}]+200[t\bmod4=1]\\[2pt]
 &\quad+200[z=0][t\text{ even}]+40D+200[z=0][j=0],\\[2pt]
b&=\min\{4,[t\text{ even}]+z(1+[3\mid j]+[j=h]+[t\bmod8=i])\},\\[2pt]
c&=1+[t\bmod4=q]+z(1+[j\bmod3=y]),\\[2pt]
k&=D+(D+z)[t\text{ odd}].
\end{aligned}
```

If the sum at 7 reaches five, omit 336 only from the compulsory count. Keep it in the mixed prices. Use [the shortened first event](../share100T/README.md#shortening-the-first-event) at 70, grouped with 210 in region 1. Mark 330 in region 1. At 7 mark 420 when $z=v$ and $t$ is odd. **Only when 420 is inactive**, mark 280 if $t\bmod4=u$. Thus there is at most one extra mark, even on overlapping supports. Both have the same low type 35, so the [extra mark comparison](../cut100W/README.md#the-first-interval-and-the-extra-marks) applies in each physical cell. The full list still pays for each label in the mixed comparison. Only the identity of the individual mark on that cell matters in choosing the second suppression. It need not agree across cells. This also covers a locally replaced quarter, where no digit agreement is needed for either mark.

When $b=4$ and both the group of 70 and 210 and the extra mark occur, omit the increment of the extra mark for the high and pure terms and retain it in the mixed credit. All margins are positive. The assumed half of 420 is therefore impossible.

## Verification

The [verifier](check.py) reuses the lists of [the fifth digit calculation](../spare100W/README.md#verification), indexed by $qh\mathrm{F}ys$, with the physical terms and address maxima recomputed here. There are 17,489 regional tests per arithmetic mode with multiplicity. The least margin at `0112090` is 406,079,955 units of $10^{-15}$ in [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 62,208 nominal placements, 3,745,168 projections and 272,988 physical cells with multiplicity. It represents the two distinct lifts by second digits zero and one. The [price review](review.txt) integrates the strips of 150 before averaging.

Use the same external files and compiled evaluators as in [the shared event calculation](../pair100W/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed --jobs 2 | diff -u review.txt -
~~~

Omit `--jobs 2` to check the prices in a single process.
