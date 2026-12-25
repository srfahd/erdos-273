# The residue of 60 in profile (0,11)

**Fahd AfwAllah** · 25 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

**Conditional result.** Under the [same external hypotheses and initial restrictions](../cut339/README.md), for each of the 36 pairs with signature $(0,11)$, any covering must have $a_{60}\equiv0\pmod4$ in translated coordinates. Here 36 has residue divisible by four and 72 has odd residue. We have not independently derived all the external estimates.

## The narrow row

Suppose the necessary even class at 60 has residue 2 modulo 4. After removing the class at 16, its three available binary addresses are 6, 10 and 14 modulo 16. Use the [three-column comparison](../cut339/README.md#a-class-with-three-available-columns). In the even region containing the class at 36, called region 0 at the representative, one row now has only three columns. The checker enumerates all pairs, verifying the row widths and availability of the three addresses. The other two even regions have all widths seven and use the same half weights as before.

Write $x$ for the compressed column index starting at zero. At binary rank 2, the three-column address is active at $x=2$ and inactive at $x=3$ if 60 is assigned here. In region 0 the rows sorted by width have sizes 7, 7, 3. Ternary rank 1 consists of the last two rows. Across them there are three available positions at binary rank 2, two of which activate 60. At ternary ranks at least 2 both positions are available and only one activates 60.

For each fixed allowed sublist, increasing the active fraction from one half to two thirds gives an upper bound on the low charge at a given rank. Indeed, the caps are unchanged by 60, all other activities agree within the rank and the charge is nondecreasing under addition of 60. Thus before applying the ordered marginal bounds we may use the mixture of depth 2 with weight $2/3$ and depth 3 with weight $1/3$ throughout this region. The comparison only overestimates the charge where both columns are available. At other binary ranks the two depths give the same activity. If 60 is assigned elsewhere it contributes nothing to the sublist in question.

Take the mixture of the two upper price lists with upward rounding. The [checker](check.py) uses the same weighted tests, joint deduction, parity restrictions and symmetry checks as in [profile (11,2)](../cut339/README.md). In particular no common vector of high charges is fixed in advance. The tree splits on 30, then on 42, 60 and 66 where necessary. Insert 88 or 66 arbitrarily if absent. For 66 any odd residue with no effect on the free domain may be moved to region 5. All remaining branches give strictly positive margins.

| Parity of 88 | Leaves | Region tests | Least margin, floor at scale $10^{15}$ |
|---|---:|---:|---:|
| Even | 9 | 443 | 10378275991 |
| Odd | 12 | 572 | 14219607921 |

## Replay

Set `NOTE25` as in the [375 calculation](../case375/README.md#replay) and run in this directory.

~~~sh
python3 -Bu check.py "$NOTE25" --fast
python3 -Bu audit.py "$NOTE25" --fast
~~~

Compare [replay.txt](replay.txt) and [audit.txt](audit.txt). The [audit](audit.py) prices the exact active and inactive fractions in each rank with separate rounding, using the same [multipliers](cert.json.gz). Both commands also work without `--fast`. The optional [search](search.py) takes the same arguments and dependencies as the [even-even search](../even339/README.md#replay).
