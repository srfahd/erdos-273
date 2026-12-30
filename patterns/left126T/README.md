# The third of 378 after locating 270 with 30

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements yielding the digit of 70](../digit70T/README.md#conditional-theorem). Thus the geometry is `555T`, orientation `111`, with witness sets `023` and `0123`. The progression $R_0$ of 30 contains 150 and the progression $R_1$ of 42 contains 210.

**The residues of 126 and 378 agree modulo 9 and differ modulo 7.**

## Proof

By [the comparison at 240](../finish240T/README.md), 270 lies in region 0. Both [126](../force126T/README.md) and [378](../moreLeftT/README.md) lie in region 1 and have private points. Suppose the ninth of 378 is outside the third of 126.

### Positions

Use [the comparison at 336](../opp336T/README.md#proof), now putting 336 on the half of 28 in region 1. In region 0 keep the same two choices for the digit of 270 and the same omission of 70 in quarter 3. Use ninth zero there for 270. In region 1 put 126 on third zero and use [the common third of 198 and 396](../leftUnionT/README.md). Exchanging thirds one and two allows their common third to be taken as $d=0$ or $1$. Transport the ninth of 378 by the same permutation.

The six positions of a tag are as follows.

1. The quarter $r=0,1,3$ of 88, using the exchange of quarters 0 and 2. Prescribe transformed residue $2r$ modulo 8 at 88 and count its column at 11 in that quarter.
2. The digit case `D` or `F` of 270. The substitutions on its ninth and the physical bounds are [unchanged](../left462T/README.md#two-digits-on-the-ninth-of-270), with zero marks at 7 on quarter 3 of region 0 as in [the omission of 70](../opp336T/README.md#removing-one-trace).
3. The eighth of 112. For $r=3$ normalize this eighth to zero by the exchange of even quarters and of their children. Otherwise `8` keeps only its half.
4. The half $h=0,1$ of 396. For $r=1$ the symbol `9` leaves the half free.
5. The common third $d$. For $r=1$ the symbol `3` leaves the third free and neither 198 nor 396 is counted physically. Otherwise count 198 in that third and 396 in its intersection with half $h$ at 11. Prescribe transformed residue $2h$ modulo 4 at 396. The mixed prices only need region 1 for both ternary positions.
6. The eighth of 336. Use `9` to keep only its half, except in `3F011`. In this prefix 112 is already on eighth zero. Exchanging the children of quarter 2 gives the possibilities 0, 2 and 4 for 336.

For a prescribed eighth $v$ of 112 or 336 require transformed residue $2v$ modulo 16 and count the column at 7 on its eighth within its support, capping at four compulsory individual columns before marking 70 and 210. In all cases take the extrema for the physical high, pure and intersection bounds over the two positions 1 and 2 for the ninth of 378. These represent all six admissible ninths, since within a third nothing else in the physical counts of region 1 distinguishes its three ninths.

### Joining the disjoint supports

Apply [the disjoint union calculation](../union198T/README.md#combining-disjoint-ternary-supports) on every region 1 test to the mixed prices of 126 and 378, as in [the earlier calculation on a third and a ninth](../union126T/README.md#proof). Only the calculation is needed here. Each requires one singleton column at 7 and has the full binary width. Keep 126 for the indicator on their union, moving 378 to the end of the priced list before the missing 150 and giving 378 price zero. Both labels are compulsory.

The union has width $4/9$. After compression it occupies the inner third and one sixth of the outer strip. At fixed binary rank the other mixed indicators are constant on the latter strip. The discount at rank zero of 5 in region 1 is constant across the ternary rows because 270 is in region 0 and none of the physical singleton lengths at 5 in region 1 varies with the ternary row. Hence use the weighted average with weights $5/6$ and $1/6$ at ternary depths two and one respectively for the merged indicator, rounding prices upward. This also applies when grouping 70 and 210. Keep the original physical counts at 7 with separate indicators for 126 and 378.

The twenty positive margins exclude disjoint ternary supports. If the two classes also agreed modulo 7, the class of 126 would contain the class of 378, contradicting the private point of 378.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 2,552 regional tests including 458 grouped tests. The smallest certified margin in units of $10^{-15}$ occurs in `0F8019` and is 1009132626 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) enumerates 13,824 placements before normalization, checks 629,440 projected residues and recomputes physical and rank profiles and the averaged prices. It also recomputes 180 distinct union requests, including grouped ones, by splitting the outer ternary strip directly. Of 93,060 increments, 91,884 equal the result with a single rounding after integration and 1,176 are rounded up by one further unit. The comparison keeping only the replacement saving has a negative minimum and is not used for the contradiction.

Use the [same external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
