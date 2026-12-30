# A compulsory odd class at 250 in orientation 111

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Consider a finite covering of the integers by single residue classes $a_m\bmod m$ at distinct moduli $m=p-1$ for primes $p\ge5$. Assume [the twelve-pair frame in case 389](../trim88/README.md#conditional-theorem) and [the numerical and high-stage estimates of Sergio Pérez](../high389/README.md). Work in word `0100100`, [geometry `555T`](../loss0100/README.md#geometry) and [orientation `111`](../halve70/README.md#eight-comparisons-per-geometry), so 40, 60 and 100 use the half opposite to 28. Write $R_0,R_1$ for the progressions modulo 6 containing the classes at 30 and 42 respectively. Suppose 150 lies in $R_0$ and 210 in $R_1$.

**The class at 250 occurs with odd residue and has a private point.** A private point belongs only to its own class in the full covering. No assumption on the placement of 112 or 270 is required.

The [exchange with 750](exchange.md) gives a further restriction when the uncovered part of 250 after removing both labels is confined to one progression.

## Exhaustion of the alternatives

Suppose 250 has even residue or is absent. Use the [single-digit theorem](../markLeftFV/README.md#conditional-theorem). Both 70 and 210 use the digit of 60 modulo 5 and differ modulo 7. Both 280 and 420 have odd residues. Use the [transformed coordinates](../routes389/README.md#proof) in which original odd residues have even addresses, and write $H$ for the half of 28.

1. The [first five placements](../small250V/README.md) force 270 into $R_0$ or $R_1$, put 112 on $H$, give 240 an odd residue and put 330 and 378 in $R_1$. Here 270 has a private point. In $R_1$ distinguish B and C according as 270 is on or off the third of 126. In $R_0$ the digits of 10 and 30 would cover 270. Call the digits of 40 and 60 together D, and the common digit of 100 and 150 F.
2. The [39 simultaneous restrictions](../markSmall60V/README.md) exclude quarter 1 of 88. Normalize the quarter of 88 and eighth of 112 to $(0,0),(0,2)$ or $(3,0)$ by the permutations in that proof. Crossing these pairs with B, C, D, F gives twelve tags. The first and last characters are the two binary coordinates. The character S records the assumption on 250.
3. By [separation](../same112DV/README.md), 336 is on an eighth of $H$ different from that of 112. In this step the three nonpositive initial comparisons are settled separately [for B and C](../same112DV/dual180.md) and [for D](../closeSameDV/README.md). Use only the resulting separation, discarding the additional restrictions derived under coincidence.
4. Force [198 and 462 into the progression of 42](../bothDV/README.md). Exclude [`3FS0`](../end3FS0/README.md), then put [180 in the progression of 30 on the half of 28](../leftDV/README.md) in all eleven remaining tags.
5. The [eight comparisons in quarter 0](../end0BF/README.md) exclude `0BS0`, `0BS2`, `0CS0`, `0CS2`, `0FS0` and `0FS2`. The [comparisons in quarter 3](../end3BC/README.md) exclude `3BS0` and `3CS0`.

Only `0DS0`, `0DS2` and `3DS0` remain. The next comparison treats both digits in D together, independently of [the shorter argument for the digit of 60](../no60DV/README.md).

## The 108 final comparisons

In $R_0$ put the ninth of 270 at 0. Take the third $u$ of 180 at 0 or 1. The other third off the ninth of 270 gives the same choice by exchanging the two thirds with their descendants. The branches of the ternary tree over $R_1$ are independent. There fix the third of 126 at 0 and keep all three choices for the third of 198. No prescribed address in the [support table](../markSmall60V/support.txt) uses a ternary digit beyond the region.

Let $h$ denote the eighth of 112. For each of the three tags take the quarter $q$ of 280, the eighth $i$ of 336 and the address $r$ of 420 modulo 12. The domain is

```math
u\in\{0,1\},\quad q\in\{0,2\},\quad
i\in\{0,2,4,6\}\setminus\{h\},\quad r\in\{0,4,10\}.
```

Bind the prices to these choices and to address 0 modulo 12 at 180 and 4 modulo 6 at 198 and 462. Keep the 39 restrictions. Apply the [joint marks of 280, 336, 420 and 462](../batch420DV/README.md#proof) and the [intersection saving and three-way envelope in region 1](../end3BC/README.md#proof). The latter uses 70 and 210 together and 330, while 198 contributes to the count at 11 in the chosen third. Take the minimum saving and componentwise maximum high and pure coefficients over the three choices. Only the individual lengths at 5 affect the mixed bands, which agree across the choices.

### When 180 and 270 meet

In $R_0$ retain the [deletion of 270 in quarter 1 for D](../leftCommon40V/README.md#lengths-in-the-progression-of-30) and [the clipped prices there](../small280V/README.md#clipping-on-quarter-1-of-region-0). In that quarter one of 40 and 60 covers 270. On $H$ no such deletion is made. Write $t$ for the binary sixteenth and $j$ for the ternary ninth. On $H$ the individual length at 5 in thousandths is

```math
a=440+200\,\mathbf{1}_{j=0}+200\,\mathbf{1}_{j\equiv u\bmod3}.
```

Indeed 10, 30 and 150 contribute 440, while 270 and 180 add their lengths on a ninth and a third respectively. The count is valid also for repetitions by [the individual length construction](../six/events.md#suppression-order-and-events). In particular no relation between the two digits at 5 is imposed.

If $a\le640$ use the preceding coefficients. At $a=840$ write $d/1000,e/1000,f/1000$ for the caps at 5, 7 and 11. Put $v_p=1/(p(1-\delta_p))$ for cap $\delta_p$. The [selected mass](../left112T/README.md#a-smaller-pure-coefficient-and-a-zero-measure) at 5 is at most $160/(1000-d)=4v_5/5$. For the high comparison retain the upper bound $v_5$, giving zero width at rank zero of 5. At positive ranks of 5 retain the separate factors for the individual counts $b,c$ at 7 and 11.

Each enlarged event for 70 and the active marks among 280 and 420 has capacity $v_5$, hence can be the whole selected space. Write $p$ for the number of these additional marks. We have $b+1+p\le5$ and $c\le2$. Thus the pure coefficient is at most

```math
\frac{160}{1000-d}\min(1,(7-b-1-p)v_7)\min(1,(11-c)v_{11}).
```

All these operations precede sorting. The mixed calculation keeps the nominal labels. It takes no new singleton credit on $H$.

### Integer margins

Use [30 lists of integer weights](weights.gz). Each list works for both choices of $u$. In the two tags beginning with 0 switch lists when $r=10$. In `3DS0` keep one list per pair $(q,i)$ for all three addresses. Recompute the prices and all coefficients for every case.

Add the singleton credit in $R_0$ and the mixed intersection saving in $R_1$, each rounded down separately after weighting and normalization, to the base lower bound. Every resulting margin is positive. The minima in units of $10^{-15}$ are

| Tag | Tests with multiplicity | [Fast](fast.txt) | [Signed](signed.txt) |
|---|---:|---:|---:|
| `0DS0` | 4,502 | 3385113754 | 3385113754 |
| `0DS2` | 4,550 | 4621039499 | 4621039499 |
| `3DS0` | 4,848 | 232951779 | 232951780 |

The least occurs at `3DS0` with $(u,q,i,r)=(0,2,4,10)$. Each margin contradicts the required nonpositive bound. This exhausts the twelve tags and proves the parity and presence of 250. Deleting a redundant 250 would give the excluded absence while preserving all hypotheses, proving the private point assertion.

## Verification

The [verifier](check.py) uses 13,900 regional tests. Its [audit](audit.py) checks [3,398,976 address projections and 562,104 physical cells](audit.txt) with multiplicity, including 49 distinct saturated profiles. A [literal integration](review.py) checks [133,386 prices](review.txt) over 258 clipped tests. All are upper bounds, 16,628 of them rounded one unit above the direct ceiling.

The [combined driver](replay.py) covers the [twelve blocks](check.txt) after the [single-digit theorem](../markLeftFV/README.md#combined-replay). It counts 294 comparisons and 36,304 regional tests per arithmetic mode, including the three comparisons that require further splits. Its default mode checks transcript counts, margin sums and exhaustion of the tags. The full mode recomputes the three supporting tables before using them and compares the transcripts byte for byte. The earlier theorem has its own replay. Neither driver verifies the external estimates.

With [the input files and compiled evaluators](../grouped40V/README.md#verification), run in this directory with assertions enabled.

~~~sh
python3 -B replay.py | diff -u check.txt -
python3 -Bu replay.py --full "$NOTE25" "$UPDATE" --parallel 4
~~~

For just the final comparisons and audits, after regenerating the supporting tables, run

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --fast | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
