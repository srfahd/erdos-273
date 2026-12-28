# When can 70 lack a private point in the second large region?

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

Use [the assumptions and coordinates of the first-region theorem](../point70/README.md). Suppose 30 and 42 agree modulo 6. Their common large region has code 0, and the other large region has code 1.

**If 70 has no private point in region 1, the placement word must be `0000100` or `0001100`.** In particular 66 occurs in region 1 and 88 occurs with an odd residue in the original coordinates.

## Proof

Begin with the nine words starting with `00` in [the whole-region reduction](../whole389/README.md). Suppose 70 has no private point in region 1. This entire region remains covered if the contribution from 70 there is ignored. The [replacement argument](../point70/README.md#consequences-at-210) puts 210 in region 0.

For each of the seven words in the table apply the [whole-region comparison](../routes389/README.md). Use the actual prime powers of every label. For the placement maximum use **only region 0 for each of 70 and 210**. In the first calculation the single-region flag at 70 affects only that maximum. The second explicitly lists the contributing regions. All other placements are as specified by the word and the common restrictions at 10, 28 and 40.

| Word | Tests | Shape records | First floor |
|---|---:|---:|---:|
| `0000000` | 60 | 178 | 504051277 |
| `0000103` | 50 | 177 | 13629738422 |
| `0001000` | 66 | 178 | 3453440360 |
| `0001003` | 55 | 187 | 102587197636 |
| `0001103` | 69 | 179 | 16382279698 |
| `0001300` | 66 | 182 | 107829542129 |
| `0001500` | 72 | 183 | 77797617347 |

The [first calculation](replay.txt) and [independent calculation](confirm.txt) use normalized margins rounded down at scale $10^{15}$. Conservative rounding in the first calculation accounts for differences of one unit in some rows. The minimum in both calculations is 504,051,277. Each positive margin contradicts coverage. The remaining two words both put 66 in region 1 and 88 in the original odd parity. Missing labels could have been placed nominally in the excluded small parity. Removing a redundant label can create a private point of 70 in region 1, so a deletion argument needs care.

## Further restrictions

Under the same absence of a private point of 70 in region 1, neither 66 nor 88 can agree with 22 modulo 22. Otherwise its class would be contained in 22 and could be removed without creating a private point of 70 there. If 66 and 88 agree with one another modulo 22, **88 has a private point in region 0**. Indeed its part in region 1 is covered by 66, since agreement modulo 22 and the fixed region specify the class modulo 66. Its part outside both live odd regions is covered by 6. If it had no private point in region 0 we could remove it without creating a private point of 70 in region 1. This would contradict the placement restriction proved above.

If 70 meets 28 or meets 60 placed in region 0, the [argument for 420](../point70/README.md#consequences-at-210) forces 420 to have a private point. It also forces **420 into region 0** here. Otherwise move 420 to the remaining half of the region 0 lift of 70 and replace 70 by the class containing the old 420. The new 70 accounts for every point covered by the old 420, and all old contributions from 70 in region 1 were already covered by other labels. Region 0 is now covered without the new 70, contradicting the first-region theorem.

## Replay

Set `NOTE25` and `UPDATE` following [the earlier setup](../choice389/README.md#replay). In this directory run

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" --fast
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 4
~~~

The accelerator in the first calculation is optional. The last argument of the second is the worker count. With [the search dependencies](../priorities/README.md#replay), the numerical proposals can be regenerated in a new directory.

~~~sh
out=$(mktemp -d)
python3 -Bu search.py "$NOTE25" "$UPDATE" "$out"
~~~

The preliminary search uses the opposite omission to generate trial caps and orders. All prices are recomputed for the final search. Six proposals allow 210 in either large region, while `0001000` fixes it in region 0. Both exact calculations use the proved region 0 restriction throughout. The proof uses the [stored integer weights](whole.gz) independently of the numerical optimizer.
