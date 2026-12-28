# The classes at 28 and 40 for 22 residues at 36

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

Consider finite coverings by congruence classes with distinct moduli $m=p-1$ where $p\ge5$ is prime. Use the same external hypotheses as in [the odd gap result](../odd389/README.md). These include the comparison for arbitrary moduli, the early cell bounds in [Notes 1–25](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1) and the ordinary ridge-four bounds in [Sergio Pérez's 27 December release](https://github.com/sergiopereez/erdos-273/releases/tag/partial-2026-12-27). No exclusion of a pair by that release is assumed here.

Use the frame

```math
(a_4,a_6,a_{12},a_{16},a_{18})=(0,1,2,2,0),\qquad a_{10}\equiv1\pmod2.
```

**Conditional theorem.** Suppose $`a_{36}\notin\{6,30\}`$ and $a_{36}\not\equiv3,5\pmod6$. Use residues in the standard ranges. Then **28 and 40 occur and each has a private point in the full covering. The residue at 40 is odd.** In particular its class is disjoint from 10 since 10 divides 40. There is no restriction on the residue or presence of 72. If 36 is absent it can be inserted at residue zero. The statement includes the three residues 10, 22 and 34 at 36. Every other residue covered by the theorem puts 36 inside one of 4, 6, 12 and 18.

## Proof

First suppose there is no odd residue at 40. By the [odd gap result](../odd389/README.md), 28 must have an odd residue. Insert 40 at an even residue if absent. This is the first family of comparisons below. It rules out all such covers.

Now 40 is present and odd. Suppose 28 is absent. In this second family 28 has zero price in all tests. The [telescoping bound](../rederive339/README.md#compression-and-one-hand-calculation) applies to every sublist, so the omitted label can keep its place in each order without contributing to the cost, as in [the calculation without 40](../drop40/README.md#proof). These comparisons force the presence of 28. Finally, if either class lacked a private point, deleting it would leave a cover with the same initial conditions, contradicting its necessity.

### Two families of certificates

Use the translation and digit permutation in [the eight-pair calculation](../choice389/README.md#statement-and-domain). All subsequent parities and region numbers refer to the transformed coordinates. The three templates are $(a_{36},a_{72})=(10,b)$ for $b=34,3,6$ in the original coordinates.

In the first family, 10 and 28 have even residues and 40 has an odd residue. In the second, 10 and 40 have even residues, with 28 absent. Use the following splits in both families, inserting optional labels if needed and moving a label assigned to an empty region to a live one.

* For $b=34$ use regions 0, 3, 5 at 30. The two full regions 0 and 1 are interchangeable.
* For $b=3$ use all four live regions 0, 1, 3, 5 at 30.
* For $b=6$ also use 0, 3, 5 at 30 by interchangeability. If the choice is 0, use all four choices at 42. For prefix 01 at 30 and 42, also split the parity at 22, encoded by 0 or 3. Thus the paths are `00 010 013 03 05 3 5`.

The [checker](check.py) evaluates the [weighted comparisons](../choice389/README.md#weighted-proof) using the ordinary ridge-four cell allowance throughout. Only whole regions are used. The [certificate](cert.json.gz) has keys of the form `family-b-path`. The two families give strictly positive margins on every branch.

| Family | Leaves | Region tests | Shape terms | Least normalized margin times $10^{15}$ rounded down |
|---|---:|---:|---:|---:|
| `even40` | 14 | 537 | 1871 | 1043131693 |
| `without28` | 14 | 603 | 1778 | 1602156926 |

Both minima occur for $b=6$ on path 010. The whole-region comparison yields a contradiction on every branch.

### Transfer

Insert 72 at zero if absent. For each of the $36\cdot72$ pairs at 36 and 72 the checker tries the [subset comparison](../choice389/README.md#extension-to-all-1296-pairs-with-even-36) with all three templates. The choice of subsets and region permutations is common to the entire tree. Classes at 30 and 42 that serve no selected position can be priced at any live destination. The initial exchange of regions 0 and 1, when used, must also transport 42. The parity of 22 is unchanged, as are all other fixed parities. The omission of a label has zero price throughout.

Exactly 1584 pairs fit, all 72 choices for each of the 22 residues in the statement. A private point in the enlarged cover persists when an auxiliary class is removed. Of the seven 389 entries in [the 176-target list](https://github.com/sergiopereez/erdos-273/blob/ed6ea538330d6f13715472b260fc74db45e1bc7d/updates/2026-12-27/profiles/targets176.txt), this covers $(10,34)$ and $(10,6)$. It does not exclude either entry.

## Replay

Set NOTE25 and UPDATE as in [the earlier instructions](../choice389/README.md#replay). In this directory run

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" --fast
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
~~~

Compare [replay.txt](replay.txt) and [confirm.txt](confirm.txt). Omit `--fast` for pure Python. The [second calculation](confirm.py) checks each triple of choices at 30, 42 and 22 against the paths and uses the independent rational [calculation for case 389](../choice389/confirm.py). Its margins can differ by one unit in the last place because of rounding.

The [optional search](search.py) uses the [priorities dependencies](../priorities/README.md#replay) and the floating-point accelerator. Regenerated proposals may differ and require their own exact replay.

~~~sh
python3 -Bu search.py "$NOTE25" /tmp/new-class40.json.gz "$UPDATE"
~~~
