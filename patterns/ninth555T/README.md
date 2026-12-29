# Keeping the ninth of 378 when 210 and 270 lie with 30

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), [geometry `555T`](../loss0100/README.md#geometry) and word `0101100`. Write $R_0,R_1$ for the original progressions modulo 6 containing 30 and 42. **If 210 and 270 are in $R_0$, at least one of 40, 60 and 100 agrees with 28 modulo 4.**

We prove the assertion by excluding the opposite binary orientation `111`. Here and below a binary comparison with 28 is made on the original odd parity. In the [transformed regions](../routes389/README.md#proof) let $z=0,1$ label the two large progressions. They have full width and all 81 rows in this geometry. Use

$$
q=\lfloor x/2\rfloor\bmod8,\qquad j=\lfloor x/3\rfloor\bmod9.
$$

Put 28 on even $q$, 40 on $q\equiv1\bmod4$, and both 60 and 100 on odd $q$. Put 270 on $j=0$ in region 0, and 126 on $j\equiv0\bmod3$ in region 1. These permutations within binary and ternary prefixes are independent.

## Positions

By [the first placement](../pin210L/README.md), [location of 126](../loc126L/README.md), [location of 420](../odd420L/README.md), [three classes at 11](../three11L/README.md) and [the last placements](../chain462L/README.md), use the following charges.

| Region | Labels |
|---|---|
| Both large regions | 10, 22, 28, 40, 70, 88, 100, 250 |
| 0 | 30, 150, 210, 270 |
| 1 | 42, 60, 66, 126, 198, 330, 378, 396, 462 |
| Either large region | 420 |

[112 is necessary](../overlapL/README.md). Allow either parity. For a test string `eoaht`, the first two places specify the quarter of 88 and eighth of 112.

* If 112 has small parity, use `49`. If it has odd $q$ on the large parity, put it on 1 or 3 according to its quarter, giving `41` or `43`. Here `4` leaves the quarter of 88 free.
* If 112 has even $q$ on the large parity, exchange the two quarters in the half of 28 as needed and permute the two eighths in its quarter. This puts 112 on 0 while preserving the quarter of 40. For 88 use `00` or `20` for quarters 0 and 2, and `60` for either odd quarter.

For `00` and `20` use the third $a$ of 198, the binary half $h$ and the third $t$ of 396. Normalize $a$ to 0 or 1 by exchanging the two thirds other than that of 126. Use both values of $h$ and all three values of $t$. For the other prefixes `323` omits these three restrictions. The ninth $k$ of 378 may be taken to be 0, 1 or 2 by permuting ninths within each third of region 1. No relation to the ninth of 270 in the other region is assumed.

## Physical estimates

In thousandths at 5 and in counts of single digits at 7 and 11, use the following bounds. Write $I_m$ for the indicator at the specified binary or ternary address, within the relevant large region. For 112 this is $[q=o]$. For 88 use $[q\bmod4=e]$, so that both `4` and `6` give zero. In region 1 use $I_{198}=[j\bmod3=a]$ and $I_{396}=[q\bmod2=h][j\bmod3=t]$. The omitted suffix gives zero in both.

$$
L=208+240[z=0]+40[q\text{ odd}]+200[q\bmod4=1]+200[z=1][q\text{ odd}]+200[z=0][j=0].
$$

$$
b=[q\text{ even}]+I_{112}+[z=1]\big(1+[j\bmod3=0]+[j=k]\big),
$$

$$
c=1+I_{88}+[z=1]\big(1+I_{198}+I_{396}\big).
$$

The first line uses 10 and 250, 30 and 150, 100, 40, 60 and 270. The second uses 28, 112, 42, 126 and 378, and the third uses 22, 88, 66, 198 and 396. Every mixed label remains in the price order even where a physical term is omitted.

Let $H,U,V$ be the [three discounts](../strong250/README.md#three-discounts-at-once) at the lengths $L/1000,b/7,c/11$. Use the [intersection lemma](../pair555T/product.md) at the same physical cell with $n=2-z$ targets from 70 and 210, and $m=z$ from 330. Subtract the lemma's saving before compressing the ordinary mixed bound. Each eligible pair $(q,j)$ has mass $1/432$. Take the minimum **sum** of these savings over $k$ separately for each test.

For the high and pure bounds apply the [common digit argument](../more198Z/README.md#the-common-digit-at-five). By [the separation at 40](../quarterGL/README.md), the common digit $G$ of 70 and 210 modulo 5 differs from 10, 30, 40 and 60. At most $d_*=2+[z=1][q\text{ even}]$ digits other than $G$ remain. In region 0 use 10 and 30. In region 1 use 10 and, on its half, 60. Each second deletion differs from 10 by its private point. The joint saving at ranks zero of 5 and 7 is therefore

$$
J=(1-H-d_*v_5)_+\big(h_7((b+2-z)/7)-U\big),
$$

with $v_p,\alpha_p,h_p$ as in the two cited arguments. The high factors use the usual relative weights $1-H/\alpha_5,1-U/\alpha_7,1-V/\alpha_{11}$ at rank zero and one elsewhere. Subtract $J/(\alpha_5\alpha_7)$ from the product at joint rank zero before multiplying by the factor for 11. When a denominator vanishes use one for that axis and omit the zero correction. The pure factor is $((1-H)(1-U)-J)(1-V)$. These estimates use the same individual deletions as the pair lemma. The joint saving is applied only to the high and pure bounds.

## Compression and verification

Follow [sorting on retained rows](../strong250/README.md#sorting-on-retained-rows) for each whole, half or quarter test. For each binary band the high factor on the inner 27 rows is the largest of the nine values, and on the outer 54 rows it is the average of the smallest six. The three largest values need not agree. Replacing all three by their maximum bounds every inner prefix sum and also the total. For a pure label use the mean of the largest compatible binary weights in each ninth. Use the maximum of these means when 9 divides the modulus and their average otherwise. Maximize the resulting factors separately over $k$. The mixed discount at 5 is independent of $k$ and uses the smallest band discount inside and the average of the six largest outside. The three smallest agree since only one ninth can change this discount.

Use [binary assignment and increment bounds](../quarters0100/README.md) with the original small-region prices. The [verifier](check.py) uses the price and summation routines of `more198Z` with the old rank-one and overlap corrections disabled. The two initial unequal entries of its internal template disable those corrections. All physical positions come from the functions here. The check adds the separately rounded down intersection saving to the rounded down base margin, both in units of $10^{-15}$ after normalization.

The [audit](audit.txt) covers $4\cdot9\cdot3\cdot2\cdot3\cdot9=5832$ nominal choices. The twelve `00` evaluations use the same multipliers from `00102.gz`, with all discounts recalculated. There are 17 files, 28 evaluations and 2,760 regional test occurrences. The minimum floors are **5577885023** and **5577885024** in the [fast](fast.txt) and [signed](signed.txt) runs. In `00101` the first base margin is negative, and the intersection saving is essential to this certificate. All final floors are positive, contradicting a cover.

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), then run here.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
