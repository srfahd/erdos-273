# The even quarters of 280 when 420 is on the half of 28 in region 1

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the fifth digit theorem](../spare100W/README.md#conditional-theorem). Thus the geometry is `555T` in word `0100100`, orientation `101`. The class of 150 is in the progression $R_0$ of 30 modulo 6 and 210 is in the progression $R_1$ of 42. The first witness set $A$ is proper. Suppose 70, 100 and 210 use the digit $U$ modulo 5 outside those of 10, 30, 60 and 150. This is [row UWU](../choices101W/README.md#six-surviving-triples).

In the [normalized coordinates](../place100W/README.md#representatives) write $x=2t$ on the large parity and $x\equiv z+3j\bmod27$ in $R_z$. Place 40 in quarter 1 of $t$, 126 in third 0 of region 1 and 270 in ninth 0 of region 0. Suppose that

* 88 lies in quarter 3 and the omitted quarter $s$ of $A$ is 0 or 3,
* 378 lies in ninth 1 of region 1 and 198 lies in third $y=1$ or 2 there,
* 420 has transformed residue 4 modulo 12, on the half of 28 in region 1.

**Then 280 lies in an odd quarter of $t$.** Both even quarters are tested separately.

## Proof

Use [the placement of 270](../proper100W/README.md), [the six further placements](../more100W/README.md), [the position of 198](../place100W/README.md) and [the fifth digit theorem](../spare100W/README.md). In particular 280 is present on the large parity, 330, 336 and 378 lie in region 1, and 270 has digit $U$.

Suppose 280 lies in quarter $i=0$ or 2. Split the positions at 396 into the following seven cases. Case X includes absence or location outside region 1, with a nominal location on the small parity in case of absence. Otherwise use the half $h=t\bmod2$ and third $p=j\bmod3$ in region 1. A tag is $yihps$, with `X9` in the two slots $hp$ in case X. We have $2\cdot2\cdot7\cdot2=56$ comparisons.

### Physical counts and prices

Use the [physical calculation with the fifth digit](../quarterUWU/README.md#physical-counts-and-prices) with 88 in quarter 3 and 378 in ninth 1. This uses only the common input hypotheses there. Retain the omission of 150 on quarter $s$ of region 0, with no deduction from 270 or shortening of 70 in that quarter. Elsewhere in region 0 on ninth 0 remove the covered lift of 100 where active and use four forbidden lifts for 70. Keep the singleton saving and the three-quarter support of 150. The marks at 70, 210 and 330 stay unchanged.

Keep the counts at 5 and 7 before marking. At 11 add the column of 396 only when its position in region 1 is prescribed and active. The count is

```math
c=1+[t\bmod4=3]+z\left(1+[j\bmod3=y]+[h\ne\mathrm X][t\bmod2=h][j\bmod3=p]\right).
```

In X the last product is zero. In particular $c\le5$. Use **one** additional mark of type 35 wherever at least one of 280 or 420 is active, with indicator

```math
P=\max\left([t\bmod4=i],\ [z=1][t\text{ even}]\right).
```

Where both are active we can mark 420 alone. On every physical fibre the [additional mark bound](../cut100W/README.md#the-first-interval-and-the-extra-marks) applies to the selected event without assumptions on its digit. This bound also applies to the replacement on quarter $s$. Both nominal labels keep their mixed prices. Restrict their transformed addresses to $2i$ modulo 8 at 280 and 4 modulo 12 at 420. At 396 use the complement of 4 modulo 6 in X and $4+6h$ modulo 12 otherwise.

When $h$ is prescribed and $y\ne p$, a test contained in that half of region 1 meets 198 and 396 on disjoint thirds. Use [the union of these thirds](../union198T/README.md#combining-disjoint-ternary-supports) as a single column of type 11. In the mixed calculation assign its cost to 198, with 396 placed last at zero charge. The discount at 5 in region 1 is constant in the ternary direction. Average the two prices with 198 at ternary exponents one and two, rounding up. All other tests retain the usual prices. Every margin is positive, which rules out both even quarters.

## Verification

The [verifier](check.py) uses [one new list](weights.gz) in X for $s=3$. The other cases reuse [the fifth digit lists](../spare100W/README.md#verification) at tags `31F` followed by $y,s$. The 56 comparisons comprise 9,028 regional tests per arithmetic mode. The least margin at `20123` is 1,092,476,631 units of $10^{-15}$ in [fast](fast.txt) and [signed](signed.txt) arithmetic.

The [audit](audit.txt) checks 288 nominal placements after normalization, 1,762,432 projections and 148,824 physical cells with multiplicity. There are 648 uses of the union. The [price review](review.txt) integrates the actual strips before averaging. Use the same external files and compiled evaluators as in [the shared event calculation](../pair100W/README.md#verification). From this directory run

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~

## Exclusion of UWU with a proper first witness set

Assume [the fifth digit theorem](../spare100W/README.md#conditional-theorem) with $A$ proper and $G=d_{70}=d_{100}=d_{210}$. **The only remaining triple is FWF.** In particular $G=d_{150}$, $d_{40}=d_{60}$ and $d_{270}=U$.

Indeed, the two triples after that theorem are FWF and UWU. Suppose UWU holds. The [first comparison](../quarterUWU/README.md) puts 88 in quarter 3. The [second comparison](../armsUWU/README.md) puts 420 in region 1 on the half of 28 and forces 280 onto the same half. It also places both 198 and 378 outside the third of 126. Normalize 378 to ninth 1, transporting 198 with it. Its third is now 1 or 2. Thus all hypotheses of the theorem above hold. It requires the quarter of 280 to be odd, contradicting the second comparison. This argument leaves open UWU with $A$ full.

The independent [joint enumeration](orbits.py) fixes the quarter of 40 and the ninth of 270. It varies the quarters of 88 and 280, the third of 126, ninth of 378, third of 198, the omitted quarter and the transformed residues of 420 and 396 modulo 12 and 36 respectively. The same permutations act on all of the corresponding coordinates. The [counts](orbits.txt) partition 559,872 nominal assignments into 419,904, 132,192 and 7,776 in the three steps. Every comparison is reached. The count includes all 36 nominal residues of 396 even when its location is immaterial.

[The combined replay](replay.py) covers these three blocks, totaling [206 comparisons and 30,644 regional tests per arithmetic mode](check.txt) with multiplicity. Earlier premises have separate verifiers. Run the short check from this directory, or use the second command to rerun all 13 transcripts.

~~~sh
python3 -B replay.py | diff -u check.txt -
python3 -B replay.py --full "$NOTE25" "$UPDATE" --parallel 3
~~~
