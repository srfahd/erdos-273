# Locating 336 when 88 lies in quarter 3

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to locate 280](../half280Q/README.md#conditional-theorem). Take word `0100100`, geometry `555T` and orientation `111`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42. In [the normalization at 88 and 112](../tripleDV/README.md#the-688-positions) take quarter $q=3$ for 88 and eighth $i=0$ for 112.

**The class at 336 lies in $R_1$ on the half $H$ of 28 and has a private point.**

## The positions

Suppose 336 is absent or fails the stated location. Take the 172 tags `3dL0yueh` of [the triple comparison](../tripleDV/README.md#the-688-positions). In $R_1$ the third of 198 is $y$, the ninth of 378 is $u$ and the third and half of 396 are $e,h$. Put 126 on third 0. Keep [the positions and counts used to locate 280](../half280Q/README.md#proof) with these changes in the transformed price domains.

* Use $x\equiv0\bmod4$ for 280, by the cited result.
* Allow $x\not\equiv4\bmod12$ at 336. This allows absence by nonnegativity.

Use suffix R with 400 free except when $y=e\ne0$, $h=1$ and $3\mid u$. These conditions pick out six tags

```math
\mathtt{3BL01011},\quad\mathtt{3BL01311},\quad
\mathtt{3CL01011},\quad\mathtt{3CL02021},\quad
\mathtt{3DL01011},\quad\mathtt{3FL01011}.
```

In each of the six tags use the following alternatives for 400.

* N allows odd transformed parity, including absence by nonnegativity.
* For even transformed parity take $x=2t$ and prescribe $t\equiv s\bmod8$ with suffix $s=0,1,2,3,4$. The exchanges of sibling eighths $5\leftrightarrow1$, $6\leftrightarrow2$ and $7\leftrightarrow3$ preserve the eighth 0 of 112 and all prescribed quarters. Carry all finer descendants along. This includes any position of 352, which has no prescribed binary restriction. Both the required half of 280 and the violating address set of 336 are preserved.

This gives $166+6\cdot6=202$ comparisons.

## Physical counts and prices

Retain the individual counts at 7 and 11, the grouped pair 70 and 210, the mark at 330 and the rectangle of 462 in $R_1$. Keep [the two unions and variable discount](../end0BCDV/README.md#where-the-excess-discount-goes) under the original conditions. In $R_0$ the credits and clipping are unchanged.

For a prescribed eighth of 400, impose $x\equiv2s\bmod16$ in its price. On the physical cells of that eighth in $R_1$, increase the compulsory individual length at 5 by 40 thousandths whenever the result is at most 648 thousandths. Indeed $400=16\cdot25$. The only omitted increment would increase 648 to 688 in eighth 1 on the ninth of 270. Its full mixed price remains. The ordinary eight ninths still have identical length profiles. The ninth of 270 has weakly greater length on every binary column. Thus the same variable discount rule applies.

Use [the 296 additional deductions](../all296DV/README.md#the-constant-part-of-an-intersection) before compression in $R_1$. The individual counts at 7 and 11 before mixed marks are both at most five, and the length at 5 is at most 648 thousandths. The extra mark at 400 adds no duplicate deduction, since 400 has neither prime 7 nor prime 11. Keep both 280 and 336 among the 296 labels. Neither was individually marked. Use [the same address calculation](../all296DV/README.md#summing-at-a-consistent-address), including zero for absence when maximizing corrected prices.

All margins are positive. Removing a redundant class at 336 would preserve the hypotheses, including privacy of 270. This proves the private point assertion.

## Verification

The [verifier](check.py) uses [22 integer lists](weights.gz) on 25,850 regional tests per mode. Use the B lists for C and D lists for F. For each of B and D use six lists indexed by the alternative at 400 and five for suffix R. In R use the two halves $h$ separately when $y\ne e$, and likewise when $y=e=0$ or when $y=e$ and $h=0$. One more list handles $y=e\ne0$, $h=1$ and $3\nmid u$. Recompute the prices and physical counts at every position. Normalize the base, credit and each of the 296 gains separately by total regional weight, round each down in units of $10^{-15}$ and sum. The smallest final floor is 1509904191 at `3BL010111` in both [fast](fast.txt) and [signed](signed.txt) arithmetic.

The [audit](audit.py) checks [2,752 raw placements, 6,357,344 projected addresses and 381,636 physical cells](audit.txt) with multiplicity. For the increments [the separate integration](../all296DV/intervals.py) checks 58,444 rates and 3,472,178 address corrections. The [price review](review.py) checks [168,025 union prices and 12,925 clipped prices](review.txt) by direct integration.

Reproduce [the placement of 280](../half280Q/README.md#verification) first. Use [the external inputs and evaluators](../even420V/README.md#verification) from this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~

## Combined replay

After locating 280, the [combined check](replay.py) covers [718 comparisons and 95,223 regional tests per mode](check.txt). It starts with the 688 positions for 280 and checks the partition into three blocks, including the six splits at 400. Thus **336 lies in the progression of 42 on the half of 28 throughout the family**, independently of 88 and 112. With `--full` it regenerates all twelve transcripts. Run from this directory.

~~~sh
python3 -B replay.py | diff -u check.txt -
python3 -B replay.py --parallel 4 --full "$NOTE25" "$UPDATE"
~~~
