# Excluding a family of profile (11,0) after redistribution

**Fahd AfwAllah** · 26 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

**Conditional result.** Adopt the [339 setup](../case339/README.md), the [test at 22](../adaptive339/README.md), and the same comparison and high-stage hypotheses as in [the binary half argument](../halves339/README.md). These rely on [Sergio Pérez's archive](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1). We have not independently derived all these inputs. The following combination of low assignments cannot extend to a cover, even allowing **all high charges to vary** subject to the given inequalities. The other assignments in profile (11,0) remain to be considered.

Start with translated residues 1, 1, 3, 2 and 5 at 4, 6, 12, 16 and 18 and an even residue at 10. As before, 22, 28, 30, 40, 42 and 60 have even residues. For a modulus divisible by 3, write $z=3s+j$ for its parity $s$ and residue $j$ modulo 3. In an even region let half 0 mean residue 0 modulo 4 and half 1 mean residue 2 modulo 4. Impose these restrictions on classes that occur, inserting any missing listed class with a compatible address.

| Restriction | Moduli |
|---|---|
| Residues 11 and 0 respectively | 36, 72 |
| Odd | 108 |
| Half 0 | 28 |
| Half 1 | 40, 256 |
| Region 0 in half 0 | 192 |
| Region 0 in half 1 | 96, 768 |
| Region 0 | 162, 486 |
| Region 1 | 30, 60 |
| Region 2 | 42 |

In particular the [two rational examples](../point110/README.md) obey these restrictions. The present test does not use either example's charges. It does not fix a placement at 66, 70, 88 or any of the hundreds of remaining low labels.

The conclusion also holds with the even regions 1 and 2 interchanged. On even numbers swap digits 1 and 2 modulo 3 while keeping all higher ternary digits, as in the [relabeling lemma](../residual339/README.md#reduction-to-three-representatives). This leaves the class at 72 and the further specified pure assignments in region 0 unchanged. On the odd side the starting five classes and the class at 36 leave only 35 modulo 36. If 108 misses that set we may move it into the set. Otherwise it already has residue 35, 71 or 107 modulo 108. A permutation of the third ternary digit on odd numbers lets us take residue 35 in every case.

## A domain independent of the unspecified digits

Use binary columns modulo 256 and ternary rows modulo 243. After removing the first five classes, 36, 72 and 108, the remaining odd positions are the class 35 modulo 36 with the sub-class 35 modulo 108 removed. This is a rectangle of 64 columns and 18 rows. None of the six further classes at 96, 162, 192, 256, 486 and 768 acts there.

Remove these six classes as well. In even regions 1 and 2, all 81 rows have 64 columns in half 0 and at least 47 in half 1. Indeed the class at 16 removes 16 of the 64 columns of half 1 and the class at 256 removes at most one more.

In region 0, the classes at 162 and 486 remove at most three rows and one row respectively. Select 77 surviving rows common to the two halves. These can be selected as follows.

* In half 0, 72 removes 32 of 64 columns on 27 of the original 81 rows. At least 50 of the 77 surviving rows belong to the other 54 rows. Select 50 such rows. On them 192 removes at most four columns, leaving at least 60. On the other 27 selected rows we may remove the same 32 columns of 72 even when unnecessary, then discard at most four more for 192. We can retain a common set of 60 columns on the 50 wide rows, with a common subset of 28 columns on the remaining rows.
* In half 1 there are 48 columns outside the class at 16. The classes at 96, 256 and 768 remove at most 8, 1 and 1 of these columns respectively. Retain 38 columns throughout the 77 rows.

Discard any excess positions. Thus in region 0 the two halves have $50\cdot60+27\cdot28=3756$ and $77\cdot38=2926$ positions. Their union has width 98 on 50 rows and 66 on 27 rows. [geometry.py](geometry.py) independently enumerates the relevant choices. See [geometry.txt](geometry.txt).

## Pricing and verification

Any proposed covering must still cover these selected positions without the fourteen classes already removed. Apply the [domain transfer lemma](../case375/README.md#domain-transfer-lemma). The [canonical set](shape.py) represents the sorted row widths of the two halves and of their union for the mixed low prices and the high profiles. No correspondence of higher address digits with the actual domain is needed. For every remaining pure label use the individual maximum on the larger domain modulo 432, before removing the six classes, separately in each region and half. This avoids inferring any individual pure maximum from the artificial column addresses.

Use the [same weighted estimates](../halves339/README.md#combining-the-tests) with high charges shared across the whole and half tests of a leaf. The checker adds prices across the tests before maximizing over every remaining low assignment and uses the assignment inequalities, cell budgets and shape restrictions on the high prices.


To allow every assignment at 66, insert it if absent and split on its region. An odd class outside region 5 has no effect after removal of the starting classes and can be moved to region 5. This leaves four choices. If 66 is in region 0 or 1, check each half at 60 separately. For regions 2 and 5 a single certificate per region permits either half at 60. Each gives a strict deficit even after the remaining charges are maximized.

The [version submitted for review](../../submissions/npafcj.md) assumed half 0 at 60. This extension drops that assumption while retaining its region. The six certificates use 482 region tests and six assignment bounds in total. The minimum normalized margin, at region 2 for 66, exceeds $0.000007578352$.

## Replay

Set `NOTE25` according to the [375 calculation](../case375/README.md#replay) and run in this directory.

~~~sh
python3 -B geometry.py
python3 -Bu check.py "$NOTE25" --fast
~~~

Compare [replay.txt](replay.txt). Omit `--fast` for pure Python. The [profile accelerator](../mode0/speed.py) counts columns by row without changing the pricing rule. To regenerate proposals with the [optional dependencies](../even339/README.md#replay), including `quick.so`, use

~~~sh
for z in 0 1 2 5
do
    python3 -Bu search.py "$NOTE25" "/tmp/region$z.json.gz" "$z"
done
for z in 0 1
do
    python3 -Bu search.py "$NOTE25" "/tmp/region$z-half1.json.gz" "$z" 1
done
~~~

The search uses floating point. The proof uses the checked integer multipliers and exact prices in [region 0](region0.json.gz), [region 1](region1.json.gz), [region 2](region2.json.gz) and [region 5](region5.json.gz). The two additional lists are [region 0 with half 1](region0-half1.json.gz) and [region 1 with half 1](region1-half1.json.gz).
