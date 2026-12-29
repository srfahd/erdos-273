# Eight row profiles for 553 and 555

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional statement

Assume [the three simultaneous destinations theorem](next.md#conditional-theorem) and suppose that the triple for 768, 1152 and 1296 is `553` or `555`. Thus 768 and 1152 are in region 5, and 1296 is in region 3 or 5. Work in the [physical grid](profiles.md#physical-enumeration) of the first `333D` profile, with 432 on narrow rows of region 3 and 576 in region 5.

Remove the three classes at their actual addresses along with the seven classes removed previously. In both triples one can retain **2,640 cells across the two small regions**, counting one binary residue modulo 256 and one ternary residue modulo 243 per cell. The following eight pairs of lower profiles suffice for this comparison. The table gives sorted row widths using `count×width` and omits zero widths. It gives no exclusion by itself.

In region 5 call the block of 576 modulo 9 block 0, and call the other nonempty block 1. The next two columns locate 1152 and 1296 by block. For 1296 in region 3 use `w` for the wide block and `n` for the narrow block.

| Triple | 1152 | 1296 | Region 3 | Region 5 |
|---|---|---|---|---|
| 553 | 0 | n | 14×48, 15×16 | 27×35, 27×29 |
| 553 | 0 | w | 11×48, 3×32, 18×16 | 27×35, 27×29 |
| 553 | 1 | n | 14×48, 15×16 | 27×33, 27×31 |
| 553 | 1 | w | 11×48, 3×32, 18×16 | 27×33, 27×31 |
| 555 | 0 | 0 | 14×48, 18×16 | 27×35, 24×29, 3×13 |
| 555 | 0 | 1 | 14×48, 18×16 | 24×35, 27×29, 3×19 |
| 555 | 1 | 0 | 14×48, 18×16 | 27×33, 24×31, 3×15 |
| 555 | 1 | 1 | 14×48, 18×16 | 24×33, 27×31, 3×17 |

## Region 3

Use 27 wide rows of width 48 and 27 narrow rows of width 16. The rows are residues modulo 243 grouped successively modulo 9, 27 and 81. Use the [placements of 108 and 162](../wide33/README.md) and [disjointness from 486](../pairs550/others.md#conditional-theorem). The first two delete nine and three complete wide rows respectively, disjoint from one another. The class of 432 covers nine complete narrow rows because its original residue is 10 modulo 16. The single row of 486 must avoid all these rows. In particular 486 in a row of 432 would have no private point.

In `553` the class of 1296 covers 16 columns on three rows of a single residue modulo 81. If these rows meet the rows of 108, 162 or 432, all three are contained in the rows of the corresponding label. This would make 1296 redundant. On narrow rows it uses the entire width, so 486 must avoid these rows as well. On wide rows 486 can meet the three rows. When it does, the loss from 1296 is 16 each on the two remaining rows and zero on the row already deleted. The [verifier](triple.py) enumerates all these choices, retaining the positions of empty rows in the ternary tree.

## Region 5

Begin with 54 wide rows. Write $U$ for the 48 binary columns with residues 6, 10 or 14 modulo 16. The table below describes the subsets of $U$ used by classes in the region. All counts precede taking any union.

| Label | Modulus on columns | Columns | Rows |
|---|---:|---:|---|
| 96 | 32 | 8 | All |
| 192 | 64 | 4 | All |
| 576 | 64 | 4 | The 27 in block 0 |
| 768 | 256 | 1 | All |
| 1152 | 128 | 2 | The 27 in one block |
| 1296 in `555` | 16 | 16 | Three in one block |

Enumerate the column addresses as bit masks. To fix the address of 96 one may permute the three residue classes of $U$ modulo 16 and the two lifts of each modulo 32, keeping the higher digits on the corresponding subtrees. These permutations preserve the lists of admissible column masks, their intersections and the row widths. This normalization is used only to compute widths. For the other labels enumerate every possible mask.

The first three masks are pairwise disjoint by the [private-point bounds](README.md#disjointness) and the [earlier disjointness theorem](../pairs550/others.md#conditional-theorem). A column of 768 in the masks of 96 or 192 would make 768 redundant. The mask of 1152 must likewise avoid 96 and 192. If 1152 lies in block 0, it must also avoid 576, since an intersection then implies containment. Take all remaining intersections literally. In particular subtract the masks of 576 and 1152 in their blocks before counting where the column of 768 can still contribute. If this leaves no occurrence of that column, 768 has no private point.

In `555` the three rows of 1296 may be placed on any one of the nine residues modulo 81 in the selected block. Before this deletion the rows in that block have identical binary masks, so one choice suffices up to permutation of sibling rows and their parent blocks. Subtract the mask of 1296 on the three rows, counting only columns still available there. For 576, 768, 1152 and 1296 count the cells of each class outside the union of the others. Require at least one such cell for each class and at least 73 for 576 by [the first row of the projection theorem](README.md#conditional-theorem). All these moduli divide 62,208. The enumeration uses necessary local conditions and may include addresses excluded by other arguments.

## Trimming and replay

For each table row and each region, sort the widths of every enumerated tree in decreasing order, padding with zeros to length 54. Take the coordinatewise minima. As a check the resulting lower list itself occurs in the enumeration for that region. Every physical list of the case therefore admits trimming by rank to these widths. The total area is also the original $960+1836$ cells less the three individual maxima $54+54+48$. No extra loss is charged twice on a common cell.

The function `combined()` maps each tuple of the form `("553",0,"n")` or `("555",1,"0")` to the two collections of physical trees, in the order 3 and 5. The second component of the key is an integer and the others are strings. Apply [the same band bounds](profiles.md#bounds-for-a-single-ternary-band) with `bounds(trees)` to each collection. These use the physical trees before trimming as well as the sorted lower widths. The [transcript](triple.txt) prints the number of trees up to permutations of siblings, the area and the widths. A depth line appears when the physical band calculation improves the sorted upper bound at one or more capacities.

Run from this directory with Python 3.10 or later and assertions enabled.

~~~sh
python3 -B triple.py | diff -u triple.txt -
~~~

## Repricing the eight profiles

The [joint calculation](joint.py) repeats the [comparison after two deletions](narrow.md#comparison) on each pair of lower profiles. Set the five separate prices of 432, 576, 768, 1152 and 1296 to zero. Their actual unions were removed before trimming. Recalculate the small-region mixed prices, the high charges and the remaining pure prices on the new widths. Use the same two alternatives H1 and G270 as in [the earlier comparison](next.md#repricing-the-three-classes), with four parity strings per alternative.

The [64 evaluations](joint.txt) include 8,144 tests, 3,032 double events and 139 distinct width calculations. In the order ELL, ELS, ESL, ESS each row gives four signed lower bounds in units of $10^{-15}$. Even the largest value is negative, at $-31992975055$. This diagnoses the limits of these particular weights. A negative lower bound establishes neither feasibility nor the existence of a covering.

Use [the external inputs](../choice389/README.md#replay) and optionally append `--fast --paired`.

~~~sh
python3 -Bu joint.py "$NOTE25" "$UPDATE"
~~~
