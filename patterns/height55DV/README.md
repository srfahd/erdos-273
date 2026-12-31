# Two conditions on at least 25 rows in one column

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates used to locate the pair](../zone198DV/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose 198 is absent or outside $R_1$.

* **88 and 352 both lie on the half of 28.** Their quarters coincide. The classes at 126 and 378 agree modulo 9 and differ modulo 7.
* **108 and 162 occupy different ninths of the third opposite 198 and 396 in transformed region 5.** Each has a private point there.
* Take any 47 free columns modulo 256 in this region avoiding the class of 256. In some one of them, removing 108, 162, 486, 198 and 396 exposes at least 38 rows modulo 243. At least 25 rows in that column contain a private point of 198 or 396.

A row is exposed within a column if it contains an integer of the column left uncovered by the removal. The private-point assertion for the pair concerns the union of their two sets of private rows.

## The 44 comparisons

Use the [four locations](../fourOddDV/README.md), [both classes in region 5](../zone198DV/README.md), [their common third](../union55DV/README.md) and [the quarter of 352 and parity of 400](../quarter55DV/README.md). Write `qdLiu` with $q$ the quarter of 88, $i$ the eighth of 112 and $u$ the ninth of 378. Retain the [four cases at 270 and the normalized ninths](../zone198DV/README.md#the-ninth-of-378). Thus $(q,i)$ ranges over $(0,0),(0,2),(1,0),(3,0)$ and the possible $u$ are 0, 1, 3 in B, 0, 1, 2, 4 in C, and 0, 1 in D and F. Call the case same if $3\mid u$, meaning 378 lies in the third of 126.

Use the same physical comparison including the mark of 378, rectangle at 462 and intersection saving in $R_1$. Impose the four locations, both transformed addresses 5 modulo 6 at 198 and 396, address $2q$ modulo 8 at 352 and even transformed parity at 400. The next table gives the only extra physical mark, at 352, and the height used for both 198 and 396 in region 5.

| Conditions | Sixteenth of 352 marked | Height |
|---|---:|---:|
| Different thirds of 126 and 378 | None | 27 |
| Same, $q=1$ | None | 27 |
| Same, $q=3$, D or F | None | 27 |
| Same, $q=3$, B or C | 3 | 27 |
| Same, $(q,i)=(0,0)$ | None | 24 |
| Same, $(q,i)=(0,2)$ | 0 | 24 |

In each marked case 112 is outside quarter $q$. The [sibling permutations](../outsideX/README.md#the-first-exclusion) in that quarter take 352 to sixteenth $q$, preserving the eighth of 112, quarter 1 of 40 and all other required positions. Add one condition at 11 in both large regions on this sixteenth. Use its projected residue $2q$ modulo 16. In particular 336 is prescribed only modulo 12. Neither 240 nor 400 has any restriction finer than parity.

If the thirds of 126 and 378 differ, merge 378 into 126 on every mixed test in $R_1$. The disjoint supports occupy four ninths. Apply the [variable-discount rule](../end0BCDV/README.md#where-the-excess-discount-goes) for the union at 7 alone, including constant discounts when 270 lies in $R_0$. The ordinary height 27 applies to each of 198 and 396 independently on region 5. In particular we do not unite the pair there.

Every comparison with height 27 is positive. Consequently $q=0$ and $3\mid u$. If 378 agreed with 126 also modulo 7, its class would be contained in that of 126, since both lie in $R_1$ and $126=2\cdot9\cdot7$. This contradicts its private point.

## Shortening two supports together

In the [small grid](../gridDV/README.md#the-small-parity), region 5 has 48 columns modulo 256 on each of 54 rows modulo 243. There are two thirds, 5 and 8 modulo 9, each with 27 rows. All the columns have the same residue modulo 4. Fix the 47 columns of the statement.

Suppose that in each column at most 37 rows are exposed on deleting all five classes. In one column let $E$ denote its exposed set and let $A$ denote its exposed set on deleting just the three pure classes 108, 162 and 486. We have

```math
A\subseteq E,\qquad |A|\le9+3+1=13.
```

Delete the rows of $A$ and complete to thirteen deletions prioritizing the remaining rows of $E$. Use this choice for every test of the column. On the surviving 41 rows remove the three pure labels and restrict both 198 and 396 to the surviving rows of $E$. This preserves coverage. Outside $E$ none of the five is needed, and on $E$ outside $A$ restoring the last two suffices. Each of the last two now has support on at most 24 rows in each column.

Apply [column selection and vertical compression first](../outsideX/columns.md) on this domain. The ternary lengths for all mixed labels at depth $b$ are bounded in row units by $\min(41,243/3^b)$, reduced to 24 for the two indicated labels. At each compressed height the original binary conditions still bound the horizontal lengths. The pure and high comparisons use the same bounds on the full rectangle as in the cited argument. The reservation of the three pure labels is part of `555T` and has no price elsewhere.

At a fixed horizontal coordinate, between heights 9 and 27 every other compressed mixed indicator is constant. Both 198 and 396 extend to the same height 24 in the bound. Thus every prefix integral equals the mean with weights $5/6,1/6$ of the two prefix integrals obtained by giving **both** labels heights 27 and 9 respectively. Use ternary exponents 2 and 3. This interpolation also holds for successive price differences. Round each endpoint upwards, then round the weighted mean upwards. All height-24 comparisons are positive, contradicting the supposition.

## Counting the rows

Choose the resulting column with at least 38 exposed rows. The pair 198 and 396 occupies at most 27 rows in one third. At least eleven exposed rows are therefore outside it. Each of 108 and 162 must meet the other third, since omitting one of the two leaves at most ten rows from the other and 486. The two must be in different ninths, since otherwise the three rows of 162 would be among the nine of 108, again leaving at most ten. At least seven exposed rows meet 108 alone among the five classes and at least one meets 162 alone. These give private points.

At most thirteen rows can meet any of the three pure classes, leaving at least 25 exposed rows for the pair. The two classes in the pair have different digits modulo 11. Each uncovered integer witnessing exposure on such a row is therefore private to one of them.

## Verification

The [verifier](check.py) uses [thirteen lists](weights.gz) in 44 comparisons with 3,476 regional tests per mode. It normalizes the base and credit separately by total regional weight, rounds each down in units of $10^{-15}$ and adds them. The least margin at `3DL00` is 991569315 in [fast mode](fast.txt) and [signed mode](signed.txt).

The [audit](audit.py) checks [the ninths, 32 transports of 352, 1,384,768 projected addresses and 78,948 physical cells](audit.txt) with multiplicity. The [price review](review.py) checks [10,857 prices using the literal height 24, 82,720 union prices and 17,578 clipped prices](review.txt) by direct integration. Of the shortened prices 129 exceed the direct ceiling by one unit of $10^{-16}$ and the rest agree.

Use the [external inputs and evaluators](../even420V/README.md#verification) from this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
