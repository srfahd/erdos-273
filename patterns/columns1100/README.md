# The sole remaining word with an even or missing 22

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem) and the [preceding exclusion](../rows103/README.md) for Erdős problem 273. Write $R_0$ for the progression of 30 modulo 6 and $R_1$ for the other progression among 3 and 5 modulo 6. A private point belongs only to its own class in the full cover.

**If 22 is absent or has an even residue**, the classes at 30 and 60 belong to $R_0$, the classes at 42 and 66 belong to $R_1$, and the class at 88 is odd. Each of these five classes has a private point. The class at 10 has a private point in $R_0$. In particular the private points of 10, 30 and 60 in $R_0$ occupy at least three distinct residues modulo 10.

Consequently any agreement modulo 6 between 60 and 42, any disagreement between 60 and 30, or any agreement between 30 and 42 **forces 22 to have an odd residue and a private point**. In each case removing a redundant 22 would preserve the indicated relation.

## The column comparison

Only `0130100` and `0131100` in the [preceding list](../rows103/frontier.txt) allow 22 to be even or missing. We exclude `0131100` here. In transformed coordinates, charge 10, 28, 40, 70 and 88 on the two large regions, 22 on both small regions, 30 on region 0, and 42, 60 and 66 on region 1.

Retain the [17-way partition by 108, 162 and 486](../rows103/README.md#the-remaining-word), with the same rule for absence and classes missing the grid. Replace each of `333` and `555` by five alternatives. All other cases use the previous geometry with prices and weights for the current word. Write $z$ for the common small region of the three row deletions, and $t=8-z$ for the opposite small region. The [first verification](check.py) enumerates four possible destinations each for 108, 162, 486, 96 and 192 and two parities for 256. The 2,048 tuples are partitioned by the 25 files.

| Suffix | Placements | Additional deletions | Tuples per prefix |
|---|---|---|---:|
| `L` | 96 in a large region | None | 16 |
| `E` | 96 in $z$ | 96 | 8 |
| `O` | 96 in $t$, 192 outside $t$ | 96 | 6 |
| `D` | 96 and 192 in $t$, 256 on the large parity | 96 and 192 | 1 |
| `T` | 96 and 192 in $t$, 256 on the small parity | 96, 192 and 256 | 1 |

Every label kept in the calculation pays at its most expensive permitted location after weighting. In particular 192 under `O` can pay in either large region or in $z$. The class at 256 under `D` pays in **both** large regions.

### Simultaneous rows and columns

Use columns modulo 256 and rows modulo 243. For these ten comparisons the three row deletions in $z$ remove at most $9+3+1=13$ rows. As in the [ordered-width argument](../rows103/README.md#removing-rows-including-nested-classes), debit the thirteen widest rows. The resulting list is dominated coordinate by coordinate by the widths actually left, even for nested classes.

In each affected region, in every remaining row, the binary conditions of 96 and 192 hit at most 8 and 4 columns respectively, from their residues modulo 32 and 64. The condition of 256 hits at most one column in each row of **both** small regions under `T`. Subtract the sum of those counts for the removed labels. These bounds hold before choosing any retained points. Overlap between columns or with the deleted rows can only increase the available widths. Trim to the specified sizes and use the same domain in all tests of the file. The smallest width is three, in region 3 of `555T`.

For example `555T` has 27 widths of 35 and 27 of 3 in region 3, and 41 widths of 47 in region 5. The [column audit](audit.txt) tests 72,369 address masks for each `T` suffix, including absences, against all physical row types of both small regions. The [row audit](../rows103/audit.txt) includes the possible coincidences of the three horizontal deletions.

Apply the [same pure bound and mixed and high comparison](../rows103/README.md#prices-on-the-selected-domain) with 256 in place of 16 for the number of columns on these lifted grids. In particular the partial-row refinement is evaluated on the new widths, and no removed label is priced again. The two large regions are unaffected by any of these ten deletions. The first implementation can use 16 columns in `L`, since no column is deleted. This gives the same bound after lifting by [the preceding audit](../rows103/audit.py).

### Verification

The [first calculation](replay.txt) covers 2,508 tests and 3,972 shape records in 36 explicit comparisons. It gives minimum $214262802$ after normalizing by test weight, multiplying by $10^{15}$ and rounding down. The [independent verifier](confirm.txt) gives $214262803$. Both minima occur in [555T](555T.gz). The [rounding diagnostic](rounding.txt) bounds the discrepancy in every file by less than one unit before the final floor. All margins are positive. This excludes `0131100` and leaves [19 words](frontier.txt), including just `0130100` with an absent or even 22.

## Exchanging the classes at 10 and 30

Work in the original coordinates. Write $A=a_{10}$ and $B=a_{30}\bmod 10$. Both residues are odd. If 10 has no private point in one large progression, put 10 over $B$ and put 30 over $A$ in the other large progression. The latter is a class modulo 30 by the Chinese remainder theorem. The new 10 contains the former 30. The former 10 is covered in the omitted progression by the other classes, whose contributions have all been preserved. In the third odd progression 6 covers every integer. The [residue check](frontier.py) includes all 100 choices of the two old classes and of the omitted progression. The hypothesis on 10 requires only its parity, which has been preserved.

In `0130100`, if 10 has no private point in $R_0$, this exchange puts 30 in $R_1$, where 42 already lies. The [agreement theorem](../whole389/README.md) would force 22 to be odd, a contradiction. Thus 10 has a private point in $R_0$. The classes at 30 and 60 each have one by [the earlier reduction](../routes389/README.md), and both lie in $R_0$. A coincidence modulo 10 with 10 would make the other class redundant. A coincidence between 30 and 60 modulo 10 gives a coincidence modulo 30 since they agree modulo 6. That would make 60 redundant. This gives the three distinct residues asserted above. The other private points follow from the preceding results at [42](../routes389/README.md), [66 and 88](../rows103/README.md).

The exchange also yields a statement independent of the placement at 22. **If 30 agrees modulo 10 with any of 40, 60 or 70, then 10 has a private point in each large progression.** Otherwise the same exchange makes the corresponding class redundant, contradicting the earlier necessity of [40](../class40/README.md), [60](../routes389/README.md) or [70](../quarter70/README.md). In fact 10 always has at least one private point in the twelve-pair family. If it were redundant, one could put it over $B$ without moving 30, contradicting the necessity of 30.

## Remaining case and reproduction

The [transfer calculation](transfer.csv) keeps the 25 certificates fixed and changes just the region of 60 to 0. Every repriced floor is negative. The largest is $-334542693985$ at scale $10^{15}$ in file §00§. The [numerical probes](probes.txt) also optimize new multipliers for four cases of `0130100`. Their negative results do not give covering systems.

Use the [same inputs](../choice389/README.md#replay) and run with assertions enabled in this directory. The two commands using `check.py` and `transfer.py` accept `--fast` after the directory arguments when the integer helper is available.

~~~sh
python3 -B audit.py
python3 -Bu check.py "$NOTE25" "$UPDATE"
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 4
python3 -Bu rounding.py "$NOTE25" "$UPDATE"
python3 -B frontier.py
python3 -Bu transfer.py "$NOTE25" "$UPDATE"
~~~

The [optional search](search.py) starts from the saved caps and orders using the [numerical dependencies and compiled helper](../priorities/README.md#replay). The first example reoptimizes the most restrictive file. The loop probes the remaining word with an even or missing 22.

~~~sh
out=$(mktemp -d)
python3 -Bu search.py "$NOTE25" "$UPDATE" "$out" 555T
for leaf in 1S LSX 333T 555T
do
  python3 -Bu search.py "$NOTE25" "$UPDATE" "$out" "$leaf" 10 0130100
done
~~~
