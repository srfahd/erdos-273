# Private points of 70 in both large progressions in 0101100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and word `0101100`. Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42 respectively. **The class at 70 has a private point in each of $R_0,R_1$.** In particular its digit at 5 differs from that of 30.

## Proof

The [earlier private point theorem](../point70L/README.md) already gives a private point in $R_1$. Suppose 70 has no private point in $R_0$. Then [210 must lie in the progression of 42](../point70L/README.md#consequences-at-210-and-420). Also [100 has odd residue](../odd100L/README.md) and [150 lies in a large region](../odd150L/README.md).

In the [transformed regions](../routes389/README.md#proof) charge 10, 22, 28, 40, 88 and 100 in both large regions. Charge 30 in region 0, and 42, 60, 66, 70 and 210 in region 1. In region 0 every point of 70 has other coverage, so apply the [sublist bound](../rederive339/README.md#compression-and-one-hand-calculation) without 70. This removes no compulsory length at 5. Use the [35 geometries](../loss0100/README.md#geometry). There are no additional restrictions on 126, 180, 198, 270, 330, 396 or 420.

| Branch | 150 | 250 | Length at 5 from 250 in thousandths |
|---|---|---|---:|
| `N` | Region 1 | Either parity | 0 |
| `C` | Region 0 | Small parity | 0 |
| `F` | Region 0 | Large parity | 8 |

An absent 250 can be charged on the small parity. Thus in `F` we may assume that 250 occurs.

## Quarter comparison

Follow the [quarter calculation](../even100C/README.md#reduction-to-quarter-tests). Write $q=\lfloor x/2\rfloor\bmod8$. After normalizing 28 to even $q$ and 40 to $q\equiv s\bmod 4$, the parities of $q$ for 60 and 100 are $h,k$. These are the three binary digits $shk$ in the transcripts. In the two small regions keep the original charges without discounts. In the large regions let $r$ be the region of 150 and use

```math
\begin{aligned}
1000 w_5&=200+200[z=0]+40[z=r]+8[\mathrm{branch}=F]\\[1pt]
&\qquad+40[q\equiv k\bmod 2]+200[q\equiv s\bmod4]+200[z=1,\ q\equiv h\bmod2],\\[1pt]
7w_7&=[q\equiv0\bmod2]+[z=1],\\[1pt]
11w_{11}&=1+[z=1].
\end{aligned}
```

At 5 use 10, 30, 150, possibly 250, then 100, 40 and 60. At 7 use 28 and 42. At 11 use 22 and 66. All lengths are independent of the row in a large region, so sorted binary weights apply unchanged on every retained row.

Use no [digit correction](../even100C/README.md#discounts-before-compression) in region 0. In region 1 the digit $G$ of 70 at 5 differs from that of 10 by its private point there. Use at most $e=3$ available digits off $G$ after excluding 10, and the additional $1/7$ from 70 on $G$. No digit of 210 is prescribed.

## Verification

A filename ending in just the branch letter uses one weight file for all eight orientations. Recompute the prices separately in each orientation. Other files specify the three binary digits in addition to the letter.

In branches `N` and `C` one whole-region file per geometry suffices. In `F` the same is true for 24 geometries. The other 11 geometries, `330`, `331T`, `333D`, `333T`, `335D`, `335T`, `550`, `551T`, `553T`, `555D` and `555T`, use eight orientation files each.

The [audit](audit.txt) covers all 262,144 nominal choices of the six geometry coordinates, the two destinations and the binary positions before normalization. The 182 files cover 840 comparisons. Counting each file once gives 11,232 tests, 21,937 shape records, 8,145 increment inequalities and 5,475 slope records. The [first calculation](replay.txt) and [second calculation](confirm.txt) give minimum normalized floors of 1097916766 and 1097916767 units of $10^{-15}$, both in `555T-F111`. These positive margins contradict the nonpositive comparison required for a cover. Finally, agreement with 30 modulo 5 would put the entire trace of 70 in $R_0$ inside 30.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and run in this directory with assertions enabled. Both main calculations accept a final `--fast` after building the [optional accelerators](../col88/README.md#reproduction).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~
