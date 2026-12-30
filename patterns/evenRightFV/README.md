# The quarter of 88 with 270 by 42 and common digit F

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses of the parity comparison for 250](../right250FV/README.md#conditional-theorem). Thus in word `0100100`, geometry `555T` and orientation `111`, the class at 150 lies in the progression $R_0$ of 30, the classes at 210 and 270 lie in the progression $R_1$ of 42, and 70, 100, 150 and 210 all have digit $F$ modulo 5.

**The class at 88 is in quarter 3.** In particular it lies in the same half as 40 and in the other quarter of that half. There is no assumption on the positions of 112, 198, 240, 280, 330, 336, 352, 378, 396, 420, 462 or 600.

## Fourteen comparisons

By [the preceding result](../right250FV/README.md), 250 occurs with odd residue and 88 lies outside quarter 1. Suppose 88 is in an even quarter. Exchange quarters 0 and 2, transporting the finer positions of every class, so that 88 is in quarter 0. Keep the two [choices B and C for 270](../right250FV/README.md#ten-comparisons), written as the final character of a tag. These choices allow any digit of 270.

Split 250 by the same [three alternatives N, S and W](../even250FV/README.md#cases) used there for quarter 3. For N further distinguish the position of 112. For an odd 112 interchange the two eighths inside its quarter if necessary so that its eighth $i$ is in $\lbrace0,1,2,3\rbrace$. This preserves the prescribed quarters of 40 and 88 and all other fixed supports. Use transformed residue $2i$ modulo 16. For even or absent 112 allow any small transformed address.

| Prefix | Position of 250 | Position of 112 | Delete 250 on |
|---|---|---|---|
| `0S9` | digit of 10, 30 or 60, or lift of 100 or 150 modulo 25 | free | half of 100 in $R_0$ |
| `0W9` | digit of 40 | free | quarter 1 in both regions |
| `0N0`, `0N1`, `0N2`, `0N3` | new lift of $F$ | odd, eighth specified by the third character | nowhere |
| `0N9` | new lift of $F$ | even or absent | nowhere |

In S all five listed classes are active throughout the specified half in $R_0$. In W the class at 40 is active throughout the specified quarter. In N the lift of 250 differs from the two lifts at 100 and 150. It excludes an extra residue modulo 125 from the marked digit in both regions.

## Lengths and charges

Use [the comparison with 270 in region 1](../right250FV/README.md#lengths-and-charges), with $P=8$ and $q=0$. Replace the deleted length $s$ by eight thousandths on the parts indicated in the table and zero elsewhere. For an odd 112 prescribed in N, add one to the count $b$ at 7 on its eighth in both large regions. Thus for binary eighth $t$, region $z$ and ninth $j$ the total count including the marks satisfies

```math
b+1+z=[t\text{ even}]+z(1+[3\mid j])+[t=i]+1+z\le6,
```

where the term $[t=i]$ is zero when no large eighth of 112 is prescribed. Retain the single mark 70 in region 0 and the pair 70 and 210 in region 1.

Apply the [count modulo 125](../even250FV/README.md#counting-residues-modulo-125) with $L=8$ except in S on the half of 100 in region 0, where $L=0$. In W the loss of eight in quarter 1 is absorbed by the contribution of 40. Hence the threshold is valid on every test. Use exactly the singleton saving, prices at 5, high and pure bounds and weighted region-3 test of [the preceding comparison](../right250FV/README.md#lengths-and-charges). In particular there is no shortening in the ternary coordinate. The fourteen positive comparisons exclude both even quarters, proving the theorem.

## Verification

The [verifier](check.py) uses seven [integer lists](weights.gz) in fourteen comparisons. It recomputes the profiles and prices separately in B and C. There are 2,680 tests with multiplicity. The smallest normalized floors occur in `0W9B` and are 788931295 in [fast mode](fast.txt) and 788931296 in [signed mode](signed.txt), in units of $10^{-15}$. The [physical audit](audit.py) checks [440,608 projections and 64,512 cells](audit.txt) with multiplicity. The [price check](review.py) performs a [separate integration](review.txt) over the strips on 5.

Use [the external files and evaluators](../grouped40V/README.md#verification) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
