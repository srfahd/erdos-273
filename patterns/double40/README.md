# The two lifts cannot both disappear on the quarter of 40

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements used to test 40](../spot40/README.md#conditional-theorem). Thus the word is `0100100`, the geometry is `555T`, and 150 and 210 lie in the progressions $R_0$ of 30 and $R_1$ of 42 modulo 6 respectively. Assume 40 and 100 agree modulo 4.

**On the quarter of 40, removing both 100 and 150 from the two large regions breaks the cover.** In particular, 100 and 150 cannot both agree with 40 modulo 5. If one agrees, the other has a private point on that quarter in the two regions taken together.

## Proof

Use [the transformed regions and orientation bits](../even210/README.md#physical-lengths), with 28 on the even quarters and [126 in third zero of region 1](../force126T/README.md). Write $s,h,p$ for the quarter of 40, the half of 60 and the half of 100. We have $s=p$ and the four cases `000`, `010`, `101`, `111`. No witness sets, extra parity assumptions or shared digits at 5 are required.

Suppose that the indicated removal leaves every point covered. In both large regions 100 now occupies just quarter $s+2$, and in region 0 the label 150 occupies the three quarters other than $s$. Retain 210 in all of region 1. On a physical fibre with region $z$, binary eighth $q$ and ternary ninth $j$, the individual lengths before marking satisfy

```math
\begin{aligned}
1000a &=200+200[z=0]+200[q\bmod4=s]+200[z=0][q\bmod2=h]\\[1pt]
&\quad+40[q\bmod4=s+2]+40[z=0][q\bmod4\ne s],\\[1pt]
7b&=[q\text{ even}]+z(1+[3\mid j]),\qquad 11c=1+z .
\end{aligned}
```

These count 10, 30, 40, 60 and the retained portions of 100 and 150 at 5, then 28, 42 and 126 at 7, and 22 and 66 at 11. Mark 70 on both regions and 210 on region 1. Use [the individual marks](../joint378/README.md#joint-bound) with $n=1+z$, no mark at 11 and [the binary and ternary sorts](../octQ0/README.md#tests-at-depth-four) on the resulting profiles.

For mixed prices leave the nominal address of 100 on its original half. If a binary test misses quarter $s+2$ put 100 last and charge zero. Otherwise use binary depth three for the shortened 100, with length clipped to the test width. Apply [the three-quarter calculation](../sixQuarters/README.md#three-quarters-in-a-mixed-test) to 150 in region 0. In particular at depth one, the compressed support of 100 lies entirely in binary ranks at least three. Inserting that support thus leaves the exact rank-one strip constant in each prefix before introducing 150. The varying discount there multiplies a cost independent of 150 since 5 divides 150. Averaging the two prices with 150 at depths one and two remains valid. The small regions are unchanged.

All four base floors are positive, a contradiction. Any removed trace agreeing at 5 with 40 was covered throughout by 40. If one agrees, a point lost by removing both must therefore be private to the other.

In `101` and `111` the two lifts are [distinct modulo 25](../close111/README.md#conditional-theorem), so the removed traces are disjoint. At least one of the two labels has a private point on the quarter of 40 even without any assumption of agreement. In `111`, 10, 30 and 60 occupy three distinct rows modulo 5, both lifts avoid those rows, and [40 uses a fourth row](../spot40/README.md#conditional-theorem). **At least one lift uses the fifth row.**

## Reproduction

The [verifier](check.py) uses [integer weights](weights.gz) on 588 tests. It needs no intersection credit. The minimum base floors in units of $10^{-15}$ occur at `111` and are 41455576925 in [fast](fast.txt) and 41455576926 in [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 125,888 projected residues, the physical counts, rank profiles and mixed support lengths, including 25 distinct averages by direct strip subdivision.

Use [the same external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
