# Locating 150 when 70 has no private point in the progression of 30

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and word `0100100`. Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42 respectively. Suppose 70 has no private point in $R_0$. **Then 150 lies in $R_0$ and has a private point there.** In particular its digit at 5 differs from those of 10 and 30.

## Proof

Use [the placement of 210](../near0100/README.md#consequences-at-210) in $R_1$, [the odd residue at 100](../even100C/README.md), [the placement of 126](../trace126/README.md) in $R_1$ and [the two choices for 150](../trace150/README.md). Suppose 150 lies in $R_1$. As in that last comparison charge 70 only in region 1 and leave 198, 250, 270, 330 and 396 free. Use all [35 geometries](../loss0100/README.md#geometry).

Follow the [quarter comparison](../even100C/README.md#reduction-to-quarter-tests), with three changes.

* Use three binary digits $shk$ in the filenames. After normalizing 28 to even $q$ and 40 to $q\equiv s\bmod 4$, the other two digits are the parities of $q$ for 60 and 100. In region 1 put 126 on third $y=0$. There is no restriction on the third of any other label.
* On the two small regions keep the original prices for each geometry without any discounts. On the large regions the compulsory lengths are

```math
\begin{aligned}
1000 w_5&=200+200[z=0]+40[z=1]+40[q\equiv k\bmod 2]\\[1pt]
&\qquad+200[q\equiv s\bmod4]+200[z=0,\ q\equiv h\bmod2],\\[1pt]
7w_7&=[q\equiv0\bmod2]+[z=1]\big(1+[y=0]\big),\\[1pt]
11w_{11}&=1+[z=1].
\end{aligned}
```

At 5 use 10, 30, 150, 100, 40 and 60. At 7 use 28, 42 and 126. At 11 use 22 and 66.

* In region 0 omit 70 throughout, including in the [digit correction](../even100C/README.md#discounts-before-compression), so $B=0$ there. In region 1 the digit $G$ of 70 differs from that of 10 by [the private point in this region](../near0100/README.md). Use $e=3$ available digits off $G$ after excluding 10, and the additional $1/7$ from 70 on $G$. No digit of 210 is prescribed.

A filename ending in `all` uses the same weight file for all eight orientations. Recompute the prices separately in each orientation. A geometry without such a file has one weight file for each orientation. These two conventions concern the weights alone. The tests in the common files use whole regions.

The [audit](audit.txt) covers all 65,536 nominal choices of geometry and binary positions before normalization. The 168 files cover 280 comparisons, using 16 common files and 152 individual files. Counting each file once gives 12,347 tests, 18,930 shape records, 25,341 increment inequalities and 14,441 slope records. The [first calculation](replay.txt) and [second calculation](confirm.txt) give minimum normalized floors of 225385267 and 225385269 units of $10^{-15}$, both in `555T-111`. Both minimum margins are positive, contradicting the nonpositive comparison required for a cover. By the [comparison of gaps modulo 1050](../trace150/README.md#a-private-point-in-region-0), 150 also has a private point.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and run in this directory with assertions enabled. Both main calculations accept a final `--fast` after building the [optional accelerators](../col88/README.md#reproduction).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~
