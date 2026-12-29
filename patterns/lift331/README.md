# The placement of 180 in 331D at orientation 1111

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. **The cases `331D-1111-ELL`, `331D-1111-ESL` and `331D-1111-ESS` are impossible.** We leave 240 and 420 unrestricted. The [orientation and parity codes](../double1111/README.md) put 270 in the region of 42 and 112 in the half of 28. Here the last two letters specify the parities of 352 and 448, respectively.

Use [the two disjoint pairs](../extend355/pairs.md) and [the row deletions](../extend355/README.md#proof-of-the-comparison). The six entries of `331D` are $(3,3,1,5,5,0)$ in the order 108, 162, 486, 96, 192, 256. In region 3 discard the twelve widest rows for 108 and 162, leaving 15 of width 48 and 27 of width 16. The [common wide residue](../wide33/README.md) gives this pattern directly. Region 5 loses twelve columns per row for 96 and 192, leaving 54 rows of width 36. Discard one row in region 1 for 486. Thus regions 0 and 1 retain 81 and 80 rows respectively, each of width 128 before binary subdivision. Charge 256 at one address on the large parity.

Use [the eight cases and physical lengths](../double1111/README.md#partition) separately for each pair of parity letters in the statement. In region 1 compare the third of 180 to the ninth of 270 and include all possible positions of the third of 126. Use the same bounds after deletion of an arbitrary row as in `551D`. When 180 occupies a small region, split by whether 198 is in region 1. Keep the [support correction for the unlisted moduli](../tail355/README.md) throughout. At a large-region test the discount on a class prime to 5 uses the minimum over the physical octants and rows before any deletion. Taking a minimum on each row and then the minimum over all rows gives a bound valid for every compatible residue of the unlisted modulus.

## Verification

The [verifier](confirm.py) checks all 24 cases with 18 weight vectors. In each parity case both `110` and `111` use the same vector, as do `100` and `101`. The two comparisons in each pair use prices calculated on their respective physical grids. The [exact replay](replay.txt) uses 2,530 regional tests, counting each use, with 1,079 double events and 544 sets of widths. The smallest normalized margin times $10^{15}$ rounded down is 15,459,415,411.

Run the following command here with [the two external inputs](../choice389/README.md#replay). The flags `--fast --paired` enable the optional integer accelerators.

~~~sh
python3 -Bu confirm.py "$NOTE25" "$UPDATE"
~~~

## Transfer to 333D

Move 486 from region 1 to region 3. Region 1 regains a full row of width 128 before subdivision, while region 3 loses one more widest row, leaving 14 of width 48 and 27 of width 16. The same [eight cases](../double1111/README.md#partition) and tail correction apply. Recompute the prices with these widths while retaining all eighteen vectors of weights and orders from `331D`.

In `333D-1111` for each of `ELL`, `ESL` and `ESS`, **the positions `010`, `100`, `101`, `SN` and `SY` are impossible**. Here `SN` and `SY` exhaust both small regions. Thus 180 must occupy the even half of region 0 or the odd half of region 1. The transfer leaves both relations of its third to the ninth of 270 possible in the latter half.

The [signed comparison](transfer.py) gives the two normalized margins and the change in normalized demand. Each column uses the same factor $10^{15}$ and is rounded down separately. Only the areas change in the demand calculation. Region 0 is unchanged and the verifier checks zero physical excess in region 1. With total test weight $W$, the change in normalized demand is

```math
 \frac{\sum_j v_j(A'_j-A_j)}{256\cdot243\,W},
```

where $v_j$ is a regional test weight and $A_j,A'_j$ count retained cells in the two grids. All 24 changes in demand are positive. The corresponding upper bounds on cost grow faster, reducing every normalized margin by between $0.000122$ and $0.000158$. The nine cases `000`, `110`, `111` started below $0.000063$ in `331D`, while the other fifteen started above $0.000207$. The negative signs in those nine comparisons indicate failure of these specific weights. They supply no evidence of an actual cover.

Reproduce the [24 comparisons on each grid](transfer.txt) from this directory. The same optional flags apply. The last line checks agreement with the stated signs, including the nine negative ones.

~~~sh
python3 -Bu transfer.py "$NOTE25" "$UPDATE"
~~~
