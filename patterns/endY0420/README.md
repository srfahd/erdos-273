# A common residue for 70, 210 and 420 modulo 5

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `555T`](../loss0100/README.md#geometry). Let $R_0,R_1$ be the original progressions modulo 6 containing the classes at 30 and 42, respectively. Write $a_m$ for the original residue at modulus $m$.

**The three classes at 70, 210 and 420 are necessary and satisfy**

$$
a_{70}\equiv a_{210}\equiv a_{420}\pmod 5.
$$

In particular 420 differs from 70 modulo 7. If 420 lies in $R_1$, the three residues are pairwise distinct modulo 7 and all differ from the residue at 42 modulo 7.

## Proof

We use the [necessary odd class at 88](../finish0103/README.md) whenever its physical length is counted.

The [agreement of 70 and 210](../unionR1L/README.md) defines a digit $G$ at 5. All three labels have [private points](../twins555T/README.md). Suppose 420 uses a different digit. By [the exceptional half](../join420R1/README.md), 420 lies in $R_1$ and agrees with 28 modulo 4.

Here is the reduction of the [four earlier trials](../limits420/README.md).

1. [The locations under N](../locateN420/README.md) and [the intersection estimate with a union](../product420/README.md) force 198 into $R_1$, excluding NX and N0 together. There is also a [direct exclusion of NX](../nxfixed/README.md).
2. If 270 is outside $R_0$, the [locations in YX](../yxfixed/README.md), [binary halves](../yxhalf/README.md) and [last four comparisons](../endYX420/README.md) give a contradiction. Thus 270 belongs to $R_0$.
3. By [the first locations in Y](../locateY420/README.md) and [five more in Y0](../advanceY420/README.md), the classes at 330, 396, 378, 462 and 336 lie in $R_1$, while 112 and 88 agree with 28 modulo 4.

We exclude this final possibility Y0. All the intermediate restrictions above were derived assuming a different digit at 420.

### Twelve comparisons

Use the [transformed coordinates](../unionR1L/README.md#locations) with 28 on even eighths $q$, 40 on the quarter $q\equiv1\bmod4$, and 60 and 100 on odd eighths. Put 112 on eighth 0 by permuting quarters and eighths within the half of 28. Write $e=0,2$ for the quarter of 88. In region 0 put the ninth of 270 at 0. In region 1 put the third of 126 at 0. There are no other specified ternary positions within that region except the ninth $k$ of 378. By permuting ninths within each third, take $k=0,1,2$.

* If 396 is on the half opposite 28, use the two files `Nea` with the respective values of $e$. Keep 336 anywhere in region 1.
* If 396 is on the half of 28, use the ten files `Nei`, where $i$ denotes the eighth of 336. This can be 0, 1, 2, 3 or 4. In any quarter other than that of 112 the two eighths are interchangeable, even in the quarter of 88 or 40. In the quarter of 112 we retain both choices.

These permutations preserve all divisibility partitions used in the test. The ternary permutations in the two regions are independent since the labels with a nontrivial ternary condition are confined to one residue modulo 3. No ternary subdivision inside either region is imposed in the mixed address comparison.

### Physical lengths

Let $z=0,1$ denote a large region and $j$ the ninth. Use the [union and intersection estimates](../product420/union.md) with the following lengths, omitting the term involving $i$ in the two files ending in `a`.

```math
\begin{aligned}
1000a &=208+240[z=0]+40[q\text{ odd}]+200[q\bmod4=1]+200z[q\text{ odd}]+200[z=0][j=0],\\[1pt]
7b&=[q\text{ even}]+[q=0]+z(1+[3\mid j]+[j=k]+[q=i]),\\[1pt]
11c&=1+z+[q\bmod4=e].
\end{aligned}
```

Compared with [the preceding bounds](../advanceY420/README.md#physical-lengths-and-compression), 112 contributes at 7 on eighth 0 in both regions, 88 contributes at 11 in its quarter, and 336 contributes at 7 on its specified eighth in region 1. Indeed $336=16\cdot3\cdot7$. The half of 396 enters only in the mixed address constraint. We do not include 198 or 396 in the physical lengths.

Use the same cap on the discount at 5, in particular on the ninth of 270. At 7 the count $7b$ can reach six. The high and pure bounds retain the positive-rank width at 7 by truncating the count at six after adding the mandatory conditions on the two digits. On the half of 28 in region 1 the length at 5 is constantly $208/1000$, so the [union prices](../product420/README.md) still apply unchanged. Maximize the high and pure factors separately over $k$ and minimize the summed credit. Take [ordinary binary address maxima](../quarters0100/README.md) over the remaining choices. Keep all unlisted and small-region terms as in the preceding comparisons.

### Verification and conclusion

The [audit](audit.txt) enumerates 31,104 nominal placements, checks the projected addresses of 544 labels in each file (24 constrained) and reconstructs 36,000 physical entries. It also checks the comparison against all nine choices for the ninth of 378. The [verifier](check.py) uses 1,484 regional tests, 57 of them using the union. All minimized credits are zero in these final files. The credit is needed earlier in the proof for [the exclusion of N](../product420/README.md).

The smallest normalized floor, in `N2a`, is **1000435466** in the [fast](fast.txt) calculation and **1000435469** in the [signed](signed.txt) calculation, in units of $10^{-15}$. Each is positive. Since a cover requires a nonpositive comparison, Y0 is impossible. This proves agreement modulo 5.

Agreement of 420 with 70 modulo 7 would now give containment in 70, since both residues are odd. In $R_1$ agreement with 210 modulo 7 would likewise give containment in 210. Agreement with 42 modulo 7 there would put the corresponding trace inside 42, contrary to the private points in that region. The residues of 70 and 210 already differ modulo 7. This establishes the additional conclusions.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), then run in this directory with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
