# The class at 270 follows 30 in 555T

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `555T`](../loss0100/README.md#geometry). Let $R_0,R_1$ be the original progressions modulo 6 containing the classes at 30 and 42, respectively.

**The class at 270 has a private point in $R_0$ and its residue differs from 30 modulo 5.**

## Proof

We use the [necessary odd class at 88](../finish0103/README.md) whenever its physical length is counted.

By [the odd residue and private point at 270](../odd270T/README.md), it suffices to exclude 270 in $R_1$. With 420 in $R_0$ this has [already been done](../finish270/README.md). With 420 in $R_1$, the odd residue proof shows that for 270 to be in $R_1$, the class at 420 must agree with 60 modulo 4 and 198 must lie in $R_1$. Suppose this happens.

Use the same [physical lengths as in the odd residue proof](../odd270T/README.md#proof) with the half $h=1$ of 420 and $y=0,1$ for the ninth of 270 according as it meets the third of 126 or misses it. File `A` excludes 330 outside $R_1$, including absence. It imposes no placement at 112 and allows 88 anywhere on the large parity.

Use now [the half of 112](../opp420/README.md). Put 112 on eighth 0 by permuting quarters on the half of 28 and eighths within its quarter. This preserves the quarter of 40 on the opposite half. The quarter $e$ of 88 can be any of 0, 1, 2 and 3. File $e$ fixes that quarter and retains 330 in region 1. Increase the physical lengths at 7 and 11 by $[q=0]/7$ and $[q\bmod4=e]/11$ respectively. No physical input from 198 or 330 is needed.

In all five files, there are $1+z+z[q\text{ odd}]$ targets at 7 on the common digit at 5. Their count plus the compulsory count at 7 is at most six. Use the same joint widths as before. Use ordinary mixed prices, without any mixed credit. The [verifier](check.py) evaluates each file separately at both values of $y$.

The [audit](audit.txt) checks 432 nominal choices for the last four files before symmetry, all 544 address projections per file and 70,308 physical entries with all nine ninths of 270. The five files contain 684 regional tests, for 1,368 evaluations. The minimum normalized floors are 5754292064 and 5754292065 in the [fast](fast.txt) and [signed](signed.txt) calculations respectively, in units of $10^{-15}$. Each is positive. This contradicts the nonpositive comparison required of a cover.

Thus 270 lies in $R_0$. Agreement with 30 modulo 5 would put 270 inside 30, contradicting the private point. The placements of 198 and 330 used in this argument were only under the assumption that 270 lies in $R_1$.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), then run in this directory with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
