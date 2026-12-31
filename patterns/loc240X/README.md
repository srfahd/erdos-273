# Locating 240 when 270 has even residue

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the twelve-pair frame](../trim88/README.md#conditional-theorem) and [Pérez's external estimates](../high389/README.md). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression of 30 modulo 6 and 210 in the progression of 42. Suppose 270 has even residue.

**The class at 240 lies in the progression of 30 and has a private point.** Its transformed address is 0, 6 or 12 modulo 24. With eighths numbered by $t$ at transformed residues $2t$ modulo 16, the possible eighths are 0, 2, 3, 4, 6 and 7.

## Proof

Use [the placement of 180](../place180X/README.md), [the common quarter of 88 and 352](../quarter352X/README.md) and [the fourteen support restrictions](../supportX60V/signed.txt). The class at 240 already has [odd residue and a private point](../parity60V/README.md). Suppose it lies in the progression $R_1$ of 42. The only other possibility is the progression $R_0$ of 30 since the third odd progression is covered by 6.

Keep the normalization of the quarter $q$ of 88 and the eighth $i$ of 112 in the support theorem. The pairs $(q,i)$ are $(0,0),(0,2),(3,0)$ by [the exclusion of quarter 1](../quarterX/README.md). Set the third of 126 and 378 to 0 with 378 on ninth 0, and the third of 198 and 396 to 1. Take both halves $h$ of 396. The two positions of 180 are A in region 5 and D on the half of 28 in $R_0$. In D normalize its third there to 0.

For $(q,i,h)=(3,0,1)$ put 352 on sixteenth 3 in the common quarter. Transport all its binary descendants and the position of 240 along with them, as in [the earlier normalization](../outsideX/README.md#the-first-exclusion). This preserves the restrictions at 240 modulo 24 and at 576 modulo 48. In all other cases use only the quarter restriction for 352. The [transport check](transport.py) uses the raw choices of the third in D, the sixteenth of 352 and the eighth of 240. After these normalizations take all eight possibilities $e$ for the eighth of 240. Its transformed address is 4 modulo 6 and $2e$ modulo 16.

Use the tags `qXLihde` with $d$ equal to A or D. There are $3\cdot2\cdot2\cdot8=96$ comparisons. Keep the [physical counts, marks and prices for distinct thirds](../place180X/README.md#proof) with the following specifications.

* In D add 200 thousandths to the individual length at 5 on the indicated half and third of $R_0$. This is disjoint from the clipped quarter. In A retain the ordinary mixed price of 180 in region 5.
* Where the sixteenth of 352 was fixed, add one to the individual count at 11 in that sixteenth on both large regions. The price uses its projection modulo 16.
* In $R_1$ on eighth $e$, add 200 thousandths to the individual length at 5, since $240=16\cdot3\cdot5$. Recompute the mixed bands with this length, retaining the mixed price of 240. The length after addition is at most 648 thousandths. No other physical cells change.

Retain [all five individual conditions at 7](../thirdX/README.md#counting-the-fifth-individual-condition-at-7) in the mixed intersection term. Use the same effective multiplicities and the rectangle of 462 in the high and pure terms. All 96 margins are positive. Thus 240 lies in $R_0$, and intersecting the support table with this progression gives the stated addresses.

## Verification

The [verifier](check.py) uses [35 integer lists with an explicit selection map](weights.gz) and 13,589 regional tests with multiplicity. The smallest floor at scale $10^{15}$ occurs at `0XL21A2`, with 66323461 in [fast mode](fast.txt) and 66323462 in [signed mode](signed.txt). The [audit](audit.py) checks [3,021,312 address projections and 244,836 cells](audit.txt). The [transport check](transport.py) verifies [768 raw profiles and 3,514 intersection terms](transport.txt). The [price review](review.py) checks [30,503 prices on 59 distinct clipped tests](review.txt) by direct integration.

After reproducing [the supporting table](../supportX60V/README.md#verification), use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B transport.py | diff -u transport.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~

## Combined replay

Following the [previous 246 comparisons](../outsideX/README.md#combined-replay), the [replay](replay.py) covers [341 comparisons and 48,468 regional tests](check.txt) per arithmetic mode. This includes the auxiliary bounds on private cells, the row of 486 and the intersections with 432 and 576. Each full run reconstructs the signed support table and compares every transcript byte for byte in a separate process.

~~~sh
python3 -B replay.py | diff -u check.txt -
python3 -B replay.py --parallel 4 --full "$NOTE25" "$UPDATE"
~~~
