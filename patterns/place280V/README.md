# An odd class at 280 for the remaining proper sets of 150

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates for the twelve pairs](../trim88/README.md#conditional-theorem) with word `0100100`, [geometry `555T`](../loss0100/README.md#geometry), orientation `111`, 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42. Suppose the first set $A$ of [witnessing quarters](../liftR1/README.md#two-tests-on-the-same-grid) is proper.

**The class at 280 occurs with odd residue and has a private point in $R_1$.**

## Proof

By the [three-quarter theorem](../closeCross/README.md) and [the witness on the quarter of 40](../locate270T/quarter.md), $A$ contains quarter 1 and misses exactly one of quarters 0, 2 and 3. The second witness set $B$ is full. Use the [seven simultaneous choices](../full420/README.md#proof) of $A$ and the quarter $r$ of 88. Thus $A$ is `012` with $r=0,1,3$ or `013` with $r=0,1,2,3$.

Suppose 280 is even or absent, giving an absent class a nominal even address. The [pair exclusions](../batch111/README.md) then give 250 odd, both 240 and 270 in the union of the two regions, and 378 in $R_1$. Also [420 lies in that union](../full420/README.md). In transformed coordinates use odd parity for 280, even parity for 250, residue $2r$ modulo 8 for 88, residues in $\lbrace0,4\rbrace$ modulo 6 for 240, 270 and 420 and residue 4 modulo 6 for 378. These are simultaneous restrictions on mixed prices. No region is chosen for 270 or 420.

Use the [retained support of 150](../sixQuarters/README.md#three-quarters-in-a-mixed-test) on $A$ and leave 210 unchanged. Put [126](../force126T/README.md) on third zero of region 1. Count 250 everywhere on the large parity and 378 on ninth $k$ of region 1. For a binary eighth $t$, ternary ninth $j$ and region $z$ the lengths before marking are
```math
\begin{aligned}
1000a &=208+200[z=0]+40[t\text{ odd}]+200[t\bmod4=1]\\[1pt]
&\quad+200[z=0][t\text{ odd}]+40[z=0][t\bmod4\in A],\\[1pt]
7b&=[t\text{ even}]+z(1+[3\mid j]+[j=k]),\qquad 11c=1+z+[t\bmod4=r].
\end{aligned}
```

Mark 70 and, in region 1, 210. This gives $n=1+z$ with $7b+n\le6$. Use [the physical bounds for one pair](../halves02/README.md#one-pair-and-additional-marks), grouping 70 and 210 on [their common digit](../allLeft/README.md) in region 1 when $2\gamma_7/7\le1$. Use ordinary prices otherwise. No position at 420 enters these marks. Take separate upper bounds for the high and pure terms and a lower bound for the additional credit over the positions of 378. The discount at 5 is independent of $k$. Only the third of 126 distinguishes ninths in these physical counts, so the representatives $k=0,1,2$ cover all nine choices. The [audit](audit.txt) tests all nine.

The seven positive floors exclude even or absent 280. Its odd class is active throughout one quarter of region 1 because 3 does not divide 280. A [second witness](../liftR1/README.md#private-lifts-in-the-progression-of-42) there gives a private point for every active cell including 280.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 707 regional tests, 245 grouped. In units of $10^{-15}$ the minimum floor is 6212419259 at `013-0` for both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.py) checks 220304 projected residues, 138 physical profiles, 221 rank profiles, ten averaged requests and the grouped prices.

Use the [external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
