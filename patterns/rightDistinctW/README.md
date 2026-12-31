# Locating 270 in orientation 101 for distinct digits of 70 and 210

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the twelve-pair frame and estimates](../finish1100/README.md#conditional-theorem), word `0100100`, [geometry `555T`](../loss0100/README.md#geometry) and [orientation `101`](../traceOneFull/README.md#proof). Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. Suppose 150 lies in $R_0$, 210 lies in $R_1$ and the residues of 70 and 210 differ modulo 5.

**The class at 270 lies in $R_0$.** No condition on either witness set is required.

## Proof

By [the odd placements](../unionOdd/README.md), 270 occurs on the large parity and has a private point. The class of 6 covers the remaining progression of this parity outside $R_0,R_1$. Suppose that 270 lies in $R_1$.

Use [the placement of 126](../union126/README.md), [250](../union250/README.md), [198](../union198/README.md), [330, 378 and 396](../unionThree/README.md) and [the simultaneous placements](../batchDistinctV/README.md). In particular we can use the parity of 600 because we are supposing 270 in $R_1$. In transformed coordinates use $x=2t$ on the large parity and $x\equiv z+3j\bmod27$ on $R_z$. Impose even transformed parity on 240, 250, 280, 420 and 600, and $R_1$ on 126, 198, 270, 330, 336, 378, 396 and 462. Both 112 and 336 lie on the half of 28. Here **60 lies on this same half** and 40 and 100 lie on the other.

Normalize 126 to third zero. Use B and C for ninth 0 and ninth 1 of 270, representing membership in this third and outside it. After the letter write $qik$ for the quarter of 88 and the eighths of 112 and 336, using 9 to omit a specification within the known domain.

| $q$ | $i$ | $k$ |
|---|---|---|
| 0 | 0 or 2 | 9 |
| 1 | 0 | 9 |
| 3 | 0 | 0, 2 or 4 |

For even $q$ transport that quarter to zero and reduce the eighth of 112 to 0 or 2 by sibling exchanges. For odd $q$ move 112 to eighth zero using sibling exchanges and an exchange of the even quarters if needed. In quarter 3 the remaining exchange of 2 and 6 reduces the eighth of 336 to 0, 2 or 4. All exchanges carry descendants with them and leave the odd quarters unchanged.

Use [the physical comparison for distinct digits](../batchDistinctV/README.md#physical-counts-and-prices) with the following individual lengths $a,b/7,c/11$. Let $r$ be the ninth of 270. Take the indicator involving $k$ to be zero for $k=9$.

```math
\begin{aligned}
1000a &=208+240[z=0]+40[t\text{ odd}]+200[t\equiv1\bmod4]\\[2pt]
      &\quad +200[z=0][t\text{ even}]+200[z=1][j=r],\\[2pt]
b &= [t\text{ even}]+z(1+[3\mid j])+[t\equiv i\bmod8]+z[t\equiv k\bmod8],\\[2pt]
c &= 1+z+[t\equiv q\bmod4].
\end{aligned}
```

In $R_0$ mark 70. In $R_1$ use [the enlarged union across ninths](../union250/README.md#the-union-across-ninths) of 70 and 210 and [the high and pure bounds with 330 and 462](../meetDistinctV/README.md#a-union-and-two-more-compulsory-classes). Their hypotheses here are the same two compulsory labels in $R_1$, one condition at 7 on the union of the two digits at 5, $b\le5$, $c\le3$ and $a\le648/1000$ in that region. The move of 60 changes only $R_0$. Keep the full mixed prices of 330 and 462 without any intersection credit. No overlap correction is needed. Use [the weighted test in region 3](../fifth180V/weighted3.md) alongside the ordinary tests.

The twelve positive comparisons exhaust the contrary placements. This proves the theorem.

## Verification

The [verifier](check.py) uses [three lists](weights.gz), one per quarter representative. Each evaluation checks 1,624 regional tests, recalculating all prices and physical counts at every placement. The minimum normalized floors in units of $10^{-15}$ are 1302919679 in [fast mode](fast.txt) and 1302919682 in [signed mode](signed.txt), attained in B302 and B304. The [audit](audit.py) checks [1,728 placements, 377,664 projected addresses and 36,468 physical cells](audit.txt) together with the binary transports and strip prices. The [separate check](review.py) compares the pair cap with the two-axis maximum on [344 event patterns and 948 endpoint choices](review.txt). Use [the external inputs and evaluators](../batchDistinctV/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py | diff -u review.txt -
~~~
