# Six odd classes with a witnessing quarter in each half

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements of the full-set theorem](../oneFull/README.md#conditional-theorem) with word `0100100`, geometry `555T`, orientation `101` or `111`, 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42. Suppose the first set $A$ of [witnessing quarters](../liftR1/README.md#two-tests-on-the-same-grid) consists of one quarter from each half, and $B$ contains all four quarters.

**The classes at 112, 240, 280, 336, 420 and 462 occur and are odd. Each of 240, 336, 420 and 462 belongs to $R_0$ or $R_1$.**

## Proof

Use [the placement of 126](../force126T/README.md) and [the agreement of 70 and 210 modulo 5](../allLeft/README.md). As in [the placement tests for the same witness sets](../placeCross/README.md#proof), interchange quarters 0 and 2, transporting the finer addresses with them, to put $A$ at `01` or `03`. This preserves $B$, the quarter of 40 and the halves of 28, 60 and 100.

Test the six moduli separately in the two orientations and two representatives, giving 24 comparisons. Each tag gives these choices in the order orientation, $A$, modulus. Suppose the tested class is absent or even, taking an even nominal address if absent. This imposes odd parity in transformed coordinates. If an odd class lies in the progression of 6, it can first be deleted without changing either witness set.

Apply the failing first grid test to omit 150 on the two quarters outside $A$. In the mixed prices in region 0 its support has width $1/4$ on the whole binary axis, hence depth two. In either half test the intersection has width $1/8$, giving depth three. In a quarter or eighth test either it fills the test, in which case depth two suffices after clipping, or the test misses it and its charge is zero. Keep region 1 unchanged. Mark 70 at 7 and also 210 in region 1, grouping them there when $2\gamma_7/7\le1$.

Use an indicator $s=1$ for 112 in `101` and 462 in `111`, and zero otherwise. For $s=1$ apply [the locations of 250, 330 and 378](../placeCross/README.md). Keep 250 odd and 330 and 378 in region 1. Put 126 in third zero of region 1 and 378, when specified, in ninth $k$. With $h$ the middle orientation bit, region $z$, binary eighth $q$ and ternary ninth $j$, the compulsory lengths before marking are

```math
\begin{aligned}
1000a &=200+8s+200[z=0]+40[q\text{ odd}]+200[q\bmod4=1]\\[1pt]
&\qquad+200[z=0][q\bmod2=h]+40[z=0][q\bmod4\in A],\\[1pt]
7b&=[q\text{ even}]+z(1+[3\mid j]+s[j=k]),\qquad 11c=1+z .
\end{aligned}
```

When $s=1$ mark 330 at 11 in region 1. Distinguish $k=0,1$ according as the ninth of 378 lies in the third of 126 or outside it. All ninths in each category are equivalent since only 126 distinguishes thirds among the remaining physical labels. Use [the physical comparison](../halves02/README.md#one-pair-and-additional-marks) with $n=1+z$ and [binary and ternary compression](../octQ0/README.md#tests-at-depth-four). Take the largest high and pure upper coefficients and the smallest mixed credit separately over $k$. All margins are positive.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) and 3,461 tests, including 1,095 grouped tests. No mixed credit is needed. The smallest floor in units of $10^{-15}$ occurs at `111-01-336` and is 3578927487 in [both](fast.txt) [modes](signed.txt). The [audit](audit.txt) checks 755,328 projected residues, 227 physical profiles and 1,044 rank profiles. It checks all nine possible positions of 378 when used.

Use the [inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
