# An odd residue at 250 in 555T for 0101100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `555T`](../loss0100/README.md#geometry). **The class at 250 occurs with odd residue and has a private point.**

Suppose 250 is absent or has even residue. By [the first-rank comparison](../stripG/README.md) the class at 100 has digit different from the common digit $G$ of 70 and 210 modulo 5. This leaves `NG-A` of [the comparison at 100](../caseB555T/README.md). Use its coordinates $q,j$ and [orientation 111](../side555T/README.md). By [the location results in this branch](../need126L/README.md), charge the following labels.

| Large region | Classes |
|---|---|
| Both | 10, 22, 28, 40, 70, 88, 100, 112 |
| 0 | 30, 150 |
| 1 | 42, 60, 66, 126, 198, 210, 330, 336, 378, 396, 462 |

Allow 250 a small destination. In particular there is no restriction on 180 or 420.

## Order of the comparisons

In each test take 126 on the first third of region 1. Take 378 on ninth $k$ of this region, maximizing the bounds over $k$ as described below.

1. In `P` suppose 270 lies outside region 0 or is missing. In `X1` and `X3` suppose 88 lies on quarter 1 or 3 respectively and leave 270 free. Leave the eighth of 112 free in all three. Use no physical input from 198, 270 or 396. The three positive margins force 270 into region 0 and 88 onto the half of 28.
2. Now take 270 on ninth zero in region 0. For odd $q$ at 112 choose its eighth $o=1$ or $3$ according to its quarter. The files `41323` and `43323` leave 88, 198 and 396 free within the regions of the table.
3. For even $q$ at 112 exchange the two quarters in the half of 28 if needed, then exchange the two eighths in its quarter if needed. This puts 112 on $o=0$ without moving the quarter of 40. The quarter $e$ of 88 is now 0 or 2. These permutations preserve the binary congruence partitions. The remaining files are named `eoaht`. If 396 has odd $q$, use `00313` or `20313` and omit the extra physical terms from 198 and 396. Otherwise $h=0$ is the half of 396. Exchange the two thirds other than that of 126 so the third $a$ of 198 is 0 or 1. Take every third $t$ of 396. The twelve files cover all these choices.

The unmarked choices in a filename use 4 for a free quarter, 3 for a free third and 2 for a free half. The internal codes for the first three tests are `48323`, `18323` and `38323`, with 8 for a free eighth. Binary address restrictions on 88, 112 and 396 are also used in the mixed comparison. Only region restrictions are applied to ternary addresses there.

## Physical lengths and corrections

Let $z=0,1$ be the large region. Measure the compulsory lengths at 5, 7 and 11 by $L/1000,b/7,c/11$. Use

```math
\begin{aligned}
L&=200+240[z=0]+40[q\text{ odd}]+200[q\bmod4=1]\\[1pt]
 &\qquad+200[z=1][q\text{ odd}]+200[o<8][z=0][j=0],\\[1pt]
b&=[q\text{ even}]+[q=o]+z(1+[3\mid j]+[j=k]),\\[1pt]
c&=1+[q\bmod4=e]+z(1+[j\bmod3=a]+[q\bmod2=h][j\bmod3=t]).
\end{aligned}
```

At 5 these count 10, 30, 150, 100, 40, 60 and where applicable 270. At 7 use 28, 112, 42, 126 and 378, and at 11 use 22, 88, 66, 198 and 396. The large regions have all 81 rows. No ninth restrictions in one region affect the other.

Write $H,U,V$ for the [three capped discounts](../strong250/README.md#three-discounts-at-once) and $v_5=\gamma_5/5$. Use the [NG bound off the common digit](../caseB555T/README.md#joint-width-at-5-and-7)

$$
M=\min(1-H,(2+[z=1][q\text{ even}]-[q\bmod4=1]-[q\bmod4=3]/5)v_5).
$$

On $G$ there are $1+z$ additional individual conditions at 7. Use the high and pure correction

$$
J=(1-H-M)(H_7(\min(6,b+1+z)/7)-U).
$$

The truncation at six keeps the positive-rank width at 7 available. This is relevant when all five compulsory labels at 7 apply and both targets are present.

For the first three comparisons use no additional mixed credit. In the remaining sixteen, apply [the intersection lemma](../pair555T/product.md) with $n=1+z$ targets from 70 and 210, and $m=z$ from 330. Use its saving $(1-H)UV+VA+UC$ before compression. In $A$ use the **uncapped** function $h_7$ as in that lemma. The starting count $b$ is at most five, and the final argument $(b+n)/7$ is at most one. The cap used for $J$ concerns the high and pure bounds only.

Follow [the compression on ninths](../ninth555T/README.md#compression-and-verification). Take $k=0,1,2$ since the ninths within each third in region 1 can be permuted. Maximize the high and pure factors separately and take the minimum total intersection credit over $k$ for each regional test. The mixed discount at 5 is independent of $k$. Each physical cell has mass $1/432$. Use ordinary small-region prices and the [binary assignment and increment bounds](../quarters0100/README.md).

## Verification

The [verifier](check.py) adds the separately rounded down base and credit. The [audit](audit.txt) enumerates 20,736 nominal placements of 270, 88, 112, 198, 396 and 378 after normalizing 126 and, when applicable, the ninth of 270. It checks all 19 files, 2,489 regional tests and 71,370 physical cells including all nine positions of 378 in region 1.

The [fast](fast.txt) and [signed](signed.txt) minimum normalized floors are 3183521664 and 3183521665 in units of $10^{-15}$. Nine files have a negative base margin. For instance `20102` has base −22930415495 and credit 30996212354 in the fast comparison. All totals are strictly positive, contradicting the nonpositive comparison required by a cover. Removing a redundant 250 would give the excluded case of absence. This proves the theorem.

The seven additional locations obtained under the supposition on 250 are used only inside this contradiction. The [conclusion for 126](../need126L/README.md) holds also for odd 250.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), then run here with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
