# An odd class at 240 is necessary

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the single-digit theorem](../markLeftFV/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42.

**The class at 240 occurs with odd residue and has a private point.**

Suppose instead that it is absent or has even residue. The [first four placements](../small240X/README.md) force 198, 336, 378 and 462 into $R_1$, with 336 on the half of 28. The [next three placements](../zone240X/README.md) locate 240 in transformed region 5, 396 in $R_1$ and 400 on the large parity. In particular 240 cannot be absent. By [the exclusion of the progression of 30](../end240DX/README.md), 270 is in $R_1$. We derive a contradiction for all its remaining positions.

## From 448 possibilities to 455 comparisons

Use the [normalization of 88 and 112](../odd330X/README.md#proof). Write $x=2t$ on the large parity and $x\equiv1+3j\bmod27$ in $R_1$. The prefixes `qdLi` have quarter $q$ of 88 and eighth $i$ of 112 with

```math
(q,i)=(0,0),(0,2),(1,0),(3,0).
```

Here L denotes odd residue at 250. Normalize 126 to third 0. Take $d$ to be B or C according as 270 is on ninth 0 or 1. Append `yueh` for the third $y$ of 198, the ninth $u$ of 378, and the third $e$ and half $h$ of 396.

Use [the ternary permutations fixing 126 and 270](../end0BCDV/README.md#the-112-comparisons) for each pair $(q,i)$. The ordered pair $(y,e)$ ranges over 00, 01, 10, 11, 21 in B and over all nine pairs in C. The possible $u$ are 0, 3, 1, 2 in B and 0, 1, 4, 2 in C. Both halves of 396 remain. This gives $4\cdot2\cdot4(5+9)=448$ possibilities.

The final letter is U except when $q=3$ and $h=1$. In that case use the following rule.

| Condition | Final letter | Number of comparisons |
|---|---|---:|
| $y\ne e$ | A | 36 |
| $y=e$ and $u\not\equiv0\bmod3$ | U | 13 |
| $y=e$ and $u\equiv0\bmod3$ | I and N | 14 |

Only the last seven possibilities require splitting at 352. In N allow absence and every transformed address except 6 modulo 8, using nonnegativity. In I the class is in quarter 3. As in [the split in the other progression](../end240DX/README.md#cases), exchange sibling eighths and sixteenths there, transporting all descendants. This sends 352 to $t\equiv3\bmod16$, keeping 88 in quarter 3, 40 in quarter 1 and 112 in eighth 0. Only the projection $x\equiv6\bmod16$ is used for its price.

## Physical counts and prices

Retain the [physical comparison and price restrictions](../end240DX/README.md#physical-counts-and-prices) with the following changes. The class of 270 is now in $R_1$ on ninth $j_*=0$ or 1 in B or C respectively. In $R_0$ remove 270 from the compulsory prefix. Keep the [clipped prices](../small280V/README.md#clipping-on-quarter-1-of-region-0) on quarter 1 with residual width 112 thousandths. In I add one individual condition at 11 on sixteenth 3 in both regions.

In $R_1$ the compulsory length $a$ at 5 in thousandths and individual counts $b,c$ at 7 and 11 are

```math
\begin{aligned}
a&=208+40[t\equiv1\bmod2]+200[t\equiv1\bmod4]+200[j=j_*],\\[2pt]
b&=1+[t\equiv0\bmod2]+[t\equiv i\bmod8]+[j\equiv0\bmod3]+[j=u],\\[2pt]
c&=2+[t\equiv q\bmod4]+[j\equiv y\bmod3]
+[j\equiv e\bmod3][t\equiv h\bmod2]+[\mathrm I][t\equiv3\bmod16].
\end{aligned}
```

Thus $a\le648$, $b\le5$ and $c\le6$. Keep the rectangle at 462 and the [five-condition rule at 7](../thirdX/README.md#counting-the-fifth-individual-condition-at-7), with the full multiplicity of the pair 70 and 210 for mixed prices. Charge 336 at its required address in $R_1$ on the half of 28, without marking its eighth. For 396 impose $4+6h$ modulo 12. Do not prescribe the thirds of 198 and 396 or the ninth of 378 in the price maxima.

Use the [two unions with a variable ternary discount](../end0BCDV/README.md#where-the-excess-discount-goes). On tests in $R_1$ entirely within half $h$ merge 396 into 198 if $y\ne e$. On tests in $R_1$ merge 378 into 126 if $u\not\equiv0\bmod3$. Place the excess discount of the exceptional ninth entirely on the final block where neither union is enlarged. The extra individual contributions from 112 and 352 affect $b,c$ only. The profile of $a$ still has just one exceptional ninth.

For A, I and N use the [first five of the six additional deductions](../end240DX/README.md#six-additional-deductions) at 490, 660, 990, 1050 and 1470 on the original physical cells. Use the actual $a$ in each cell before compression. The required upper bound $a\le800$ holds even on the ninth of 270. Accumulate by half for 660 and take the minimum over the three accumulated sums for 990. Include zero for absence in all five adjusted maxima. In U use only the basic mixed saving at 70, 210 and 330.

## Verification

The [verifier](check.py) uses [eleven integer lists](weights.gz). U has eight indexed by $(q,i,h)$ and A, I and N have one each. Normalize the base, credit and each additional gain separately by the total regional weight, round each down in units of $10^{-15}$ and sum. There are 54,096 regional tests per mode. The least margin at `3BL01001A` is 604088137 in both [fast mode](fast.txt) and [signed mode](signed.txt). This excludes every remaining position. Removing a redundant class at 240 would give the excluded case of absence, proving the assertion about private points.

The [audit](audit.py) checks [1,296 placements before the split, 14,319,760 projected addresses and 954,252 physical cells](audit.txt) with multiplicity. For the 152 cell types used in the five extra deductions it integrates all 32 subsets of increments. The [price review](review.py) checks [163,889 union prices and 9,306 clipped prices](review.txt) by direct integration. They equal the direct ceiling or exceed it by one unit of $10^{-16}$.

Use the [external inputs and evaluators](../even420V/README.md#verification) from this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~

## Combined replay

After [the earlier restrictions through 112 and 330](../end0DDV/README.md#combined-replay), the [replay](replay.py) covers the four steps for 240. The [short check](check.txt) reconstructs the cases and checks the recorded arithmetic. The full command executes the verifiers, physical audits and price integrations in separate processes and compares all 16 transcripts byte for byte.

| Step | Comparisons | Regional tests per mode |
|---|---:|---:|
| [198, 336, 378, 462](../small240X/README.md) | 26 | 3,806 |
| [240, 396, 400](../zone240X/README.md) | 28 | 3,528 |
| [270 with 30](../end240DX/README.md) | 242 | 37,010 |
| 270 with 42 | 455 | 54,096 |
| Total | 751 | 98,440 |

~~~sh
python3 -B replay.py | diff -u check.txt -
python3 -B replay.py --parallel 4 --full "$NOTE25" "$UPDATE"
~~~
