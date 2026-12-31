# The fifth digit for 270 with a proper first witness set and the shared digit of 100

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses used to locate 198](../place100W/README.md#conditional-theorem). Thus the geometry is `555T` in word `0100100`, orientation `101`. The class of 150 lies in the progression $R_0$ of 30 modulo 6 and 210 lies in the progression $R_1$ of 42. The first witness set is proper. Write $d_m$ for the residue modulo 5 of the class at $m$. Suppose $G=d_{70}=d_{100}=d_{210}$.

Write $W=d_{60}$, $F=d_{150}$, and $U$ for the unique digit outside $d_{10},d_{30},W,F$. These four digits are distinct by [the first witness in an even quarter](../choices101W/README.md#proof).

**Then $d_{270}=U$ and $d_{40}=W$. The remaining possibilities for $(G,d_{40},d_{100})$ are $(F,W,F)$ and $(U,W,U)$.**

## Proof

By [the preceding exclusions](../place100W/README.md), 270 avoids the digits of 10, 30, 40 and 60. We exclude $d_{270}=F$. This will prove $d_{270}=U$, and hence $d_{40}\ne U$. Since quarter 1 belongs to the first witness set by [the exclusion for a missing quarter 1](../end100W/README.md), the [seven candidate triples](../choices101W/README.md) with $d_{100}=G$ then leave just the stated two possibilities.

Suppose $d_{270}=F$. In [the same representatives](../place100W/README.md#representatives) put F in the third character, keeping the seven pairs $(q,s)$ of quarters of 88 and omission of 150. Use the same five pairs $(h,y)$ of ninth of 378 and third of 198 in region 1. This gives 35 comparisons.

Use [the same physical counts and prices](../place100W/README.md#physical-counts), with 198 now known to be in region 1. In region 0, on ninth 0, the row of 270 covers the lift of 150 wherever the original positions are retained. The local replacement on quarter $s$ already omits 150. Thus the reduction $r$ in thousandths is

```math
r=40[z=0][j=0][t\bmod4\ne s].
```

Use this reduction in the physical counts and the singleton saving, keeping the nominal mixed prices. The shortening of 70 by the lift of 100 still applies off quarter $s$ in region 0, since 100 remains present. On quarter $s$ use no shortening in that region. In region 1 retain the shortening of the joint event on the half of 100. No step requires prescribing whether $G=F$.

Every margin is positive, which excludes $d_{270}=F$ and proves the theorem.

## Verification

The [verifier](check.py) uses [five new lists](weights.gz) and reuses the two [A lists](../more100W/weights.gz) with $q=1$. The 35 comparisons involve 5,000 regional tests per arithmetic mode. The least margin at 30F10 is 1,162,375,232 units of $10^{-15}$ in [fast](fast.txt) arithmetic and 1,162,375,233 in [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 972 nominal placements, 1,101,520 projected residues and 77,130 physical cells with multiplicity. The [price review](review.txt) uses the occupied strips before averaging. Identical price requests have the same test depth and support width, which the script checks before counting their multiplicities. Use the same external files and compiled evaluators as in [the shared event calculation](../pair100W/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~

The last command takes one process by default. To run the same integrations in parallel use

~~~sh
python3 -B review.py "$NOTE25" "$UPDATE" --signed --jobs 4 | diff -u review.txt -
~~~
