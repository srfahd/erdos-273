# Distinct digits at 40 and 150 in orientation 101

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the twelve-pair frame of case 389](../trim88/README.md#conditional-theorem) and [the numerical and high-stage estimates of Sergio Pérez](../high389/README.md). Take word `0100100`, [geometry `555T`](../loss0100/README.md#geometry) and [orientation `101`](../agree101W/README.md#conditional-theorem). Suppose 150 lies in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6.

**The classes at 40 and 150 differ modulo 5.** The conclusion is independent of the two witness sets. In particular the row U,F,W of [the seven candidate triples](../choices101W/README.md) is excluded.

## Proof by contradiction

Suppose 40 and 150 agree modulo 5. Write $x=2t$ on the large parity in [transformed coordinates](../routes389/README.md#proof) with 40 on quarter 1 of $t$. We use the following chain.

1. The equality forces the first witness set to be `023` and the second to be `0123`. Apply [the placement of 270](../right150W/README.md) and [the digit calculation](../left150W/README.md). Thus 270 lies in region 0 and agrees modulo 5 with 70 and 210.
2. Apply [the cut by 270](../ninth150W/README.md), [the placement of 112 and 396](../more150W/README.md), and [the placement of 240](../zone240W/README.md). By [the extra covered lift calculation](../digit240W/README.md), 240 also has the digit of 70. Its eighth in region 0 and the ninth of 270 both cover 70 wherever they occur.
3. By [the half calculation](../half240W/README.md), 240 is on the half of 40. By [the two cuts together](../both240W/README.md), 88 is on quarter 3. Both 112 and 336 lie on the half of 28 and use different eighths. We have 600 odd, and 198, 330, 336, 378, 396 and 462 in region 1.

### The twenty comparisons

A tag $eiky$ specifies the eighths of 240 and 112, the ninth of 378 and the third of 198, in that order. Write $x\equiv z+3j\bmod27$ on region $R_z$. As in the preceding proof take 270 on ninth zero of region 0 and 126 on third zero of region 1.

* Take $e=1,3$ by interchanging sibling eighths on the half of 40. On the other half, permute the two even quarters and their respective pairs of eighths to take 336 to eighth 0. If 112 is in the same quarter, its eighth is 4. In the other quarter we can take its eighth to be 2. Thus $i=2,4$ suffice.
* Permute the two thirds off 126, and the ninths within each third, in region 1. This gives $k=0,1$. If $k=0$, the other two thirds are still interchangeable. Thus $ky$ runs through `00`, `01`, `10`, `11` and `12`.

These permutations transport descendants and preserve every prescribed address at a coarser scale. Keep the addresses and [rectangular prices in region 0](../both240W/README.md#coefficients-and-prices) of case D with the new eighth of 112, including the condition on 600 and the region of 462. Keep 336 fixed at transformed residue 16 modulo 48, and use $2i$ modulo 16 for 112. Use only the region in the mixed addresses of 198 and 378.

Specifically, the individual counts at 7 and 11 before marking are

```math
\begin{aligned}
b&=\min\big(4,[t\text{ even}]+[t\bmod8=i]+
z(1+[3\mid j]+[t\bmod8=0]+[j=k])\big),\\[2pt]
c&=1+z+[t\bmod4=3]+z[j\bmod3=y].
\end{aligned}
```

Use these counts in the physical bounds and the credit, with the same individual lengths at 5 and marks as in the preceding calculation. No extra coefficient for 462 or count at 11 for 396 is needed.

### Combining 126 and 378

For $k=1$ the ternary supports of 126 and 378 in region 1 are disjoint. At every point of their union exactly one column at 7 occurs. For the mixed price calculation use [a single input on the union](../end0BCDV/README.md#where-the-excess-discount-goes), in the slot of 126, with 378 last at zero price. The digits at 7 need not agree. The physical counts above and the intersection credit are unchanged.

The union has compressed height $4/27$, between $1/9$ and $1/3$. The two ternary discount bands for the 5-axis in region 1 agree, since its individual length at 5 is independent of $j$. Within the intervening strip all other indicators are constant at any fixed horizontal position. Interpolate each mixed price at ternary exponents two and one with weights $5/6$ and $1/6$ respectively, keeping the order fixed and rounding up. The identity used here is $4/27=(5/6)(1/9)+(1/6)(1/3)$. For $k=0$ use the original two inputs throughout.

All twenty margins are positive. This exhausts the two possible relative eighths, proving the theorem.

## Verification

The [verifier](check.py) uses [six lists](weights.gz) and 3,214 regional tests per arithmetic mode. The least margin at `1401` in units of $10^{-15}$ is 2067117657 in [fast mode](fast.txt) and 2067117658 in [signed mode](signed.txt). The [audit](audit.py) checks [34,992 nominal placements, 629,440 address projections and 60,048 physical cells](audit.txt) with multiplicity. There are 474 tests using the union. The [price review](review.py) checks [918,192 mixed prices](review.txt) by integrating directly on either side of the two cuts in region 0 and the union endpoint in region 1, splitting the discount at the same endpoint. The 10,526 differences are one unit upwards in the independently rounded upper prices. Use [the same external files and evaluators](../same60W/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~

### Replaying the nine blocks

[The driver](replay.py) covers the nine blocks specific to the contradiction from $d_{40}=d_{150}$, starting at [the first placement of 270](../right150W/README.md). Together they contain [119 comparisons and 16,783 regional tests per arithmetic mode](check.txt), counted with multiplicity. The first command checks the recorded margins. The second runs the nine audits. The last repeats all 36 transcripts including the two arithmetic modes, audits and direct price integrations. The digit table, general agreement theorem, earlier witness results and external estimates are separate inputs.

~~~sh
python3 -B replay.py | diff -u check.txt -
python3 -Bu replay.py --audit --parallel 3
python3 -Bu replay.py --full "$NOTE25" "$UPDATE" --parallel 3
~~~
