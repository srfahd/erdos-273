# Two disjoint pairs of classes in the small regions

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. Use [the transformed regions](../routes389/README.md#proof). **The classes at 96, 108, 162 and 192 are pairwise disjoint as subsets of the integers.** Each has a private point. The classes at 108 and 162 occupy one small region and those at 96 and 192 occupy the other. In particular their original residues satisfy

```math
a_{108}\equiv a_{162}\pmod6,\quad a_{108}\not\equiv a_{162}\pmod{27},
\qquad a_{96}\equiv a_{192}\pmod6,\quad a_{96}\not\equiv a_{192}\pmod{32}.
```

Write $x$ for the [common region of 108 and 162](README.md#conditional-theorem), and $d=8-x$ for the region of 96. The [private points and nonzero locations](../opposite/locations.md) have already been proved. If 192 is outside $d$, the [six vertical comparisons](vertical.md) force 486 into $x$. If 192 is in region 1 they force 256 onto the large parity. If 192 is in $x$ and $x=5$, [the earlier exclusion of 555V](../by112/555V/replay.txt) also requires 256 on the large parity. The following five comparisons now exclude every possibility outside $d$.

It follows that 96 and 192 agree modulo 6. They cannot agree modulo 32, since this would put 192 inside 96. This proves their disjointness. The pair 108 and 162 is disjoint by [the previous theorem](README.md#conditional-theorem). Two classes from different pairs have incompatible residues modulo 6, which divides all four moduli. This proves the assertion on all integers.

## The five comparisons

All three ternary destinations are $x$. Remove the thirteen widest rows there for 108, 162 and 486, and eight columns per row in $d$ for 96. Both large regions keep all 81 rows. The suffixes here refine [the earlier comparisons](../opposite/locations.md#comparisons-with-two-small-ternary-destinations). The new files in this directory use the following additional hypotheses.

* `O` retains 192 at a single address in region 1 and 256 at a single large-parity address. The compatible transformed residues modulo 24 for 192 are 4, 10, 16 and 22. Those modulo 8 for 256 are 0, 2, 4 and 6. Use the same residue of 256 for both large regions.
* `U` removes four columns per row in $x$ for 192. Charge 256 at a single large-parity address as above.
* `V` makes the same deletion for 192 and removes one column in each small region for 256.

The [verifier](confirm.py) checks the shapes and the 168 cells for each tuple, with no exceptions. It uses [the same compulsory lengths and corrections](README.md#proof-of-the-comparison). The last column is the minimum normalized margin times $10^{15}$ rounded down.

| Tuple | Areas in 3 and 5 | Files | Tests | Minimum |
|---|---:|---:|---:|---:|
| [333O](333O/replay.txt) | 1104, 2160 | 21 | 2,110 | 1,605,820,821 |
| [555O](555O/replay.txt) | 1296, 1968 | 17 | 1,695 | 8,574,239,967 |
| [333U](333U/replay.txt) | 940, 2160 | 16 | 1,474 | 66,251,348,533 |
| [555U](555U/replay.txt) | 1296, 1804 | 16 | 1,442 | 75,325,561,708 |
| [333V](333V/replay.txt) | 899, 2106 | 19 | 1,761 | 2,689,387,060 |

## Consequences by exchange

If 486 is absent or outside $x$, private points of 162 must occupy at least two residues modulo 486. Otherwise move 486 onto their sole lift and place 162 over the old 486, omitting 162 if 486 was absent. The old classes were disjoint, so all nonprivate points are still covered. This contradicts either the necessity of 162 or its location beside 108.

Likewise, if 576 is absent or outside $d$, private points of 192 must occupy at least two residues modulo 576. Indeed $576=3\cdot192$ and 577 is prime. The same exchange would violate the necessity of 192 or its location beside 96. Neither exchange alters the frame or the hypothesis on 88.

## Reproduction

Use the [same inputs and optional flags](README.md#reproduction).

~~~sh
for grid in 333O 555O 333U 555U 333V
do
  python3 -Bu confirm.py "$NOTE25" "$UPDATE" "$grid"
done
~~~
