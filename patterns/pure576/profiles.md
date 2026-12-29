# Physical rows after deleting 432 and 576 in the D cases

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Scope

Assume [the first row of the conditional theorem](README.md#conditional-theorem). In `333D` and `555D` the original residue at 256 is odd. Write $x=3,5$ respectively. In the two small regions start with the frame and remove the classes of 108, 162 and 486 in $x$, those of 96 and 192 in $8-x$, and both 432 and 576 at their actual addresses. In this note a row is one residue modulo 243 and its width is the number of remaining binary residues modulo 256.

**Six pairs of lower row profiles suffice in `333D` and seven in `555D`.** The [output](profiles.txt) also gives upper bounds on intersections with ternary residue classes. This supplies input for future comparisons. No exclusion of a D case follows here.

## Physical enumeration

The [verifier](profiles.py) starts in the original coordinates with the [twelve pairs](../trim88/README.md#conditional-theorem). Use [the physical identification of region 5](../routes389/audit.py). Its residue modulo 6 is 4 for $a_{72}=6,30$ and 0 otherwise. Region 3 takes the other one of 0 and 4. In each region one of its three residues modulo 9 is empty. The other two give 27 rows each. Region 3 has one wide block (`3w`) and one narrow block (`3n`). Both blocks of region 5 (`5`) are wide. In all twelve frames the binary columns of the wide blocks consist of 6, 10 and 14 modulo 16. The narrow block uses just 10.

Within either small region number rows by four digits $(i,j,k,l)$. First choose the block $i=0,1$ modulo 9, then use one digit at a time for the three lifts modulo 27, 81 and 243. Thus a fixed prefix identifies an actual residue class. All choices of the remaining digits are enumerated.

* In region $x$, 108 deletes nine complete rows, 162 deletes three and 486 deletes one. Their rows are disjoint by the [placement results](../pairs550/others.md#conditional-theorem). Every surviving binary column before these deletions is 2 modulo 4. When $x=3$, 108 and 162 [use wide rows](../wide33/README.md).
* In the other region, 96 and 192 delete eight and four columns on every row. The columns are disjoint, and in region 3 both classes [use 10 modulo 16](../wide33/ten16.md). Enumerate their binary addresses modulo 32 and 64.
* At 432 choose nine rows with one prefix modulo 27 and a column address modulo 16. At 576 choose 27 rows with one prefix modulo 9 and a column address modulo 64. Use only addresses that can meet the frame complement. Enumerate these choices in both regions, including omission in one region while the other contains the class. The [private-point bounds](README.md#disjointness) make both classes disjoint from 96, 108 and 192 and from each other. In addition 432 avoids 162. Enforce these conditions by rejecting common rows for a forbidden intersection with a whole-row deletion, or common columns when the rows meet for two column restrictions.

In particular 576 cannot use the wide block of region 3 in `333D`, since this would force an intersection with 108. If 576 is in the narrow block, 432 cannot be there too. In `555D` a narrow 432 would meet 96. A narrow 576 is possible in the enumeration, in which case its four columns exhaust what remains of those rows.

## The lower profiles

Index a case by the block of 432, the block of 576 and the number of common rows in their original supports. This number is 9 when they use the same block modulo 9 and 0 otherwise. Use $n\times w$ for $n$ rows of width $w$. Omit zero widths, which are padded to 54 entries for comparisons.

| Tuple | 432 | 576 | Common | Region 3 | Region 5 |
|---|---|---|---:|---|---|
| `333D` | 3n | 5 | 0 | 14×48, 18×16 | 27×36, 27×32 |
| `333D` | 3w | 3n | 0 | 5×48, 9×32, 27×12 | 54×36 |
| `333D` | 3w | 5 | 0 | 5×48, 9×32, 27×16 | 27×36, 27×32 |
| `333D` | 5 | 3n | 0 | 14×48, 27×12 | 45×36, 9×20 |
| `333D` | 5 | 5 | 0 | 14×48, 27×16 | 18×36, 27×32, 9×20 |
| `333D` | 5 | 5 | 9 | 14×48, 27×16 | 27×36, 18×32, 9×16 |
| `555D` | 3w | 3n | 0 | 18×36, 9×20 | 41×48 |
| `555D` | 3w | 3w | 9 | 18×32, 9×16, 27×4 | 41×48 |
| `555D` | 3w | 5 | 0 | 18×36, 9×20, 27×4 | 14×48, 27×44 |
| `555D` | 5 | 3n | 0 | 27×36 | 32×48, 9×32 |
| `555D` | 5 | 3w | 0 | 27×32, 27×4 | 32×48, 9×32 |
| `555D` | 5 | 5 | 0 | 27×36, 27×4 | 5×48, 27×44, 9×32 |
| `555D` | 5 | 5 | 9 | 27×36, 27×4 | 14×48, 18×44, 9×28 |

For each case and region sort every actual width list in decreasing order. Take the coordinatewise minima $w_i$ and verify that the resulting list itself occurs in the enumeration. Thus one may trim each actual grid, row by row in that order, to the displayed widths. Occurrence refers only to the constraints enumerated here.

The calculation takes unions on the physical grid. For example, 486 can remove one of the nine rows marked by 432, or one of the 27 marked by 576, and 162 can meet 576. On any such deleted row the additional loss is zero. No argument about moving a deletion to another row is required.

## Bounds for a single ternary band

Keep the actual row tree as well. In `profiles.py`, `combined(x)` returns the two collections of trees for each case. Each leaf holds the physical width after all deletions, including zeros. Sorting siblings preserves the family of subtrees at each depth. Different depths have different units, with the entire region at depth 1 and one row at depth 5.

For another pure modulus $m$ put $c=256/\gcd(256,m)$ and $b=\min(5,v_3(m))$. If $b\ge2$, a single address of $m$ meets at most one band modulo $3^b$. On the trimmed grid its count of compatible cells is at most

```math
\min\left\{
\sum_{i=1}^{243/3^b}\min(w_i,c),
\quad
\max_{T,B}\sum_{r\in B}\min(T_r,c)
\right\},
```

where $T$ ranges over the enumerated physical trees and $B$ over their bands at depth $b$. The first bound permits any rows of the trimmed grid. For the second, trimming can only decrease each physical width. Maximizing over the physical trees avoids attributing a particular ternary arrangement to the sorted lower widths. Divide the resulting count by $\operatorname{lcm}(m,62208)$ for an upper bound on the uniform mass in that region, by the Chinese remainder theorem.

For example, in `333D` with 432 in `3w` and 576 in `3n`, use region 3 and $c=64$. The sorted profile gives 684 cells at depth 2 and 368 at depth 3. The physical band limits give 576 and 288, respectively. For a retained pure label take $m=1152$ in region 3 of `333D` with 432 in `3n` and 576 in `5`. Here $c=2$ and $b=2$. At most 18 nonempty rows lie in either block modulo 9. Thus 36 cells suffice in place of 54, before maximizing over the possible regions. These bounds concern one class at a time. No compatibility across several independently maximized bands is assumed.

## Reproduction

Run in this directory with assertions enabled. In [the output](profiles.txt) each `depth` line gives the minimum of the two bounds for the capacities in the first line. A depth is printed only if the physical bound improves some entry.

~~~sh
python3 -B profiles.py | diff -u profiles.txt -
~~~
