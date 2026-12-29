# Locating 198 when 420 differs from 70 modulo 5

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `555T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the original progressions modulo 6 containing 30 and 42, respectively. Let $G$ be [the common digit of 70 and 210 modulo 5](../unionR1L/README.md).

**If the digit of 420 modulo 5 differs from $G$, then 198 occurs in $R_1$ and has a private point there.** In particular its digit modulo 11 differs from those of 22 and 66. This excludes both [NX and N0](../limits420/README.md), with 270 unrestricted.

## Proof

We use the [necessary odd class at 88](../finish0103/README.md) whenever its physical length is counted.

Assume the two digits differ. The [exceptional half result](../join420R1/README.md) puts 420 in $R_1$ on the half of 28. Suppose 198 is outside $R_1$ or absent. Apply [the ten preliminary comparisons](../locateN420/README.md). In the transformed coordinates these put 330, 336, 378 and 462 in region 1, 198 and 396 in small region 5, and 88 and 112 on the half of 28. Retain the locations and [orientation 111](../side555T/README.md) of [trial E](../join420R1/README.md#proof). No other location is needed.

Write $q$ for the physical eighth and $j$ for the ninth as in [the coordinate definition](../unionR1L/README.md#locations). Exchange the two even quarters if necessary and then the two eighths in the chosen quarter. This places 112 at $q=0$ without moving the quarter of 40. The quarter $e$ of 88 is now 0 or 2. In region 1 put 126 on the first third. By permuting the ninths within each third, the ninth $k$ of 378 can be taken to be 0, 1 or 2. These permutations preserve the congruence partitions. We use only regional restrictions for 126 and 378 in the mixed prices.

### Physical lengths

For $z=0,1$ take the following lower bounds on the sum of individual lengths for the three primes.

```math
\begin{aligned}
1000a &=208+240[z=0]+40[q\text{ odd}]+200[q\bmod4=1]+200z[q\text{ odd}],\\[1pt]
7b&=[q\text{ even}]+[q=0]+z(1+[3\mid j]+[j=k]),\\[1pt]
11c&=1+z+[q\bmod4=e].
\end{aligned}
```

At 5 use 10 and 250, 30 and 150, 100, 40 and 60. At 7 use 28, 112, 42, 126 and 378. At 11 use 22, 66 and 88. In particular 198 and 396 enter only through their addresses, in the two small-region calculations which retain the ordinary bounds.

### Combining the estimates

Use [the intersection calculation with a compulsory union](union.md) at the physical cells of each test contained in the even half of $q$ in region 1. This accounts for a single compulsory condition at 7 on the union of the two digits and preserves 210 as a separate target. Include 330 as an individual condition at 11 on its digit at 5. In all other tests use the ordinary intersection estimate from the same note, with 70 in both large regions, 210 and 330 in region 1, and 420 where active in that region. In particular a whole-region test uses the ordinary estimate, even on its even eighths.

For high and pure terms use [the two successive corrections](union.md#two-successive-corrections-to-the-high-and-pure-terms) throughout the even half of region 1. Elsewhere use the [single joint correction](../caseB555T/README.md#joint-width-at-5-and-7) with outside count $d_*$ and without any reduction from the digit of 100. In the high and pure correction the count at 7 is capped at six. In the mixed credit it is uncapped.

Apply [the ninth comparison](../ninth555T/README.md#compression-and-verification) with all 81 rows in each large region. The mixed discount at 5 is independent of $k$. The union coefficients are constant on the even half of region 1 since $1000a=208$ there. Use [the same mixed prices as in trial E](../join420R1/README.md#proof), including the binary addresses for 88 and 112. For each test take the largest high and pure factors separately over $k$, and the smallest **sum** of credits over $k$, with physical cell mass $1/432$. Continue with the [assignment and increment calculation](../quarters0100/README.md).

### Exact results

The [verifier](check.py) adds the separately rounded down base and mixed credit after normalization, in units of $10^{-15}$. Each base is negative. The credit in both cases comes entirely from tests using the union.

| Quarter of 88 | Tests | Union tests | Fast base | Credit | [Fast total](fast.txt) | [Signed total](signed.txt) |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 84 | 4 | −14582453218 | 14883607768 | 301154550 | 301154554 |
| 2 | 99 | 5 | −4068194647 | 5660275996 | 1592081349 | 1592081352 |

Both totals must be nonpositive for a cover in the corresponding quarter. This contradiction proves the assertion. Removing a redundant 198 would produce the excluded case of absence. Since 22 and 66 divide 198 and the latter is in $R_1$, agreement modulo 11 with either would contradict its private point.

## A shorter calculation just for NX

If 270 is outside $R_0$ or absent, the three files `Xa`, `Xb` and `Xc` work directly, independently of the ten preliminary comparisons. In all three retain the hypothesis that 198 is outside $R_1$ or absent. In `Xa` disallow region 1 for 330. In the other two put 330 in region 1 and separate 396 outside region 1 (`Xb`) and in it (`Xc`). No other restriction beyond trial E is used. In particular 88 and 112 are free within the original constraints. Omit the physical contributions of 88, 112 and 378 throughout, retaining 330 only when specified. All three floors are positive with zero mixed credit. The [separate chain proof](../nxfixed/README.md) also excludes NX without using the new two-step high correction.

## Verification and reproduction

The [audit](audit.txt) covers the five files, 546 regional tests, 2,720 address projections and 11,862 physical cells, using all nine choices for the ninth of 378 where applicable. It integrates the change of pair loss directly on the intervals and recomputes the high and pure bounds.

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), then run in this directory with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
