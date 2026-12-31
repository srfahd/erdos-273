# Forty-six support restrictions when 180 lies in the progression of 30

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates in the third deletion theorem](../third70X/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose 270 has even residue and **180 lies in $R_0$**. We call this last choice D.

**Each of the 46 moduli in the [support table](signed.txt) occurs and has a private point.** Each row `m d r1 r2 ...` lists the possible residues modulo $d$ for the class of $m$ in the transformed coordinates specified below. In particular 540 and 660 are excluded from the half of 60 in $R_0$, while 630, 672 and 882 lie in $R_1$. The table puts 576, 1152 and 1296 on the small parity and 400, 490 and 700 on the large parity.

For 540, intersecting the table with the [free grid](../gridDV/README.md#the-small-parity) leaves transformed residues 0, 4, 10 and 11 modulo 12. Indeed all small-side private points are 3 modulo 4.

## Normalization

By [the third deletion theorem](../third70X/README.md) both 180 and 240 use the digit of 40 at 5. The class of 180 lies on the half $H$ of 28 and 240 lies in quarter 3 of the half $K$ of 60. Use [the normalization at 240](../loc240X/README.md#proof) with the following ordering of the last binary exchanges. Write $q,i,h$ for the quarter of 88, eighth of 112 and half of 396. Keep $(q,i)=(0,0),(0,2),(3,0)$ and $h=0,1$. Both 88 and 352 lie in quarter $q$.

On the transformed large parity write $x=2t$. If necessary exchange the two eighths inside quarter 3, carrying all descendants together, so that 240 lies at $t=3$ modulo 8. Its transformed address is 6 modulo 48. This exchange preserves [the earlier restrictions](../supportX60V/signed.txt), including the residues of 576 modulo 48. In case $(q,i,h)=(3,0,1)$, fix the sixteenth $s$ of 352 to 3 or 7 by exchanging siblings inside its eighth. This retains both possible eighths relative to 240. In all other cases use only the quarter restriction and write $s=9$. The seven tags are `qXLihs`.

Keep the third of 180 at 0 in $R_0$. In $R_1$ keep 126 and 378 in third 0, with 378 on ninth 0, and 198 and 396 in third 1. Retain the [intersection calculation in that region](../thirdX/README.md#counting-the-fifth-individual-condition-at-7). When $s$ is 3 or 7 count 352 as an additional individual condition at 11 in that sixteenth on both large regions.

## A second clipped prefix

Use [the physical comparison](../digitX/README.md#overlap-on-the-same-physical-cell) with no singleton deletions. In $R_0$ include 250 and add 200 thousandths each on the third and half of 180 and on the eighth of 240. These additions are disjoint. They do not meet quarter 1, where [the earlier clipping argument](../small280V/README.md#clipping-on-quarter-1-of-region-0) applies. Omit 70 on $K$ since 60 covers it there.

For a test in $R_0$ consisting of eighth 3, the compulsory prefix is

```math
10,\ 30,\ 240,\ 60,\ 100,\ 150,\ 250.
```

All seven conditions are active on the whole test since $240=16\cdot3\cdot5$. The nominal length at 5 is 888 thousandths. At cap $d<800$ the selected mass is at most $112/(1000-d)$. Thus the [clipping lemma](../roofFV/README.md#clipping-lemma) applies as in quarter 1 with 240 in place of 40. For the optional conditions, take the mean of the mixed prices with the exponent at 5 raised to at least 1 or at least 2, using weights $72/160$ and $88/160$ respectively. Round both endpoints and their weighted mean upwards. Keep the pure bounds and use the signed high coefficient at rank zero of 5 equal to $-88/(800-d)$ times the corresponding positive-rank coefficient after sorting. All other tests retain the usual price calculation with the updated physical counts and bands.

## Recovering addresses

In each comparison let $g$ be demand minus all charges, including the intersection credit on the demand side. For an unmarked label $m$ let $f_m(r)$ be its cumulative price at address $r$ modulo $\gcd(144,m)$ and $M_m$ its maximum over the initial addresses. Use the same [recovery argument](../supportX60V/README.md#proof) with scale $S=10^{16}$. A present label requires

```math
Sg+M_m-f_m(r)\le 0.
```

Absence requires $Sg+M_m\le 0$. Neither the compulsory prefixes nor any physical count or credit uses a listed label. Thus its absence can be tested at zero charge in the same orders. The verifier takes the union of surviving addresses over all seven comparisons and reports strict reductions using the least divisors describing those unions. It checks $Sg+M_m>0$ for every reported label in every comparison. Removing a redundant listed class would preserve the hypotheses, giving the private-point claims.

## Verification

The [verifier](check.py) uses [seven integer lists](weights.gz) with 1,165 tests counted with multiplicity. For each comparison `least-absence` is a lower bound for all the listed absence margins divided by the total regional weight, in units of $10^{-15}$. It takes the minimum over all unmarked labels tested with a positive absence margin, including any with unchanged support. Its smallest floor occurs at `3XL017`, with 49742526 in [fast mode](fast.txt) and 49742527 in [signed mode](signed.txt).

The [audit](audit.py) checks [48 transports, 220,304 address projections and 19,476 physical cells](audit.txt), including the signed factors on 43 tests with the prefix at 40 and 30 with the prefix at 240. The [price review](review.py) checks [32,054 individual prices](review.txt) by direct integration on 62 distinct clipped tests.

After reproducing [the original support table](../supportX60V/README.md#verification), use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
