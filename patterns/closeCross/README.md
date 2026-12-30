# Three witnessing quarters for 150

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame for the twelve pairs represented by (10,6)](../trim88/README.md#conditional-theorem) and the [hypotheses of the full-set theorem](../oneFull/README.md#conditional-theorem), including the external estimates. Work in word `0100100`, [geometry 555T](../loss0100/README.md#geometry), orientation `101` or `111`. Suppose 150 is in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42.

**The class at 150 has private points in at least three different odd residues modulo 8.** More precisely, for the two sets of [witnessing quarters](../liftR1/README.md#two-tests-on-the-same-grid),

```math
|A|\ge3,\qquad |B|\ge2,\qquad \max(|A|,|B|)=4 .
```

A witness in $A$ guarantees a private point of 150, an integer covered by that class alone. The count here is of quarters having a witness. A class can have other private points.

## Proof

The [six-quarter bound](../sixQuarters/README.md) and [full-set theorem](../oneFull/README.md) reduce the new assertion to excluding $|A|=2$, $B$ full. There are six choices of $A$ in each orientation. The [first two exclusions](../close111/README.md) and [the opposite half](../close13/README.md) already rule out `02` and `13`. There remain four choices per orientation with one quarter from each half.

Simultaneously interchange quarters 0 and 2, transporting the finer addresses, to take $A$ to `01` or `03`. This preserves $B$, the quarter of 40 and all compulsory halves. The interchange is now used up. In particular **both quarters 0 and 2 of 280 must be considered** when its half is known.

1. Since $A$ misses a quarter, [70 and 210 agree modulo 5](../allLeft/README.md). Their digits at 7 differ since 210 has a private point. The [placement of 126](../force126T/README.md) puts it in $R_1$. Apply [the six placement comparisons for each configuration and the two comparisons for 270](../placeCross/README.md). They force 250 odd, 270 in $R_0$ and 198, 330, 378 and 396 in $R_1$.
2. Apply [the six parity comparisons](../parityCross/README.md) and [the two half restrictions](../halvesCross/README.md). Thus 280 occupies a quarter $i=0,2$ and 420 has region and half $(v,h)$ among $(0,0),(1,0),(1,1)$. The [lift at 600](../cross600/README.md) must be in one of the two regions. Allow it either region and any quarter in maximizing its weighted mixed price. No digit of 600 is prescribed.
3. For each of these choices use all four quarters $r$ of 88. In `111` with $A$ equal to `03`, 420 on region 0 and half 0, and 88 in quarter 3, distinguish the third of 198 relative to 126. With 126 in third zero take $d=0$ if they agree and $d=1$ otherwise, renaming the other thirds along with the addresses of 378. Do this for **both** choices of $i$. Use $d=3$ to omit this physical contribution in all other cases. In all mixed prices retain just the region for 198.

This gives $2\cdot2\cdot2\cdot3\cdot4=96$ comparisons before splitting two of them, hence 98 in total. The tags record orientation, first witness set, $i$, the pair $vh$, $r$ and $d$ in order.

### The same physical fibres

Use [the lengths and support of 150 for the test of 600](../cross600/README.md#proof). On the two omitted quarters of region 0 use local choices for the first grid test. Keep region 1 unchanged. The retained trace of 150 has width $1/4$ on the whole binary axis and $1/8$ in each half. Every test within a single quarter either misses the trace or is full on it. Use the [corresponding clipped depths](../parityCross/README.md#proof). In region 1 retain 210 throughout and group it with 70 when $2v_7\le1$.

For binary eighth $q$, ternary ninth $j$, ninth $k$ of 378 and region $z$ keep $a$ and $b$ as in the comparison for 600. Use

```math
\begin{aligned}
11c &=1+z+[q\bmod4=r]+z[j\bmod3=d],\\[1pt]
n&=\min(6-7b,1+z+[q\bmod4=i]+[z=v][q\bmod2=h]).
\end{aligned}
```

At 7 mark 70, 210, 280 and 420 when active, in order, stopping at $n$. Mark 330 at 11 in region 1. In transformed coordinates use $2i$ and $2r$ modulo 8 for 280 and 88, respectively, and $4v$ modulo 6 and $2h$ modulo 4 for 420. Apply [the bound for one pair and additional marks](../halves02/README.md#one-pair-and-additional-marks), then the [same compression and extrema over 378](../close02/README.md#physical-comparisons). Within a third no other physical address distinguishes ninths in region 1.

### A smaller sufficient saving

In region 0 use only the [singleton excess in orientation 111](../cross600/README.md#proof). In region 1 use only the initial segment of length $W=w_1$ of each comparison interval. Every mark is present throughout that interval in the nested comparison. Thus $T\ge W(B_n-B_0)$, with or without grouping. The mixed saving is at least

```math
C_0\big((U-W)B_0+W B_n\big)+B_0 K .
```

For this lower bound alone drop 378 from $7b$ and recompute $n$. Indeed $U\ge v_5\ge W$, and both $7b$ and $7b+n$ are nondecreasing in the number of individual columns, even when the cap binds. The displayed lower bound is therefore nondecreasing as well. This gives one check independent of $k$ without choosing the quarter of 600. Use the original coefficients including 378 for the high and pure bounds.

Average these savings before sorting, multiply by the test weights and round the normalized credit down. All 98 reduced floors are positive, contradicting coverage. This excludes every remaining two-quarter set $A$.

## Consequences

The possible size pairs left by this theorem are $(3,4),(4,2),(4,3),(4,4)$. If $A$ is proper, 70 and 210 agree modulo 5 and $B$ is full. Then 280 and 420 occur by [the addition argument](../sixReserves/README.md). Also **600 and at least two of 240, 400 and 1200 occur**. Otherwise the [same additions on one quarter](../sixReserves/README.md#covering-one-quarter) shrink $A$ from three to at most two, a contradiction.

Still assuming $A$ proper, 280 has a private point. Otherwise remove it. In the resulting cover $A$ must be full since 280 is absent. Thus deletion created a witness in the missing quarter. This requires 280 to have been active on a fibre in that quarter in $R_0$. Since 3 does not divide 280, it was then active also at a second-test witness in the same quarter of $R_1$, where [every active type 35 has a private point](../liftR1/README.md#two-tests-on-the-same-grid). This contradicts redundancy.

## Verification

The [case check](cases.py) reconstructs the five crossing tables and independently computes the smaller sufficient credits. The [totals](cases.txt) are 170 comparisons with 20,686 regional tests per arithmetic mode, including 5,374 grouped tests. The last table alone has 10,670 regional tests. Its minimum floors in units of $10^{-15}$ are 685870786 in [fast](fast.txt) and [signed](signed.txt) arithmetic. The smaller sufficient floor is 322150355 in both modes. The [physical audit](audit.txt) tests all nine ninths of 378. The [transport check](transport.py) maps [5,184 original positions](transport.txt) to the 98 representatives. It compares all resulting physical counts for both regions, all sixteen binary subintervals and all nine ternary ninths. The [grouped price check](prefix.txt) compares every grouped request by splitting the support and integrates selected prefixes directly.

Build the [same two libraries and external inputs](../oneFull/README.md#running-the-22-tables-together) and run from this directory. The three drivers cover the newly added tables. The earlier theorems and external estimates are separate dependencies.

~~~sh
for folder in close111 close13 closeCross
do
    python3 -B "../$folder/replay.py" --parallel 4 --full "$NOTE25" "$UPDATE" || exit 1
done
~~~

Together they check 305 comparisons with 37,519 regional tests per arithmetic mode, including 10,199 grouped tests. These totals count overlapping reductions. They do not measure a fraction of the open problem.
