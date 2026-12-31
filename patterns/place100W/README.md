# Locating 198 and restricting the digit of 270 for a proper first witness set

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the six placements](../more100W/README.md#conditional-theorem). Thus the geometry is `555T` in word `0100100`, orientation `101`. The class of 150 lies in the progression $R_0$ of 30 modulo 6 and 210 lies in the progression $R_1$ of 42. The first witness set is proper and the three classes at 70, 100 and 210 have the same residue modulo 5.

**The class of 198 lies in $R_1$. The residue of 270 modulo 5 differs from those of 10, 30, 40 and 60.**

## Representatives

Use [odd 250 and 270 in region 0](../proper100W/README.md#conditional-theorem) and [the six further placements](../more100W/README.md). As before write $x=2t$ and $x\equiv z+3j\bmod27$ in region $z$. Normalize 126 to third 0 of region 1, 270 to ninth 0 of region 0, and 40 to quarter 1 of $t$.

A tag has five characters $qhdys$. As before $(q,s)$ gives the quarter of 88 and the quarter omitted from the first witness set, one of seven pairs. Use $h=0,1$ for the ninth of 378 in region 1.

* In X, suppose 198 absent or outside region 1. Use a nominal address on the small parity when absent. Set $y=9$ as a placeholder. This gives fourteen comparisons.
* In cases 6 and 4, use 198 in region 1 after the fourteen exclusions. Let $y$ give its third. In the case $h=0$, the two thirds off 126 are still interchangeable, so take $y=0,1$. For $h=1$ use $y=0,1,2$. Hence there are 35 comparisons in each case.

These permutations preserve the two witness sets. As before, only the region information is needed for the prices at 198 and 378.

## Physical counts

Start with the [calculation at 330](../more100W/README.md#the-class-at-330), including 378 on ninth $h$ in region 1. Now mark 330 throughout region 1 with [the simultaneous event calculation](../cut100W/README.md#the-first-interval-and-the-extra-marks), without an extra mark at 420. The shortening of the joint event of 70 and 210 remains valid since its common row at 5 loses one lift on every odd quarter of region 1. In cases 6 and 4 add a column at 11 in third $y$ of region 1 for 198. There are at most four individual columns at each of 7 and 11 before marking.

In region 0 retain the local replacement omitting 150 on quarter $s$ and apply the following changes only on ninth 0 of the **other** quarters. Denote the nominal length at 5 in thousandths by $a$.

* In case 6 suppose 270 uses the digit of 10, 30 or 60 modulo 5. On every retained even quarter one of these three labels covers the whole row of 270. Take the reduction $r=200$ there.
* In case 4 suppose 270 uses the digit of 40. On quarter 1, always retained, 40 covers 270. Take $r=200$ there.
* Elsewhere and everywhere in X take $r=0$.

Use $a-r$ for the physical bounds and retain the nominal mixed inputs with the [singleton saving](../cut100W/README.md#changes-on-the-ninth-of-270)

```math
\frac{(a-d)_+-(a-r-d)_+}{1000-d}
```

at cap $d/1000$. This uses the original positions on the cells with $r>0$. It makes no assumption on the effect of deleting 270 on the witness sets. Each comparison gives a positive margin, proving the two claims.

## Verification

The [verifier](check.py) uses [seven new lists](weights.gz) in X. For the other cases it reuses [the seven A lists](../more100W/weights.gz) indexed by $(q,s)$, except when $q=3$, $d=6$ and $s=0$, where it uses [the list 3B0](../proper100W/weights.gz). Each comparison is recomputed at its own positions. There are 84 comparisons and 13,694 regional tests per arithmetic mode. The least margin at 00X90 is 1,015,908,315 units of $10^{-15}$ in [fast](fast.txt) arithmetic and 1,015,908,316 in [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 2,268 nominal placements, 2,643,648 projected residues and 199,836 physical cells with multiplicity. The [price review](review.txt) uses the occupied strips before averaging. Use the same external files and compiled evaluators as in [the shared event calculation](../pair100W/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~

The last command takes one process by default. Identical requests have the same test depth and support width, which the script checks before counting their multiplicities. To run the same integrations in parallel use

~~~sh
python3 -B review.py "$NOTE25" "$UPDATE" --signed --jobs 4 | diff -u review.txt -
~~~
