# The half of 180 when both 180 and 270 lie with 30

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements used to locate the half of 280](../low280T/README.md#conditional-theorem). In particular we are in `555T` with orientation `111`, 150 in the progression $R_0$ of 30, 210 in the progression $R_1$ of 42 and witness sets `023` and `0123` respectively.

**Suppose 270 lies in $R_0$. If 180 also lies in $R_0$, it must agree with 28 modulo 4. In all cases 180 has a private point.**

## Proof

Suppose 180 lies in region 0 on the half of 60. Use [the comparison locating 112](../low112T/README.md#proof) with transformed residue 6 modulo 12 at 180 and residue 0 modulo 4 at both [112](../low112T/README.md) and [280](../low280T/README.md). Place 270 on ninth zero in region 0. Normalize the third of 180 to zero if it contains that ninth and to one otherwise. Permutations within region 0 leave all prescribed positions in region 1 unchanged.

Use [the five distinct digits](../other100T/README.md#consequence-for-the-common-digit) of 10, 30, 40, 60 and 100 at 5. Call the first four digits `D` and that of 100 `F`.

| Test | Relative position | Digit of 180 | Digit of 270 |
| --- | --- | --- | --- |
| `S` | same third | any | any |
| `D` | different thirds | `D` | any |
| `FDr` | different thirds | `F` | `D` |
| `FFr` | different thirds | `F` | `F` |

In the last two rows take the quarter $r=0,1,3$ of 88, using transformed residue $2r$ modulo 8 and adding one to $11c$ on that quarter. Interchanging quarters 0 and 2 preserves the hypotheses. In `FF3` we can still use that exchange and permute the children of quarter 0, so put 112 on eighth 0 and prescribe transformed residue 0 modulo 16. In that case also count 112 at 7 there except where four other compulsory singletons at 7 are already counted, as [before](../moreLeftT/README.md#physical-changes). In all eight tests use only the mixed prices for 280 and 420.

### Two disjoint sets of fibres

Let $X$ be the support of 180 and $Y$ the part of the ninth of 270 on the half of 60, both in region 0. Relative to [the comparison at 112](../low112T/README.md#proof), add 200 to the nominal compulsory length $1000a$ at 5 on $X$. In `S` make no further change. In particular use the first grid test to omit 150 on quarter 1 of region 0.

Otherwise $X$ and $Y$ are disjoint. On $X$ apply [the local replacement at 180](../high180T/README.md#local-replacement). In `FDr` and `FFr` apply it also on $Y$ with 270 playing the role of 180. Specifically, on a set where replacement is applied, write $m$ for the active label 180 or 270.

* On quarter 1 use the original digits there. If $m$ has digit `D`, then 10, 30, 40 or 60 covers its row. Use its position for the lift of 150 instead. This reduces $1000a$ from 1048 to 888. If $m$ has digit `F`, its row covers the lift of 100. Use the position of 100 for the lift of 150 at the same cost.
* On quarter 3 keep the original digits. If $m$ has digit `F`, drop the lift of 100 covered by its row. This reduces $1000a$ from 888 to 848.

On all remaining fibres of quarter 1 in region 0 use the failing choices of the first grid test to omit 150. Keep the nominal supports and prices on prefixes throughout. The changes above apply only on the complete physical list.

### Effective length and verification

Put $u=1000a-s$, where $s=160$ or $40$ for the two reductions and zero otherwise. On changed fibres $u\ge800$, so the [capped discount, suppression widths and intersection saving](../high180T/README.md#physical-bounds-and-credit) are unchanged. At cap $d/1000$ use the singleton correction
```math
\frac{s+(u-1000)_+}{1000-d}
=\frac{\max(s,1000a-1000)}{1000-d}.
```
This counts the saving once and adds only the remaining excess. In particular the 160 replaces the usual 48 on that fibre.

Use the [bound for the selected mass](../left112T/README.md#a-smaller-pure-coefficient-and-a-zero-measure) with the **effective** length $u$. If $u\ge1000$ set all high and pure coefficients to zero before sorting. This includes lengths 1088 and 1248 in `S`. The zero measure follows from the length counted with multiplicity, even if some of the rows coincide on quarter 3. When $800<u<1000$ one has $u=848$ or $888$, with no compulsory column at 7 and with 70 the only marked event. Use the smaller pure coefficient with $M=(1000-u)/(1000-d)$. In particular the fibre reduced from 1048 to 888 now has a positive mass bound. Use the usual extrema over the ninth of 378 in region 1. All eight margins are strictly positive, excluding the proposed half.

By [insertion of 180](../private270T/README.md#inserting-180-or-540), that class occurs and redundancy requires it to lie on precisely the excluded half of region 0. Thus it has a private point.

The [verifier](check.py) uses [integer weights](weights.gz) on 869 regional tests including 222 grouped tests. The smallest certified margin in units of $10^{-15}$ occurs at `S` and is 2909029302 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 251,776 projected residues, physical and rank profiles, mixed averages and grouped prices.

Use [the external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
