# Locating 378 and 396 and testing parity at 240

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements used at 112](../left112T/README.md#conditional-theorem). In particular we are in `555T` with orientation `111`, 150 in the progression $R_0$ of 30, 210 in the progression $R_1$ of 42 and witness sets `023` and `0123` respectively.

**If 270 lies in $R_0$, the classes at 378 and 396 occur in $R_1$ and the class at 240 has odd residue. Each of the three classes has a private point.**

## Proof

Use [odd 112](../left112T/README.md). Keep [the same mixed prices, positions and physical comparison](../left112T/README.md#proof) with even transformed parity at 112. For each of the nine choices of the quarter $r$ of 88 and region and half $vh$ of 420, separately test absence or location outside $R_1$ for 378 and 396, then absence or even parity for 240. Thus exclude transformed residue 4 modulo 6 at the respective modulus in the first two tests, and require odd transformed parity at 240 in the third test. Give an absent class a nominal even address before transformation.

Write `r-vh-m-d-s` for a comparison testing modulus $m$. In `d=3` use only the region restriction for 198. Otherwise split by its third in $R_1$, using `d=0` for the third of 126 and `d=1` for either of the other two, which can be exchanged. On ninth $j$ in region $z$ add $z[j\bmod3=d]$ to $11c$. The mixed prices still prescribe only the region of 198.

Use `d=3` throughout $r=1$ and `0-10`, also in `0-11` for 396 and 240, and in `3-10` for 378. Split by the third everywhere else. Use `s=a` with no further restrictions except in the following four situations, all with `d=1`.

| Position | Test | Further restrictions |
| --- | --- | --- |
| `0-00` | 378 | `h0` and `h1` use 396 in $R_1$ on half 0 and half 1 respectively. |
| `3-00` | 396 | `k` uses 378 in $R_1$. |
| `3-00` | 240 | `u0` and `m` use both 378 and 396 in $R_1$, separating the two halves of 112. |
| `3-11` | 240 | `v` uses both 378 and 396 in $R_1$. |

In `0-00` prove the placement of 396 before that of 378. In `3-00` reverse this order. The tests at 240 may always use both placements. This gives an order without circularity. In `u0`, 112 lies on the half of 28. As 88 lies in quarter 3, exchanging quarters 0 and 2 and exchanging children of quarter 0 preserve all the prescribed addresses and both witness sets. Thus we may put 112 on eighth 0. In `m`, 112 lies on the other half. These two cases prescribe transformed residue 0 modulo 16 or 2 modulo 4 respectively at 112. The restriction on 396 applies only to the mixed prices.

### Physical changes

In `k`, `v`, `u0` and `m` count 378 at 7 on its ninth in region 1. In `u0` count 112 at 7 on eighth 0 of both regions except where four other compulsory singletons at 7 are already counted. In that case leave 112 in the mixed prices only. This gives a lower bound for the compulsory count with $7b\le4$. Use the [same marks and joint comparison](../halves02/README.md#one-pair-and-additional-marks), stopping at $6-7b$ marks, always including 70 and 210 in region 1. The [smaller pure coefficient and zero measure](../left112T/README.md#a-smaller-pure-coefficient-and-a-zero-measure) apply unchanged, since 112 is counted physically only on the half of 28.

For 378 in region 1 take the maximum high and pure bounds and the minimum intersection credit separately over its possible ninths, as [before](../left198T/README.md#proof). No other physical count varies inside a third there. Each third has three equivalent ninths and the audit checks all nine. The sorted bands at 5 are independent of this choice. Keep the singleton excess of 48 together with the mixed intersection savings. All 41 margins are strictly positive.

For privacy use [the deletion argument](../moreRightT/README.md#proof) at 378 and 396. Deleting a redundant 378 decreases the number of available columns in region 1 where active. Deleting 396 can only enlarge the grid to be covered there. In either case all second witnesses persist, the first region is unchanged, and the absence contradicts the comparisons. The private point at 240 [was proved earlier](../spot240/README.md).

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 4,296 regional tests including 1,023 grouped tests. The smallest certified margin in units of $10^{-15}$ occurs at `0-00-378-1-h1` and is 62754940 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) tests coverage of 4,032 configurations, including all seven nonempty sets of failed conclusions. It checks 1,290,352 projected residues, physical and rank profiles, mixed averages and grouped prices.

Use [the external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
