# Exclusion of LSX for 0101100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem). **A covering with word `0101100` cannot have geometry `LSX`.**

## Proof

Use [the transformed regions](../routes389/README.md#proof). The [geometry](../rows103/README.md#the-remaining-word) puts 108 in one of the two large regions and 162 in one of the two small regions. Keep 486 unrestricted. Use the original grid modulo 144, with 24, 24, 4 and 6 free points in regions 0, 1, 3 and 5 respectively. Retain all six labels 96, 108, 162, 192, 256 and 486 when maximizing the prices, with only the region restrictions on 108 and 162 just specified. In particular 256 can use either parity.

Apply the [agreement at 5](../unionPortfolio/README.md) to 70 and 210. The same [orientation and joint width argument](../common555D/README.md#joint-bound) applies directly in this geometry. The two large regions each have 81 full rows. Put 28 on even eighths $q$, 40 on quarter $s=0,1$, and 60 and 100 on halves $h,p$ respectively. Of the 32 initial placements, exactly four yield each triple $shp$ after this normalization. Use all eight triples, including `111` without any further split. There is no assumed placement for 112, 126, 198, 250, 270 or 420.

For $z=0,1$, the [compulsory lengths](../unionR1L/README.md#physical-bounds) at 5, 7 and 11 are given by

```math
\begin{aligned}
1000a &=200+240[z=0]+40[q\equiv p\pmod2]+200[q\equiv s\pmod4]+200z[q\equiv h\pmod2],\\[1pt]
7b&=[q\text{ even}]+z,\qquad 11c=1+z .
\end{aligned}
```

At the common digit there are $1+z$ additional individual conditions at 7. Off that digit at most $2+z$ digits at 5 remain available. Thus the [joint correction](../common555D/README.md#joint-bound) applies in each orientation. Use [grouped prices for 70 and 210](../group420/README.md#grouping-the-targets) in region 1 when $2\gamma_7/7\le1$. Use ordinary prices elsewhere. The small regions use their untrimmed shapes. Recompute the remaining pure costs and take the maximum for each label after summing all terms with the same address.

## Exact checks

The [verifier](check.py) uses 615 regional tests, including 173 grouped tests. The [audit](audit.txt) reconstructs the original grid, its pure prices, the eight orientations, 253,248 residue projections and 14,976 physical cells. The minimum normalized floors in units of $10^{-15}$ are **2489967956** in the [fast](fast.txt) and **2489967957** in the [signed](signed.txt) calculation, both in orientation `000`. Every orientation contradicts the nonpositive comparison required for a cover.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
