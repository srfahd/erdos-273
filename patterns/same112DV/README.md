# Distinct eighths for 112 and 336 if 250 is even or absent

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the comparison at 39 moduli](../markSmall60V/README.md#conditional-theorem). Thus the word is `0100100`, the geometry is `555T` and the orientation is `111`. The class at 150 lies in the progression $R_0$ of 30 modulo 6, 210 lies in the progression $R_1$ of 42 and 250 has even residue or is absent. Write $H$ for the half of 28.

**The classes at 112 and 336 both occupy $H$ and their residues differ modulo 16. Each has a private point in $R_1$. Their residues modulo 7 each differ from both those of 28 and 42.**

## Twelve comparisons

By the [preceding theorem](../markSmall60V/README.md), 112 and 336 are on $H$ and 336 is in $R_1$. Suppose the two classes occupy the same eighth. Use the normalization of that theorem with $q$ the quarter of 88 and $i$ the common eighth. The quarter of 40 is excluded for 88. This leaves

```math
(q,i)\in\{(0,0),(0,2),(3,0)\}.
```

For each pair there are four cases for 270. In B and C it is in $R_1$ on or off the third of 126, respectively. In D and F it is in $R_0$, either on one of the digits of 40 and 60, or on the fifth digit. The tags have the form `qBSi` and similarly for C, D and F.

Use the [39 restrictions](../markSmall60V/support.txt), which involve only divisors of 24, and require the transformed residue of 336 to be $2i$ modulo 16. Keep the comparison at 39 moduli with one change to the individual counts. For 336 increase the count $b$ at 7 by one throughout eighth $i$ of $R_1$. Where $b=5$, take only one effective mark at 7 from 70 and 210 for high and pure terms. Indeed the discount at 7 is capped at $1-v_7$ and is already at that cap once six individual lengths are present. Equivalently use the [preceding event calculation](../markSmall60V/README.md#the-additional-event-in-region-1) with $Y_1$ in place of $Y_2$ in those cells. The mixed calculation still uses the two targets together. Keep the mark of 330 and the clipping in quarter 1 of $R_0$.

Nine margins are positive. The three negative margins do not exclude their cases. For each of those cases apply [the individual placement inequality](../moreRightFV/README.md#recovering-placements) with the unrounded margin including the singleton credit. Retain all the earlier restrictions in forming the maximum of each price vector. Take the union of possible addresses for B and C, where only the prescribed relative ninth of 270 changes and both projected domains coincide.

| Remaining tags | Newly restricted moduli | Next comparison |
|---|---:|---|
| `0BS2` and `0CS2` | [297](supportBC.txt) | [Third of 180](dual180.md) |
| `0DS2` | [76](supportD.txt) | [Third of 198, quarter of 280 and rectangle of 462](../closeSameDV/README.md) |

The two calculations exclude all three remaining cases. This proves that the two eighths differ. The assertions on private points and columns follow by [exchanging the two classes](exchange.md), independently of the twelve comparisons.

## Verification

The [verifier](check.py) uses [nine integer lists](weights.gz) with 1,582 tests over the twelve comparisons. The [fast](fast.txt) and [signed](signed.txt) tables both retain the three negative margins. The [physical audit](audit.py) checks [377,664 projections and 29,700 cells](audit.txt) with multiplicity, including 540 instances with five individual columns in $R_1$. The [price check](review.py) performs [27,918 direct integrations](review.txt) over clipped tests. The [two tables](support.py) check the permitted addresses used for the next comparisons. No later result is used to calculate them.

First regenerate [the preceding table](../markSmall60V/README.md#verification). Use [the external files and evaluators](../grouped40V/README.md#verification) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
for branch in BC D
do
    python3 -B support.py "$NOTE25" "$UPDATE" --signed "$branch" | diff -u "support$branch.txt" -
done
~~~

Continue with the verifiers in the last column of the table.
