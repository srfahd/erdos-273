# Five restrictions when 150 lies in the progression of 42

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem). Continue the [placement table for `0100103`](../locate210/README.md#conditional-theorem), where $R_0$ is the progression of 30 modulo 6 and $R_1$ that of 42.

* **If 150 is in $R_1$, each of 198, 330, 378 and 396 must occur in $R_1$, and 270 must occur with an odd residue.** All five classes have private points. The previous table also forces 210 in $R_1$ and 250 odd in this case.
* **If 250 is absent or even, 198 cannot lie in $R_0$.** Here the previous table forces 150 in $R_0$ and 210 in $R_1$.

For instance in the first case, since 396 is a multiple of 198, their residues differ modulo 198. The residues of 378 and 126 differ modulo 126. Otherwise a compulsory class would be redundant.

## The comparisons

In case `P`, keep 150 and 210 in $R_1$ and 250 on the large parity. Use the [same prices](../locate210/README.md#compulsory-lengths-at-5) as in the `P` files of the preceding step. In case `C`, keep 150 in $R_0$, 210 in $R_1$ and 250 on the small parity. Use the same prices as in the `V` files. The position of 210 changes only its allowed charge. Each file below restricts just **one** additional label, which retains its place in the mixed list. Other labels keep their previous freedom. Use a nominal small destination for an absent class.

| File prefix | Case | Additional label | Destinations excluded |
|---|---|---:|---|
| `X` | `P` | 198 | Outside region 1 |
| `R` | `P` | 330 | Outside region 1 |
| `K` | `P` | 378 | Outside region 1 |
| `Z` | `P` | 396 | Outside region 1 |
| `H` | `P` | 270 | Both small regions |
| `G` | `C` | 198 | Region 0 |

In `P` all 27 remaining geometries have the first five files. In `C` all 35 geometries have a `G` file. Every listed case has positive margin. Thus a placement outside the stated conclusions is impossible. In `P` removing a redundant class at any of the five additional moduli leaves the word and placement unchanged and would permit the excluded nominal destination.

## Verification

The [integer calculation](replay.txt) and the [second calculation](confirm.txt) give minimum normalized margins of 2587778143 and 2587778144 in units of $10^{-15}$ in `K-555T`. The 170 certificates contain 8,370 tests and 28,539 shape records. The [preceding audit](../locate210/audit.txt) includes the discount inequalities used by these calculations.

For counting, extend the 1,892 tuples in `P` by four regions for each of the five labels. Assign each exclusion to the first applicable row of the table. The only two choices left in each tuple are the large destinations of 270. Extend the 2,048 tuples in `C` by four regions for 198. The [audit](audit.txt) counts 1,935,672 excluded extensions, 3,784 deferred in `P` and 6,144 deferred in `C`. This calculation imposes no new restrictions in `F0` or `F1`.

Use the [two external directories](../choice389/README.md#replay). The first two commands accept `--fast` after the worker count for the optional [Note 25](../case375/README.md#replay) and [mixed](../loss0100/FAST.md) helpers respectively.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~
