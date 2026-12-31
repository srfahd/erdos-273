# Excluding 270 in the progression of 30 when 88 lies on the half of 28

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to locate 420](../other420Q/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, take the normalized quarter of 88 equal to zero. Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively and $H$ for the half of 28.

**The class at 270 must lie in $R_1$.**

## Binary positions

By [the separation of the two pairs in the progression of 42](../common0Q/README.md), take the normalized tags `0dLiyueh` of [the triple comparison](../tripleDV/README.md#the-688-positions) with $y=e\ne0$ and $3\mid u$. Suppose 270 lies in $R_0$. This gives the eight tags `0dLi101h` with $d$ equal to D or F, $i=0,2$ and $h=0,1$. In transformed coordinates use $x=2t$ on the large parity.

Use [the placement of 420](../other420Q/README.md) in $R_0$ on $H$, so $x\equiv0\bmod12$. At 240 require only [membership in the progression of 30](../half420Q/README.md#proof). Append four digits $p,k,r,f$ to each tag. A 9 leaves that position unspecified subject to its known domain.

* $p$ specifies the quarter $t\bmod4$ of [280](../half280Q/README.md) on $H$.
* $k$ specifies the eighth $t\bmod8$ of [336](../other420Q/README.md) on $H$ in $R_1$.
* $r$ specifies the sixteenth $t\bmod16$ of [352](../half420Q/README.md#proof) in quarter 0.
* $f$ specifies the eighth $t\bmod8$ of [400](../parity400Q/README.md) on the large parity.

Exchange sibling sixteenths to reduce $r$ to 0 or 4. For $i=0$ we may interchange eighths 2 and 6, reducing $k$ to 0, 2 or 4. For $i=2$ we may instead interchange eighths 0 and 4, reducing $r$ to 0 while keeping all four even possibilities for $k$. In either case independently exchange 1 with 5 or 3 with 7 to reduce any odd eighth of 400. Carry the finer descendants along. These exchanges preserve the eighth of 112, every prescribed quarter and all ternary restrictions.

In the table $f$ ranges over 0, 1, 2, 3, 4 and 6. Keep both 2 and 6 even when the exchange reducing $k$ is available since it transports 400 as well.

| $i$ | $h$ | Suffixes | Per group |
|---|---|---|---:|
| 0 | 0 | `9099`, `9299`, `9499` | 3 |
| 0 | 1 | `0909`, `2909`, `0049`, `0249`, `0449`, `2049`, `2449`, `224f` | 13 |
| 2 | 0 | `9009`, `9209`, `0409`, `2409`, `060f`, `260f` | 16 |
| 2 | 1 | `0009`, `0209`, `0409`, `0609`, `2209`, `200f`, `240f`, `260f` | 23 |

## Physical counts and prices

Retain [the comparison with 180](../right240Q/README.md#physical-counts-and-prices) in $R_0$. In particular use two ninths of the third of 180 distinct from the ninth of 270. Take the representatives 3 and 6 by the same row histogram argument. Every new mark in $R_0$ depends only on the binary position. Keep the singleton credits, including the 40 thousandths deleted in F on the ninth of 270 on $H$, and the ordinary clipping in quarter 1.

Apply the following changes before sorting.

* For prescribed $k$ add an individual condition at 7 on its eighth of $R_1$, [capping the resulting count at five](../meet30DV/README.md#physical-counts-and-prices).
* For prescribed $r$ add one individual condition at 11 in the indicated sixteenth in both regions, with $x\equiv2r\bmod16$ in the price. The individual count stays at most six.
* For prescribed $f$ increase the individual length at 5 on its eighth of $R_1$ by 40 thousandths. This leaves the length at most 488 thousandths there.
* For the high and pure bounds only, include 420 as an additional mark at 7 on $H$ in $R_0$. For prescribed $p$ also include 280 as an additional mark at 7 in its quarter in both regions.

For the last rule use the [additional marks and rectangle estimate](../markRightFV/README.md#additional-marks-at-7-and-11), with the rectangle at 462 only in $R_1$. At cells with extra marks the length at 5 is at most 648 thousandths. Write $b$ for the individual count at 7, $z$ for the region and $m$ for the number of additional marks. Use $g=\min(1+z,6-b)$ on the first event and $n=\min(m,6-b-g)$ additional events in these bounds. The widths are $W_1$ on the first event and $W_2,\ldots,W_{n+1}$ in order on the others, with no lift reduction. The marks require no distinctness of the digits. All cells with additional marks in $R_0$ are on $H$, where 70 remains active.

Keep all mixed prices with the indicated projected addresses, the grouped pair 70 and 210 in $R_1$, and the [mixed intersection saving](../end3FS0/README.md#a-mixed-intersection-saving-in-region-1) there with the new individual counts. For the [296 additional deductions](../all296DV/README.md), omit 336 when $k\ne9$ and 352 when $r\ne9$. The additional marks at 280 and 420 used for high and pure terms give no separate mixed credit. Thus 280 remains eligible for its ordinary increment and 420 has none in $R_1$.

All 110 comparisons have positive margins. This excludes both D and F, leaving 270 in $R_1$.

## Verification

The [verifier](check.py) uses [31 integer lists](weights.gz) and recomputes 14,636 regional tests per mode. Each position in F uses the list for the corresponding D, with all counts and prices recalculated. Normalize the base, intersection saving and each increment by total regional weight, round each down in units of $10^{-15}$ and sum. The minimum floor at `0DL210112601` is 120033899 in [fast mode](fast.txt) and 120033901 in [signed mode](signed.txt).

The [audit](audit.py) checks the binary transports, ternary placements, addresses, physical coefficients and interval deductions. The [price review](review.py) checks the clipped prices by direct integration. From this directory use [the external inputs and evaluators](../even420V/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
