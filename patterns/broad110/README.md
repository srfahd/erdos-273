# All regions and binary choices of six mixed labels on the reduced domain at (11,0)

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

**Conditional result.** Adopt the [domain110 hypotheses](../domain110/README.md), dropping the restrictions on the halves at 28 and 40 and on the regions at 30, 42 and 60. The resulting family is excluded. We use the comparison and numerical inputs of the [Pérez archive](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1) as in that proof. These inputs have not all been independently derived.

Explicitly, in the coordinates of [case 339](../case339/README.md), assume even 10, residues 1, 1, 3, 2, 5, 11, 0 at 4, 6, 12, 16, 18, 36, 72 respectively, and the following additional conditions on any of these classes present in a proposed cover. Missing classes may be inserted with compatible addresses. An even region is indexed by the residue modulo 3 and half 0 or 1 indicates residue 0 or 2 modulo 4 respectively.

| Restriction | Moduli |
|---|---|
| Odd | 108 |
| Half 1 | 256 |
| Region 0 in half 0 | 192 |
| Region 0 in half 1 | 96, 768 |
| Region 0 | 162, 486 |

The earlier [initial restrictions](../case339/README.md) and [adaptive comparison](../adaptive339/README.md) require 22, 28, 30, 40, 42, 60 to occur and be even. In particular we need no specific regions for 30, 42 and 60, even though [domain110](../domain110/README.md) treated only one choice up to relabeling. The class at 66 may be odd or absent. Beyond the conditions just stated there are no restrictions here on any other assignments.

## Why these trees suffice

The six pure classes in the reduced geometry and the odd class at 108 satisfy exactly the same conditions as before. We use the [same selection of positions](../domain110/README.md#a-domain-independent-of-the-unspecified-digits), including the normalization of 108. None of the assignments at 28, 30, 40, 42, 60 or 66 enter its construction. They are all priced in the subsequent low stage. The demand, the low profiles and the upper high profile of each region and half are therefore unchanged across branches, as are the pure maxima taken on the larger domain.

Split into four trees by the ordered pair of halves of 28 and 40. In a tree the digits in a path give successive regions at 30, 42, 60, 66, followed if needed by the half of 60. A leaf allows every remaining choice of these data. Before the first nonzero even region is used in the path one can exchange regions 1 and 2. Indeed, swap the first ternary digits 1 and 2 only on even numbers, preserving higher digits, as in the [relabeling lemma](../residual339/README.md#reduction-to-three-representatives). This leaves all the assumptions, the previous region choices and the two binary halves unchanged. Thus until region 1 has been used it suffices to allow 0 and 1 as the even choices. At 66 also allow odd region 5. The remaining odd positions are all in this region, so a class in another odd region can be moved to region 5 without losing coverage. Insert 66 there if absent.

Each leaf applies [the same rational verification](../halves339/README.md#combining-the-tests) as domain110, with all admissible high charges and remaining assignments allowed to vary. The [checker](check.py) recursively requires every representative path, rejects extra leaves and checks strictly positive demand minus upper prices on every leaf. The first column lists the half at 28 followed by the half at 40.

| Halves | Leaves | Region tests | Assignment bounds | Minimum margin times 10^15 rounded down |
|---|---:|---:|---:|---:|
| (0,0) | 6 | 665 | 8 | 13221986146 |
| (0,1) | 14 | 1472 | 16 | 8248226358 |
| (1,0) | 9 | 863 | 11 | 128171522 |
| (1,1) | 4 | 369 | 1 | 33366622641 |

Other placements of the seven specified pure labels remain outside this result. This does not settle [Erdős #273](https://www.erdosproblems.com/273).

## Replay

Set NOTE25 and prepare the optional accelerators as for [domain110](../domain110/README.md#replay). In this directory run

~~~sh
python3 -B ../domain110/geometry.py
python3 -Bu check.py "$NOTE25" --fast
~~~

Compare [replay.txt](replay.txt). Omit `--fast` for the slower pure Python low prices. The exact [checker](check.py) uses the integer multipliers supplied in the compressed files. The [optional proposal search](search.py) uses floating point and requires the same search dependencies as domain110. To propose replacements in a temporary directory, run

~~~sh
for i in 0 1 2 3
do
    python3 -Bu search.py "$NOTE25" "/tmp/side${i}.json.gz" "$i"
done
~~~
