# Locating 250 in the distinct-digit case

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem), the word `0100100` and [geometry `555T`](../loss0100/README.md#geometry). Let $R_0,R_1$ be the original progressions modulo 6 containing the classes at 30 and 42, respectively. Suppose 150 lies in $R_0$, 210 lies in $R_1$ and the digits of 70 and 210 at 5 are distinct. Use the [orientation bits](../halve70/README.md#eight-comparisons-per-geometry) $s,h,p$ of 40, 60 and 100 relative to 28.

**If $s=p=1$, the class at 250 occurs, is odd and has a private point.** The conclusion covers orientations `101` and `111`. There is no assumption on the positions of 180, 280, 330, 396 or 420.

## Five comparisons per orientation

The [distinct-digit comparison](../union126/README.md) puts 126 in $R_1$. Suppose 250 is absent or even. Assign a nominal small destination to any absent class among 198, 250 and 270. Use the [transformed regions](../routes389/README.md#proof) with binary eighth $q$ and ternary ninth $j$. Normalize the third of 126 to $j\equiv0\bmod3$ in region 1.

| Case | 198 | 270 | Compulsory ninth of 270 |
|---|---|---|---|
| A | Outside region 1 | Free | None |
| S | Region 1 | Small region | None |
| L | Region 1 | Region 0 | $j=0$ |
| B | Region 1 | Region 1, same third as 126 | $j=0$ |
| C | Region 1 | Region 1, different third from 126 | $j=1$ |

The numbering just permutes thirds and ninths within a third. The mixed prices retain the region restrictions in the table and forget the finer locations of 126 and 270. In A we do not use 270 in the lower bounds. The table imposes no choice of third for 198. An inactive 270 with no trace on the free grid can be given a small destination.

Use the same [physical lengths as before](../union126/README.md#proof), adding $1/7$ to $b$ on the third of 126 and $1/5$ to $a$ on the indicated ninth of 270 in L, B and C. Explicitly, in large region $z$ use

```math
\begin{aligned}
1000a &= 200+240[z=0]+40[q\text{ odd}]+200[q\equiv1\bmod4]\\[1pt]
      &\quad +200[z=0][q\equiv h\bmod2]+200[\text{indicated ninth}],\\[1pt]
7b &=[q\text{ even}]+z(1+[3\mid j]),\qquad 11c=1+z .
\end{aligned}
```

Keep the previous high and pure bounds and the ordinary mixed price in region 0. For the [singleton excess](../rows180/README.md#the-physical-lengths) use only $`\gamma_5(a-1)_+`$. It is nonzero only in `111L`, in region 0 at $j=0$ and $q=1,5$. Both cells have $1000a=1080$ and measure $1/432$ each. The stronger overlap correction and the mixed intersection credit are both disabled.

## The union across ninths

In region 1 retain the [enlarged union](../other0100/README.md#enlarged-union-in-region-1) on the digits of 70 and 210. Set $U=1-H_5(a)$, $v=\gamma_5/5$, $T=\min(U,2v)$. At rank zero of 5 the two costs $C,C^+$, before and after the additional condition at 7, occur with coefficients $U-T,T-v$ respectively. Each coefficient is nonnegative and nondecreasing in $U$. The positive ranks keep their [usual union prices](../unionR1L/README.md#union-in-region-1).

In B and C the distribution of $U$ can depend on the ternary row. Apply [level set sorting](../loss0100/README.md#sorting-the-discount) to each product separately. In each row sort the larger coefficients into the inner binary ranks. Then, at each binary position, put the larger coefficients into the inner ternary ranks. This second sorting is valid by the same level set argument, since each cost is nonnegative, increasing and supermodular in the optional labels. Eight ninths are identical after the first sort. The extra length from 270 in the remaining ninth can only decrease the sorted coefficients, entry by entry. Hence, as in the [one-ninth comparison](../row270/README.md#one-ternary-row-in-nine), the exceptional values go to the outermost ninth. This lies within the strip of exact ternary rank 1, where the compressed list is constant in the ternary direction. Average over those outer six ninths and keep the ordinary value on the inner three ninths.

Equivalently, on each binary rank the computation subtracts the mean of $1-T$ times $C^+$ and adds the mean of $U-T$ times $C$, starting from the undiscounted rank-zero term $(1-v)C^+$. The preceding ordering places the **smaller** values of $1-T$ on the inner ranks and the **larger** values of $U-T$ there. The two strips have the same ordering for all the labels. Use [the binary and ternary compression](../octQ0/README.md#tests-at-depth-four) on the resulting tests.

## Verification

The [verifier](check.py) uses the [two-digit price implementation](../unionR1L/check.py) with these strip averages. The [audit](audit.txt) checks 314,720 residue projections and 32,868 physical cells with multiplicity. It independently sorts each physical binary position over the nine rows before averaging and recomputes the excess in `111L`. The ten comparisons contain 1,006 tests, 998 shape records, 1,383 increment inequalities and 876 slope records. The minimum normalized floors in units of $10^{-15}$ are 185415341 in the [fast replay](fast.txt) and 185415345 in the [signed replay](signed.txt), both in `101L`. Each positive comparison contradicts coverage. Deleting a redundant 250 would give the excluded case of absence and preserve the hypotheses, proving the private point assertion.

Use the [external inputs](../choice389/README.md#replay) and [ordinary price evaluators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
