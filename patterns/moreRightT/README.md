# Four more necessary classes when 270 lies with 42

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements of the comparison at 280](../even280T/README.md#conditional-theorem) and suppose 270 lies in the progression $R_1$ of 42. In particular we are in `555T` with orientation `111` and witness sets `023` and `0123`.

**The classes at 112 and 240 have odd residues. The classes at 378 and 396 lie in $R_1$. All four occur. At 240, 378 and 396 there are private points.**

## Proof

Use [the three placements forced by 270](../right270T/README.md). In transformed coordinates prescribe even parity for 250 and residue 4 modulo 6 for both 198 and 330. Use the same nine choices $r$ and $vh$ for 88 and 420 and the same comparison over all ninths of 270.

For each choice, separately test absence or even parity of 112 and of 240, then absence or location outside $R_1$ for each of 378 and 396. For the first two use odd transformed parity at the tested label. For the last two exclude residue 4 modulo 6 at the tested label. Assign a nominal even address in case of absence.

On every physical fibre of either region add 8 to $1000a$ for 250. In region 1 mark 330 at 11 in the [joint comparison](../halves02/README.md#one-pair-and-additional-marks). Use 198 only in the mixed prices. Leave the other physical lengths, marks and supports as in [the previous comparison](../right270T/README.md#proof). No other individual length at 5 depends on the ternary ninth, so the same sorting and maximization apply. The 36 positive base floors exclude all tested possibilities.

The class at 112 also has a private point **unless it lies in quarter 1 and both 100 and 150 use the fifth digit at 5**. Indeed, deleting a redundant 112 can only decrease the number of available columns in the [grid tests](../liftR1/README.md#two-tests-on-the-same-grid). All existing witnesses persist. By the necessity of 112 just proved, the first witness set must therefore grow to all four quarters. Only the quarter containing 112 can change, so this must be quarter 1. The [first witness there](../liftR1/README.md#conditional-theorem) forces both lifts to use the fifth digit. This reasoning does not infer a private point from a second witness in the same quarter, since 112 occupies only one of its two eighths.

For 240 use [the private point already proved](../spot240/README.md). This also excludes the progression of 6, so 240 lies in one of the two large regions. For 378 and 396 use deletion as in [the previous comparison](../right270T/README.md#proof). The class at 378 has type 7 and removing it reduces the number of available columns in the second test. Removing 396 of type 11 can only enlarge the grid to be covered. Neither affects the first region. If either deletion preserved coverage it would contradict the corresponding comparison.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 2,961 regional tests including 808 grouped tests. At `3-11-396` the minimum base floor is 3631111063 and the minimum including credit is 3971444215 in units of $10^{-15}$ in [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 1,132,992 projected residues, physical and rank profiles, mixed support lengths, averaged requests and grouped prices.

Use [the external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
