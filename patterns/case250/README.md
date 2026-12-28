# Six necessary placements when 88 and 250 avoid the large parity

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem). Suppose each of 88 and 250 is absent or has an even residue. Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively.

**The classes at 198, 330, 378 and 396 must occur in $R_1$. The classes at 270 and 280 must occur with odd residues. All six have private points.**

The [word reduction](../quarters1103/README.md) leaves only `0100103`. The [placement table](../locate210/README.md) puts us in case `C`, with 150 in $R_0$ and 210 in $R_1$. The [next comparison](../case150/README.md) excludes 198 in $R_0$. Apply the six exclusions below in order. An absent class may be assigned a nominal small destination. Once all six placements are forced, deleting a redundant class at any of their moduli preserves the hypotheses and contradicts its necessity.

For example, the residue of 280 must differ from the residues of 10, 28, 40 and 70 modulo those moduli respectively. Equality for any one of them would put all of 280 inside the smaller class.

## The comparisons

Use the [same prices as in the V files](../locate210/README.md#compulsory-lengths-at-5), keeping 210 in $R_1$. In transformed coordinates use region 0 for $R_0$ and region 1 for $R_1$. Write S for the two small regions together, or the small parity for a label prime to 3. Throughout, keep 198 outside region 0. The classes in this table stay among the 517 mixed labels. Their combined charges are maximized over the indicated destinations.

| File prefix | Additional assumptions for this file | Destinations excluded |
|---|---|---|
| `R` | None | 330 in 0 or S |
| `H` | None | 270 in S |
| `L` | None | 280 in S |
| `X` | 330 in 1, 270 and 280 on the large parity | 198 in S |
| `K` | Same as `X`, with 198 in 1 | 378 in 0 or S |
| `Z` | Same as `X`, with 198 in 1 | 396 in 0 or S |

The 6,144 tuples of case `C` already specify the destination of 198. Extend them by four choices each for 330, 270, 378 and 396, and by two for the parity of 280. Assigning each failed extension to the first applicable row gives 3,141,632 excluded and 4,096 deferred. In each of the 2,048 underlying tuples there remain two possible destinations of 270.

## Verification

The 210 certificates contain 10,184 tests and 33,183 shape records. The [integer calculation](replay.txt) and the [second calculation](confirm.txt) give minimum normalized margins of 1343154402 and 1343154404 at scale $10^{-15}$ in `K-333T`. The [audit](audit.txt) enumerates the extensions and checks both transcripts.

Use the [two external directories](../choice389/README.md#replay) and run in this directory. The first two commands accept `--fast` after the worker count for the optional [Note 25](../case375/README.md#replay) and [mixed](../loss0100/FAST.md) helpers respectively.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~
