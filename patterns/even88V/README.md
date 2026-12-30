# The half of 88 if 270 shares a digit with 40 or 60

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses of the quarter theorem](../quarterDistinctV/README.md#conditional-theorem). Thus the geometry is `555T`, the word `0100100` and the orientation `111`, with 150 in the progression $R_0$ of 30, 210 in the progression $R_1$ of 42 and distinct digits of 70 and 210 modulo 5. Suppose 270 lies in $R_0$ and agrees with 40 or 60 modulo 5.

**Then 88 occupies quarter 3.** In particular its residue differs from 28 modulo 4. No further condition is imposed on the digit of 210.

## Binary positions

By [the quarter theorem](../quarterDistinctV/README.md#proof) quarter 1 is excluded. Suppose 88 is in quarter 0 or 2. Interchanging these quarters if necessary, put 88 in quarter 0. Normalize 112 to eighth 0 or 2 by interchanging siblings in its quarter. As in that theorem use ninth 0 for 270 in $R_0$ and third 0 for 126 in $R_1$. Both 112 and 336 are on the half of 28, and 336 lies in $R_1$.

Each tag gives the eighth of 112, a specification for 352 and a specification for 336, in this order.

* At 352, `X` means outside quarter 0, including absence, and `A` leaves the position unrestricted. A digit $s$ prescribes sixteenth $s$ in quarter 0, so that the transformed projection modulo 16 equals $2s$.
* At 336, `9` leaves the eighth free on its half. Any other digit prescribes that eighth.

| Eighth of 112 | 352 outside quarter 0 | 352 in quarter 0 |
|---|---|---|
| 0 | `0X9` | `0A0`, `0A4`, `002`, `042` |
| 2 | `2X9` | `200`, `202`, `204`, `206` |

For the first row with 352 in quarter 0, the first two tags there suffice if 336 is also in quarter 0. Otherwise put 336 on eighth 2 by interchanging siblings in quarter 2. Interchange sibling sixteenths at 352 if necessary, leaving sixteenth 0 or 4. In the second row, when 352 lies in quarter 0, the eighths in that quarter can still be interchanged, then sibling sixteenths, to put 352 on sixteenth 0. Keep all four possibilities for 336 in the transported coordinates. These binary permutations preserve all other prescribed addresses, moving every finer unspecified address along with them.

## Prices and physical cells

Use the [physical counts of the quarter theorem](../quarterDistinctV/README.md#proof). Add one individual condition at 11 from 352 on its specified sixteenth in both large regions when the tag prescribes it. Add one individual condition at 7 from 336 on its specified eighth in $R_1$ when prescribed.

In $R_0$ use [the omission of 70 on the half of 60](../finishDistinctV/README.md#region-0), justified by [the digit of 70](../cut40V/README.md#conditional-theorem). Every test here is within one half. On the half of 28 retain the ordinary single mark. On the half of 60 omit 70, which is last in each affected mixed order.

In quarter 1 on the ninth of 270, both 40 and 60 are active. Thus 270 duplicates one full row. Use [the duplicate comparison](../place240V/README.md#overlaps-on-the-ninth-of-270) with $s=200$ there, zero elsewhere, keeping every nominal mixed label except the stated omission of 70. This replaces the pooled overlap correction. The compulsory length at 5 after subtraction, in thousandths, is 888 in quarter 1, either 688 or 888 in quarter 3, and either 448 or 648 on the half of 28. Each cap $d/1000$ in this region has $d\le448$. The credit is therefore $s/(1000-d)$ per physical cell of measure $1/864$. When 270 agrees with 60, we forgo the additional duplicate in quarter 3. At length 888 no mark is present and the pure coefficient uses the selected mass bound $112/(1000-d)$, just as in the omitted-mark comparison.

In $R_1$ use [the union with the rectangle of 462](../meetDistinctV/README.md#a-union-and-two-more-compulsory-classes). Only the physical hypotheses of that calculation are needed. Both 330 and 462 occur here by [the earlier placements](../batchDistinctV/README.md#conditional-theorem) and their prerequisites. The marks 70 and 210 use distinct digits, giving the enlarged union of width $\min(U,2\gamma_5/5)$ with $U=1-H_5(a)$ for compulsory length $a$ at 5. The individual counts before marking are at most five at 7 and four at 11, and $1000a\le448$. No ninth of 270 enters this region. The proof of the pair cap applies pointwise with these inputs. Use the same mixed union prices and no mixed intersection credit.

Keep the [weighted test in region 3](../fifth180V/weighted3.md). All ten comparisons are positive after the stated duplicate credit, excluding the two even quarters.

## Verification

The [verifier](check.py) uses [ten integer weight lists](weights.gz) with 1,289 regional tests. Both minimum normalized floors, in units of $10^{-15}$, occur in `042`. They equal 5555965326 in [fast mode](fast.txt) and 5555965329 in [signed mode](signed.txt). The [audit](audit.txt) tests 1,056 placements including absence of 352, 314,720 projected addresses and 18,630 physical cells with multiplicity.

With [the same external files and evaluators](../batchDistinctV/README.md#verification) and assertions enabled, run

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
