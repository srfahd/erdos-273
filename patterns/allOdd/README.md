# Four further odd classes for any two sets of three witnessing quarters

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem), the word `0100100`, [geometry `555T`](../loss0100/README.md#geometry) and orientation `101` or `111`. Suppose 150 lies in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. Let $A,B$ be the [sets of witnessing quarters](../sixQuarters/README.md#conditional-theorem), each of size three.

**The classes at 112, 240, 336 and 462 occur and are odd.** Each of 240, 336 and 462 lies in $R_0$ or $R_1$.

## Proof

When both sets are `012` the result is [already proved](../powerOdd/README.md#conditional-theorem). For the remaining pairs use [the placement of 378](../all378/README.md#conditional-theorem), [the four odd classes](../allPair/README.md#conditional-theorem) and [the placements of 198, 330 and 396](../allThree/README.md#conditional-theorem). In the [transformed regions](../routes389/README.md#proof) impose even parity on 250 and 280, residue 0 or 4 modulo 6 on 270 and 420 and residue 4 modulo 6 on each of 126, 198, 330, 378 and 396. For each of 112, 240, 336 and 462 in turn suppose that it is absent or even. Assign that label an odd transformed address, nominally if absent. Leave the other three unrestricted.

Retain 150 in the quarters of $A$ and 210 in the quarters of $B$ with the [local replacements](../sixQuarters/README.md#three-quarters-in-a-mixed-test) on the other fibres. Normalize the third of 126 in $R_1$ to zero. Write $q$ for the binary eighth, $j$ for the ternary ninth, $h$ for the middle orientation bit and $z=0,1$ for the region. Use the [same individual lengths](../powerOdd/README.md#proof) with the appropriate mask. Before the marks these are

```math
\begin{aligned}
1000a &=208+200[z=0]+40[q\text{ odd}]+200[q\bmod4=1]\\[1pt]
&\quad+200[z=0][q\bmod2=h]+40[z=0][q\bmod4\in A],\\[1pt]
7b&=[q\text{ even}]+z(1+[3\mid j]),\qquad 11c=1+z .
\end{aligned}
```

Apply the [three-event comparison](../six/events.md) with $g=1$ throughout. Mark 70 first at 7, then 210 on its retained support, and 330 at 11 in region 1. Thus $p=z[q\bmod4\in B]$ and $r=z$. Use ordinary prices, with no restriction on the digits at 5. All low types retain the stated multiplicities after local replacement. The mixed intersection saving applies to the full physical list before compression. The two whole-region tests use [the strip average](../sixQuarters/README.md#three-quarters-in-a-mixed-test) where required.

Simultaneously interchanging quarters 0 and 2 preserves the quarter of 40 and all specified halves. This gives nine representatives for the fifteen remaining pairs. Each comparison gives a strictly positive margin, excluding absence and even placement. As in [the first case](../powerOdd/README.md#proof), a class lying wholly on the progression covered by 6 could be deleted without changing either witness set. This proves the claimed locations.

## Verification

The [verifier](check.py) reads [the weights](weights.gz), using 6,397 regional tests and 74 strip averages in 72 comparisons. The [audit](audit.txt) covers 120 relative placements, 2,265,984 projected residues and 2,490 physical profiles. The minimum normalized floors are 714847210 in [fast](fast.txt) and 714847211 in [signed](signed.txt) arithmetic, in units of $10^{-15}$ at `111-013-012-462`.

Use the [inputs and price evaluators](../sixQuarters/README.md#verification) and run in this directory.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
