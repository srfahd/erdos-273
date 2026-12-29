# The two leaves of 250 and 750 in the fifth digit

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In `333T-1010Y` and `555T-1010Y` suppose 180 lies in region 0, the progression of 30 modulo 6. The four digits modulo 5 of 10, 30, 40 and 70 are distinct. Denote the fifth digit by $F$.

**Both 250 and 750 use $F$. Their residues modulo 125 are distinct. Each differs from both 100 and 150 modulo 25.** Thus among the five children of $F$ modulo 25, two contain 100 and 150 respectively and both leaves lie among the other three. The leaves need not occupy different children for this result.

## Positions

Use [the position of 750](../force750T/README.md) and [the position of 240](../last240T/README.md). Write $x=2q$ in the large parity and fix 112 at $q=0\bmod8$. Use the following notation.

* The digit $H$ is common to 40, 60 and 240. In region 0 these occupy $q=1\bmod4$, even $q$ and one octant in quarter 3 respectively. Take that octant to be 3. Swapping the two octants 3 and 7 simultaneously in both large regions preserves every tested quarter. It fixes 112 and the even octants available for 336. We enumerate all eight octants of 400 after this relabeling.
* The digit $G$ is common to 70, 210, 180 and 270. In region 0, 180 occupies its third $T$ at odd $q$, and 270 occupies the disjoint ninth $Y$ throughout the region.
* The [two different children](../outside180T/README.md#conditional-theorem) of 100 and 150 are in $F$. The first is active at odd $q$ in region 0, the second everywhere there. Both 250 and 750 are active throughout region 0. Their leaves differ modulo 125 since 750 has a private point.

Use [the physical sums](../last240T/README.md#reduction-and-comparisons) with 750 and 240 included. Count lengths at 5 in thousandths. Let $I_H$ indicate the seven octants of $H$ in region 0. Let $I_G$ indicate $Y$ and, for odd $q$, also $T$. Then the compulsory singleton sum in region 0 is

```math
 A=456+40[q\text{ odd}]+200I_H+200I_G+40[q=s],
```

where $s$ is the octant of 400 and the octant index $q$ is taken modulo 8. Here 456 counts 10, 30, 150, 250 and 750. Thus $A\le936$.

## Saving below the usual threshold

We give a variant of the [truncated overlap estimate](../t355/joint.md#recovering-the-overlap-at-5). At a physical point where the compulsory singletons overlap by at least 8 units, the usual estimate allows a credit of 8 whenever $A\ge808$. Keep that estimate at these points. We also claim this credit if $A<808$ and the cap $i=1000\delta_5$ satisfies **$i\le A-8$**, provided we reduce the compulsory sum used for the width bounds from $A$ to $A-8$.

Indeed, let $a\ge A$ be the sum of all the active singleton lengths at 5 in the same units. The complement of their union has length at least $(1000-a+8)_+/1000$. Write $\gamma_5=1000/(1000-i)$. On that complement we can put mass

```math
 \frac{(1000-a+8)_+}{1000-i}\le1
```

with density at most $\gamma_5$. Its loss is at most $(a-i)/(1000-i)-8/(1000-i)$. There is no [target suppression from spare capacity](../rederive339/README.md#singleton-loss-and-spare-capacity) on the full physical list, since $a\ge i+8$. Consequently the ordinary singleton term allows this subtraction before compression. The surviving mass is bounded by the usual expression with compulsory sum $A-8$. All density bounds are unchanged, and the same whole digits are excluded from the support, including $G$ where $I_G=1$. The outside bound at 5 and the omissions of 70 therefore remain valid.

Use this reduced sum also on those same cells at higher caps, where no additional credit is claimed and it only weakens the width bounds. In the mixed calculation one still prices all labels in full except for [the usual shortening of 70](../common180T/README.md#domains-and-the-price-of-70). The reduced sum enters the sorted rank-zero discount and the high and pure bounds. It changes no event depth. When $A\ge808$, both $A$ and $A-8$ are at or above the threshold 800 used in these widths, so the original sum suffices.

## Three comparisons

The first two comparisons exclude any leaf outside $F$.

* **PH.** A leaf on the digit of 10, 30 or $H$ overlaps a whole digit wherever $I_H=1$. Use the ordinary credit on $I_H I_G=1$. Elsewhere on $I_H=1$ the nominal sum is at least 656. Reduce the width input by 8 on these latter cells and take the additional credit at caps up to 648.
* **PG.** A leaf on $G$ overlaps a whole digit wherever $I_G=1$. Again use the ordinary credit on $I_H I_G=1$. The remaining cells of $I_G=1$ occur in octant 7, with nominal sum at least 696. Reduce the width input there by 8 and use the additional credit at caps up to 688.

For **PC**, suppose either leaf lies inside the child of 100 or 150. It then overlaps at every odd $q$. On the odd cells of $I_H I_G=1$ take the ordinary credit. On all other odd cells reduce the width input by 8. Where just one indicator is one, $A\ge696$, so take the credit up to cap 688. If both indicators vanish, $A\ge496$, so use cap 488. No even cell contributes to the PC credit.

In any region 0 test, let $B$ be the set of octants of the test. If $c$ of the $9\lvert B\rvert$ pairs of octants and ninths receive credit, the extra demand per unit area is

```math
 \frac{8c}{9\lvert B\rvert(1000-i)}.
```

Only one comparison is applied at a time. Coincidences with further labels do not reduce the overlap guaranteed on the indicated cells.

## Verification

The [verifier](verify.py) checks PH and PG, and [the second run](child.py) checks PC with the same weights. Use the original grids with all 81 rows in each large region. Keep 330, 336, 378 and 396 in region 1 with [336 in an even octant](../all336/README.md). All choices for 420 and 280 are allowed. Each grid uses 20 vectors for the four parity strings at 112, 352 and 448 and five representative octants of 400. The checks at octants 4, 5 and 6 use the weights of 0, 1 and 2, recalculating the physical sums at the actual octant. The eight values reported in the first run are the four even octants 0, 2, 4 and 6 of 336 for PH, then the same four for PG. The second run reports those four octants for PC.

| Grid and methods | Comparisons | Tests | Double events | Minimum |
|---|---:|---:|---:|---:|
| [333T PH and PG](333T/replay.txt) | 256 | 22,944 | 8,736 | 5,328,381,390 |
| [555T PH and PG](555T/replay.txt) | 256 | 21,304 | 8,432 | 28,471,315,800 |
| [333T PC](333T/child.txt) | 128 | 11,472 | 4,368 | 51,046,200,516 |
| [555T PC](555T/child.txt) | 128 | 10,652 | 4,216 | 61,059,131,039 |

All lower bounds are normalized, multiplied by $10^{15}$ and rounded down. Their strict positivity excludes all three alternatives.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the integer accelerators. Add `--cross` with these flags to compare the virtual prices against the direct Python calculation.

~~~sh
for grid in 333T 555T
do
  python3 -Bu verify.py "$NOTE25" "$UPDATE" "$grid"
  python3 -Bu child.py "$NOTE25" "$UPDATE" "$grid"
done
~~~
