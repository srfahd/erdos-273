# Excluding even 112 by two unions in the other progression

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the single-digit theorem](../markLeftFV/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42.

**The class at 112 has odd residue and lies on the half of 28.**

By [the half restriction](../half112DV/README.md), 112 occurs, with the asserted location if odd. Suppose instead it has even residue. By [the location theorem for 270 and 88](../end0BCDV/README.md), 270 lies in $R_0$ and 88 lies on the half of 28. Together with [the eight compulsory placements](../even112DV/README.md), these leave only the tags `0DL9` and `0FL9` up to symmetry. We exclude both.

## Physical counts and normalization

Use the [S comparison and small parity restrictions at 432, 576 and 1152](../restore112DV/README.md#three-comparisons) and the [location of 396](../loc396DV/README.md). Write $x=2t$ on the transformed large parity and $x\equiv1+3j\bmod27$ in $R_1$. As in [the two-union comparison](../end0BCDV/README.md#the-112-comparisons), normalize the quarter of 88 to 0 and the third of 126 to 0. Keep the [normalization of 270](../small280V/README.md#cases-and-individual-counts) on ninth 0 in $R_0$.

Use tags `0DL9yueh` and `0FL9yueh`. The third of 198 is $y$, the ninth of 378 is $u$, and the third and half of 396 are $e,h$. Exchange thirds 1 and 2 in $R_1$ if necessary, transporting 378 and all finer classes together. This gives five possibilities $00,10,01,11,12$ for $(e,y)$. Inside the third of 378 permute sibling ninths to put that class on the first ninth of its third, so $u=0,1,2$. This works for both tags because 270 is in the other progression. Together with $h=0,1$ there are thirty possibilities in each tag. Restrict 396 to transformed residue $4+6h$ modulo 12 and allow 198 and 378 all their price addresses in $R_1$.

Use the same [physical counts](../end0BCDV/README.md#the-112-comparisons) at 7 and 11. Thus

```math
\begin{aligned}
b&=1+[t\equiv0\bmod2]+[j\equiv0\bmod3]+[j=u],\\[2pt]
c&=2+[t\equiv0\bmod4]+[j\equiv y\bmod3]+[j\equiv e\bmod3][t\equiv h\bmod2].
\end{aligned}
```

Here $b\le4$ and $c\le5$. At 5 the compulsory length in thousandths is

```math
208+40[t\equiv1\bmod2]+200[t\equiv1\bmod4].
```

It does not depend on $j$. Retain the [high and pure comparison with the rectangle of 462](../markRightFV/README.md#the-rectangle-of-462) and the [mixed intersection saving](../thirdX/README.md#counting-the-fifth-individual-condition-at-7) with 70, 210 and 330. Take this saving once on the physical cells before any compression.

## Mixed prices in the two progressions

In $R_0$ use [the singleton credits and clipped prefix for the two digits](../small280V/README.md#clipping-on-quarter-1-of-region-0). In D, 270 has the digit of 40 or 60 and is deleted on its ninth in quarter 1. In F it has the digit of 100 and 150. Use the same deletions as in the S comparison in both cases. In a test lying wholly in quarter 1 the prefix is

```math
10,\ 30,\ 40,\ 60,\ 100,\ 150,\ 250,\ 270.
```

The residual width before 270 is 112 thousandths. Apply the clipped prices to the optional labels with weights $72/160$ and $88/160$ at minimum exponents 1 and 2 respectively at 5.

In $R_1$ use [simultaneous compression with constant discount](../doubleX/README.md#simultaneous-compression). When $y\ne e$ and the whole test is in half $h$, merge 198 and 396 at index 198. When $u\ne0$, merge 126 and 378 at index 126. Each union has disjoint ternary supports and both constituents cover the whole binary width of the test. The two discount bands agree since the compulsory individual length at 5 is constant in the ternary direction.

Move absorbed labels to the end of the price order and give them zero price. With $P_{ab}$ the price vector for ternary depths $a,b$ at indices 198 and 126 in the resulting order, use the following means.

| Union | Mixed prices |
|---|---|
| 198 and 396 | $(P_{22}+P_{12})/2$ |
| 126 and 378 | $(5P_{22}+P_{21})/6$ |
| Both | $(3P_{22}+2P_{12}+P_{11})/6$ |

With neither union keep the original price vector. Round each vector upwards before rounding the mean upwards. With both unions the first three ninths agree in all three vectors. In the outer six ninths there are three with neither extension, two with the extension at 11 alone and one with both. This calculation applies at each prefix, hence to the successive differences. It is the constant-band case of the [two-union evaluator](../end0BCDV/README.md#where-the-excess-discount-goes).

All sixty comparisons have positive margin. This excludes even 112.

## Verification

The [verifier](check.py) uses [two integer lists](weights.gz), one for each half of 396, across both cases. It checks 6,990 regional tests with multiplicity per mode. Divide the base and credit separately by total regional weight, round each down in units of $10^{-15}$ and sum. The smallest sum occurs at `0DL91010` and equals 1488862161 in both [fast](fast.txt) and [signed](signed.txt) arithmetic.

The [audit](audit.py) checks [324 placements, 1,888,320 projected addresses and 127,440 physical cells](audit.txt) together with equality of the two bands in $R_1$. The [price review](review.py) checks [51,183 combined and 517 clipped prices](review.txt) by direct integration. Of these, 698 combined and 147 clipped prices exceed the direct ceiling by one unit of $10^{-16}$. All others equal it.

Reproduce [the location theorem](../end0BCDV/README.md#verification) first. Use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~

## Combined replay

After [the single-digit theorem and the parities at 280 and 420](../markLeftFV/README.md#combined-replay), the [replay](replay.py) covers the intermediate restrictions and the complete split at 112. It includes the earlier 15 comparisons from [the five placements](../small250V/README.md), so do not add this total to that of the parity theorem for 250 without allowing for duplication. The following counts are per mode and include multiplicity.

| Step | Comparisons | Regional tests |
|---|---:|---:|
| [Small 250](../small250V/README.md), [exterior 270](../exterior60V/README.md), [the associated parity test](../parity60V/README.md), [420](../quarter420DV/README.md) and [112](../half112DV/README.md) | 129 | 13,456 |
| [Eight positions](../even112DV/README.md) and [restoration](../restore112DV/README.md) | 76 | 7,883 |
| [Location of 396](../loc396DV/README.md) | 8 | 500 |
| [3F](../slot336DV/README.md), [3D](../gain112DV/README.md), [3B and 3C](../end3BCDV/README.md) | 25 | 3,134 |
| [0B and 0C](../end0BCDV/README.md), 0D and 0F | 172 | 20,374 |
| Total for 112 | 410 | 45,347 |
| Optional [location of 330](../odd330X/README.md) | 32 | 3,966 |

The short command checks the [recorded tables](check.txt) and coverage of the eight cases. The full command executes the verifiers and their audits in separate processes, checking 59 transcripts byte for byte with the optional block included.

~~~sh
python3 -B replay.py --with-330 | diff -u check.txt -
python3 -B replay.py --with-330 --full "$NOTE25" "$UPDATE" --parallel 4
~~~
