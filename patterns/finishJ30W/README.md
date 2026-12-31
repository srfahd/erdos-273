# Separating 240 and 270 in the remaining T30 case

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and T30 hypotheses](../narrow240W/README.md#conditional-theorem). In particular the word is `0100100`, the geometry `555T` and the orientation `101`. The class at 150 lies in the progression $R_0$ of 30 modulo 6, that at 210 in the progression $R_1$ of 42 and the residues of 70 and 210 differ modulo 5. The class at 88 occupies quarter 3. Let $G,J$ be the distinct digits at 5 of 150 and 270. Suppose 70 uses $J$ and 100 uses $G$.

**The class at 240 has the common digit of 40 and 60, and occupies quarter 3 in $R_0$.**

## Proof

By the [quarter restriction](../narrow240W/README.md), it suffices to exclude digit $J$ for 240, with 352 also on quarter 3. Use the same coordinates $x=2t$ on the large parity and $x\equiv z+3j\bmod27$ on $R_z$. Retain all placements in that comparison and the labels [198 and 396 in the progression of 42](../unionThree/README.md). Normalize 112 to eighth 0 and 352 to sixteenth 3. The eighth $e$ of 240 is now 3 or 7. The exchange of sibling eighths 2 and 6 preserves these choices, so the eighth $k$ of 336 in $R_1$ can be taken to be 0, 2 or 4.

Keep 126 on third 0 of $R_1$ and 270 on ninth 0 of $R_0$. Where indicated, put 198 on third $y$ of $R_1$. The exchange of thirds 1 and 2, carrying descendants, reduces $y$ to 0 or 1. No other prescribed ternary address in these thirds is affected. For 396 let $h$ denote the half in $R_1$, using 0 for the half of 28. The value 9 leaves the corresponding coordinate unspecified.

Use tags `J3ekyh` with these four final digits.

| $e$ | $k$ | $(y,h)$ |
|---|---|---|
| 3 or 7 | 0 | $(9,9)$ |
| 3 | 2 or 4 | $(0,9),(1,9)$ |
| 7 | 2 or 4 | $(9,0),(0,1),(1,1)$ |

Use [the same two support restrictions on 70](../narrow240W/README.md#region-0). In $R_0$ the eighth of 240 and the ninth of 270 cover 70. On their intersection retain 240 and delete 270, with the corresponding credit. No clipped test on eighth 1 occurs here.

In $R_1$ mark 336 at 7 on its eighth. For $y\ne9$, add one to the individual count at 11 where $j\equiv y\bmod3$, since $198=2\cdot9\cdot11$. This gives at most five individual conditions at 11. The count at 7 is at most five too, so the [joint cap](../meetDistinctV/README.md#a-union-and-two-more-compulsory-classes) and [union intersection saving](../narrow240W/README.md#region-1) apply unchanged. Keep the entire mixed price of 198 with its region fixed. For $h\ne9$, restrict the price of 396 to $x\equiv4+6h\bmod12$ and leave the physical counts unchanged.

All twelve margins are positive. This exhausts the possible placements with digit $J$ and proves the result.

## Verification

The [verifier](check.py) uses [eight integer lists](weights.gz) with 1,974 regional tests per mode. The least resulting floors in units of $10^{-15}$ occur at `J33419`, with 905302561 in [fast mode](fast.txt) and 905302563 in [signed mode](signed.txt). The [audit](audit.py) checks [2,304 positions, 377,664 projections, 32,958 physical cells and 1,074 endpoints](audit.txt). The [literal integration](review.py) checks the [mixed prices in region 0](review.txt) with the two cuts at 70. Use [the same external files and evaluators](../batchDistinctV/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
