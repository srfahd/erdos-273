# Excluding 540 from the progression of 42

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates in the half and digit theorem](../half540X/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose 270 has even residue and 180 lies in $R_0$.

**The class at 540 lies outside $R_1$.** Its remaining transformed residues are 0 and 11 modulo 12. In the first case it lies in $R_0$ on the half $H$ of 28, has the digit of 40 at 5 and occupies a different third from 180. In the second it lies in region 5.

## Simultaneous positions of 336 and 540

Suppose 540 lies in $R_1$. By [the half and digit theorem](../half540X/README.md) it is on the half $K$ of 60 and occupies a different ninth from 378. Retain the [seven placements](../supportDKX/README.md#normalization) with tags `qXLihs`. Here $i$ is the eighth of 112 in the notation $x=2t$ on the large parity, with $i=t\bmod8$.

The [distinct eighths theorem](../meet336X/README.md) puts 336 in a different eighth from 112, also on $H$. Write $r$ for its eighth. Within the other quarter of $H$ we may exchange the two sibling eighths, carrying all descendants. For $i=0$ this exchanges 2 and 6. For $i=2$ it exchanges 0 and 4. In this last case 352 may move within quarter 0, where it has no prescribed finer placement. The eighth of 240 and any marked sixteenth of 352 lie on $K$ and are fixed. By [the small parity of 576](../supportDKX/README.md#conditional-theorem) this exchange leaves its address unchanged. We may therefore still impose [the earlier support restrictions](../supportX60V/signed.txt). There are two representatives for each $i$.

| Eighth $i$ of 112 | Eighth $r$ of 336 |
|---:|---|
| 0 | 2, 4 |
| 2 | 0, 6 |

In $R_1$ keep 126 and 378 on third 0, with 378 on ninth 0, and 198 and 396 on third 1. We can permute the ninths of third 0 fixing ninth 0, and those of each other third freely. Thus the ninth $j$ of 540 is represented by 1, 2 or 3. Append `rj` to each tag, giving 42 comparisons.

## Physical counts and prices

Use the [support calculation](../supportDKX/README.md) with two extra positions. Restrict 336 to transformed residue 4 modulo 6 and $2r$ modulo 16. Restrict 540 to 10 modulo 12. In $R_1$ modify the individual counts before the mixed marks.

* On eighth $r$ count one extra singleton at 7 for 336. As in [the distinct eighths calculation](../meet336X/README.md#proof) truncate the count at five by ignoring the additional singleton in this physical estimate if necessary.
* On $K$ and ninth $j$ add 200 thousandths to the individual length at 5 for 540. The length there is at most 648.

Keep the mixed prices of both labels. Recompute the bands and [the intersection credit](../thirdX/README.md#counting-the-fifth-individual-condition-at-7) with these physical counts. Both [clipped prefixes](../supportDKX/README.md#a-second-clipped-prefix) in $R_0$ are unchanged. The resulting margins are all positive, proving the exclusion.

## Verification

The [verifier](check.py) uses [fifteen integer lists](weights.gz). Each of the fourteen binary placements uses one list for all three ninths, except that `3XL01721` has its own list. There are 5,142 regional tests with multiplicity. The smallest normalized floor in units of $10^{-15}$ occurs at `3XL01741` and equals 3884425210 in [fast mode](fast.txt) and 3884425211 in [signed mode](signed.txt).

The [audit](audit.py) checks [528 combinations of eighths, sixteenths and ninths](audit.txt) together with 1,321,824 address projections and 85,968 physical cells. The [clipping check](review.py) recomputes [22,748 prices](review.txt) by direct integration on 44 distinct tests.

After reproducing [the original support table](../supportX60V/README.md#verification), use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
