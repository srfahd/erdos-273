# A compulsory common digit at five when 150 and 210 lie with 30

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and word `0101100`. Use the original coordinates and denote the residue at modulus $m$ by $a_m$. Let $R_0,R_1$ be the progressions of 30 and 42 modulo 6 respectively. Assume 210 is in $R_0$. By [the placement theorem](../pin210L/README.md), 150 also lies there and 250 occurs with odd residue. Then

$$
a_{70}\equiv a_{210}\pmod5,
\qquad a_{70}\not\equiv a_{210}\pmod7 .
$$

Their common digit modulo 5 differs from those of 10 and 30. Indeed 210 [has a private point](../odd210L/README.md). Hence its class cannot meet 10, 30 or 70, since those moduli divide 210. This gives the last claims once agreement modulo 5 is proved.

## Prices before using the digits

Suppose the two digits modulo 5 are distinct. Take the [35 geometries](../loss0100/README.md#geometry) on 108, 162, 486, 96, 192 and 256. By the word and [the parity of 100](../odd100L/README.md), charge 10, 22, 28, 40, 70, 88, 100 and 250 on both large regions. Charge 30, 150 and 210 in region 0, and 42, 60 and 66 in region 1. Leave 126, 180, 198, 270, 330, 352, 396 and all further destinations unrestricted apart from the geometry.

Use the [whole-region comparison with 60 in region 1](../odd150L/README.md#proof) with the added lengths from 150 and 250. In region $z$ let $q$ run through the four binary quarters, $s$ be the quarter of 40, and $h,k$ the halves of 60 and 100. The compulsory lengths at 5 in thousandths are

$$
b=208+240[z=0],
\qquad n_q=b+200[q=s]+200[z=1,\ q\equiv h\pmod2]+40[q\equiv k\pmod2].
$$

For a cap $d/1000$ and fixed $s$ use the [binary rule](../joint0003/README.md#the-binary-calculation) with the following parameters.

$$
H(n)=(\min(800,n)-d)_+/(1000-d),\qquad L=H(b),\qquad D=\tfrac12\min_{h,k}\sum_q H(n_q)-L.
$$

These ordinary discounts are used throughout for high, pure and unlisted costs. Both small regions keep their usual prices.

## The mixed comparison in region 0

For mixed prices in region 0 only, when $d\le448$, **truncate the compulsory length at 600**. Thus with $v=200/(1000-d)$ the physical discounts lie in $[0,1-2v]$. Truncation weakens only the mixed upper bound. The same measure may be used for all comparisons, since the ordinary bound on the total mass at 5 implies the weaker one here.

The sorted truncated lengths are $448,448,488,600$ if $s\equiv k\pmod2$ and $448,488,488,600$ otherwise. Their minimum is 448 and the least possible mean is 496. The binary rule therefore gives

$$
L'=\frac{448-d}{1000-d},\qquad D'=\frac{544-d}{1000-d},
\qquad 0\le L'\le D'\le1-2v.
$$

Apply the [distinct-digit comparison](../digit0000/README.md#mixed-prices-in-region-1) in this region. Both 70 and 210 are active on the whole binary and ternary domain of region 0. Over each of their two distinct digits at 5 they add one condition of length $1/7$ at 7. The union of these two events at 5 has upper mass $2v$. Every other positive-depth event there has upper mass at most $v$. With $C$ the pair loss using labels prime to 5 and $C^+$ the same loss with one such condition added, the rank-zero contribution at discount $u$ is

$$
(1-u-2v)C+v C^+ .
$$

The single extra condition is present on every positive rank. Both rank-zero coefficients are nonnegative for each physical discount and for its two compressed replacements. Only the coefficient of $C$ varies, so sorting uses the same binary argument. Retain the ordinary mixed comparison for all other tests.

## Verification

The [integer calculation](check.py) uses a virtual 7 requirement throughout, subtracting $(1-2v)C^+$ and adding $(1-u-2v)C$ at rank zero with directed rounding. The [rational calculation](confirm.py) uses the explicit union and signed events in the [independent kernel](../digit210/separate.py). It maximizes each remaining charge over all its eligible destinations after weighting.

The [audit](audit.txt) covers all 2,048 nominal assignments and checks the truncated discounts on 3,592 cap and orientation combinations. The 35 files give 64 checks of 1,328 tests including 161 applications of the union comparison, with 4,010 shape records. The [integer replay](replay.txt) and [rational replay](confirm.txt) give minimum normalized floors of 18176272108 and 18176272110 units of $10^{-15}$ in `331D`. Their positivity contradicts the comparison required for a cover.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and run here with assertions enabled. Both main commands accept a final `--fast` after building the [ordinary accelerators](../col88/README.md#reproduction) and [union kernel](../digit210/README.md#exact-checks).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~
