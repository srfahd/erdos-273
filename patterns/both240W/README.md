# Locating 88 and comparing the eighths of 112 and 336

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the half calculation](../half240W/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `101`, take 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. Suppose 40 and 150 agree modulo 5. Use $x=2t$ on the large parity with 40 on quarter 1 of $t$.

**The class of 88 lies on quarter 3, 600 has odd residue and 462 occurs in region 1. Both 112 and 336 lie on the half of 28, on different eighths.**

## Comparisons

Use [240 in region 0 on the half of 40](../half240W/README.md), [its common digit with 70, 210 and 270](../digit240W/README.md) and the earlier placements through [the location of 240](../zone240W/README.md). In particular 112 is odd, 336 is on the half of 28 in region 1, 198, 330, 378 and 396 lie in region 1, and 420 has transformed residue 0, 4 or 10 modulo 12. Take the third of 126 and the ninth of 270 to be zero in their respective regions.

In every tag the first two characters are the quarter $q$ of 88 and eighth $e$ of 240. Normalize $q=0,1,3$ by interchanging even quarters and $e=1,3$ by permuting the two eighths of its quarter. The last character is the ninth of 378. This ninth can be taken to be 0 or 1 by permuting the two thirds off 126 and the ninths within each third. No further ternary location has been imposed in region 1. Transport descendants throughout.

For $q=0,1$ there is no further restriction. For $q=3$ the middle letter indicates the following four tests.

* X tests 462 outside region 1.
* Y tests 600 on the small parity.
* K tests 112 on the half of 40, after X and Y have been excluded.
* D tests 112 and 336 on the same even eighth after X and Y have been excluded. Permuting the two even quarters and their respective pairs of eighths takes this common eighth to zero, preserving quarters 1 and 3. In transformed addresses this gives 0 modulo 16 for 112 and 16 modulo 48 for 336.

X and Y independently allow absence via a nominal address. The last two tests retain 462 in region 1 and 600 on the large parity. We use both only in the address restrictions.

## Coefficients and prices

Retain [the physical bounds and rectangular prices](../half240W/README.md#rectangular-support) with the new eighth of 240. In region 0 the nominal length in thousandths and reduction at 5 are again

```math
\begin{aligned}
a&=448+40[t\text{ odd}]+200[t\bmod4=1]+200[t\text{ even}]+200(Y+E),\\[2pt]
s&=40[t\bmod4=1]+200YE,
\end{aligned}
```

where $Y=[j=0]$ indicates the ninth of 270 and $E=[t\bmod8=e]$. On their intersection 240 and 270 cover the same row at 5. Only outside both sets does 70 contribute a mark. Again $a-s>800$ gives 848 with no mark. In a test wholly inside the removed eighth, 70 is last in the price order with zero charge. For other tests take the product of the binary weights in the cited table and the ternary weights $5/6,1/6$ before rounding up.

In region 1 keep the [grouped pair of 70 and 210 with 330](../ninth150W/README.md#removing-a-covered-part). Count an extra individual column at 7 on the chosen ninth of 378 in every comparison. In D count an additional column for 112 on eighth 0 in both regions, and one for 336 on that eighth in region 1. As [in the calculation for 396](../more150W/README.md#proof), retain at most four compulsory individual columns for the physical bounds and credit, without omitting any label from the full mixed list.

All 24 comparisons have positive margins. Since 112 is odd, K and D leave exactly the even eighths different from that of 336.

## Verification

The [verifier](check.py) uses [12 lists](weights.gz) and 3,192 regional tests per mode, 722 grouped. The least margin at `33D1` in units of $10^{-15}$ is 5733862020 in [fast mode](fast.txt) and 5733862021 in [signed mode](signed.txt). The [audit](audit.py) checks [38,880 nominal placements, 755,328 projections and 59,148 physical cells](audit.txt) with multiplicity. The [price review](review.py) inserts both endpoints of the rectangle simultaneously and checks [679,338 prices](review.txt). All 5,782 differences are one unit upwards in region 0. Use [the same external files and evaluators](../same60W/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
