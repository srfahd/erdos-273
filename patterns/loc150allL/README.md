# Locating 150 in 0101100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and word `0101100`. Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42 respectively. **The class at 150 lies in $R_0$ and has a private point there.** In particular its digit at 5 differs from those of 10 and 30.

## Proof

By the [two possible locations of 210](../odd210L/README.md), either 210 is in $R_0$ or it is in $R_1$. The [earlier placement theorem](../pin210L/README.md) already gives the result in the former case. Suppose 210 lies in $R_1$. We know [100 has an odd residue](../odd100L/README.md) and [150 lies in one of the two large regions and has a private point](../odd150L/README.md). Suppose 150 lies in $R_1$.

Use the [transformed regions](../routes389/README.md#proof). Charge 10, 22, 28, 40, 70, 88 and 100 on both large regions. Charge 30 in region 0, and 42, 60, 66, 150 and 210 in region 1. Use all [35 geometries](../loss0100/README.md#geometry). In particular every test retains the charge of 70. There is no further restriction on 180, 198, 270, 330, 396 or 420.

| Branch | 250 | 126 | Weight file |
|---|---|---|---|
| `X` | Small parity | Any region | Suffix `B` |
| `Y` | Large parity | 0, 3 or 5 | Suffix `B` |
| `F` | Large parity | 1 | Suffix `F`, sometimes followed by three binary digits |

An absent 250 or 126, or one missing the free grid, can be assigned a nominal small destination. Hence `F` may assume that 250 and 126 both occur.

## Quarter comparison

Follow the [quarter calculation](../even100C/README.md#reduction-to-quarter-tests). Write $q=\lfloor x/2\rfloor\bmod8$. After normalizing 28 to even $q$ and 40 to $q\equiv s\bmod 4$, the parities of $q$ for 60 and 100 are $h,k$. These are the three binary digits $shk$ in the transcripts. In `F` put 126 on third $y=0$ modulo 9 within region 1. Let $f$ equal 1 in `F` and 0 otherwise.

In the two small regions keep the original charges without discounts. On the large regions the compulsory lengths are

```math
\begin{aligned}
1000 w_5&=200+200[z=0]+40[z=1]+8f\\[1pt]
&\qquad+40[q\equiv k\bmod 2]+200[q\equiv s\bmod4]+200[z=1,\ q\equiv h\bmod2],\\[1pt]
7w_7&=[q\equiv0\bmod2]+[z=1]\big(1+f[y=0]\big),\\[1pt]
11w_{11}&=1+[z=1].
\end{aligned}
```

At 5 use 10, 30, 150, possibly 250, then 100, 40 and 60. At 7 use 28, 42 and possibly 126. At 11 use 22 and 66. The large regions have $n$ retained rows each with full binary width, where $77\le n\le 81$ and the counts may differ between regions. In `F` the marked third supplies at least $n-54$ of the retained rows in region 1. Use [the binary and ternary compression](../even100C/README.md#sorting-and-prices) with no additional row restrictions.

Apply the [digit correction](../even100C/README.md#discounts-before-compression) in both regions. By [the private points of 70 in both progressions](../trace70allL/README.md) its digit $G$ at 5 differs from those of 10 and 30. Those two digits differ by the [private point of 30](../routes389/README.md). Thus at most $e=2+z$ digits remain available off $G$ after excluding 10 and, in region 0, also 30. Use the extra $1/7$ from 70 on $G$. No digit of 210 is prescribed.

## Verification

In every geometry the two branches `X` and `Y` use the same file with suffix `B`. For 15 geometries the suffix `F` gives a single additional file. These files contain only whole-region tests. For the other 20 geometries branch `F` uses one file per orientation. Recompute the prices separately for each branch and orientation.

The [audit](audit.txt) covers all 524,288 nominal choices of the six geometry coordinates, the two additional destinations and the binary positions before normalization. The 210 files give 840 comparisons. Counting each file once gives 14,218 tests, 26,869 shape records, 16,096 increment inequalities and 10,181 slope records. The [first calculation](replay.txt) and [second calculation](confirm.txt) give minimum normalized floors of 1546573415 and 1546573417 units of $10^{-15}$, both in `551O-F000`. These positive margins contradict the nonpositive comparison required for a cover. The digit restrictions in the conclusion now follow by divisibility and the private point of 150.

## Exchanges with 100 and 250

Use original coordinates. Take $m=100$ or $250$. If $m$ is present, consider its private points outside $R_0$. Suppose these meet **at most one progression modulo 6**. Allow an absent $m$ as well. Delete 150 and, if present, $m$. Then **the resulting gaps in $R_0$ occupy at least two residues modulo $m$**.

Indeed all gaps outside $R_0$ are private points of $m$. If there are any, they lie in one progression modulo 6 and agree modulo 50, hence lie in one class modulo 150. Use 150 there, or omit it if there are no such gaps. If a single class at $m$ covered the remaining gaps in $R_0$, this would contradict the theorem. The exchange preserves the word and frame, and insertion of 250 is allowed because 251 is prime.

* For either odd class the hypothesis holds automatically, since 6 covers the third odd progression. If it agrees with 30 modulo 5 then its entire trace in $R_0$ is covered by 30. Consequently the private points of 150 occupy both lifts modulo 300 for $m=100$, or at least two lifts modulo 750 for $m=250$.
* Assume 250 is absent or even. Then the gaps in $R_0$ are just the private points of 150. If these lie in one class modulo 750 under this assumption, then 250 must be even and have private points in both free even progressions modulo 6.

Still assuming 250 absent or even, **the gaps in $R_0$ after removing 100 and 150 occupy at least two residues modulo 250**. Indeed remove 250 too if present, with no change to these odd gaps. All even gaps agree modulo 50 and are 2 modulo 4, since 4 covers 0 modulo 4. One even class at 100 can cover them. All gaps in $R_1$ belong to the old class at 100, so one class at 150 there suffices. If the gaps in $R_0$ could be covered by one class at 250 then both the parity of 100 and the location of 150 would be contradicted. In particular, if the private points of 150 under this assumption lie in one residue modulo 750, then 100 must differ from 30 modulo 5.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and run in this directory with assertions enabled. Both main calculations accept a final `--fast` after building the [optional accelerators](../col88/README.md#reproduction).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~
