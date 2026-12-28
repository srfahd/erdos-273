# Locating 96 and 108 in the remaining distribution with 28 even

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional statement

Assume [the hypotheses for the 50 exceptions](../even28/README.md), including the external estimates used in [the combined high bound](../high389/README.md). If 28 is even, **96 and 108 must both occur, with even residues and private points**. There is no parity assumption on 70 or 88.

Fix first the representative $(10,6)$ of case 389. Remove the classes at 4, 6, 12, 16, 18, 36 and 72. Use the translation and digit changes of [the preceding proof](../even28/README.md). In transformed coordinates, 28 is odd, 10 and 22 are even, 40 is at 0 modulo 8, 30 and 60 belong to region 0, and 42 and 66 to region 1. This is path `01010` in order 30, 42, 22, 66, 60. Both regions 0 and 1 are full.

## First exclude 108 in either full region

Allow 96 to be placed freely. With 108 in region 0 or 1, use the same [quarter comparison](../even28/README.md#ruling-out-01011-by-quarters) as for the opposite choice of region at 60. Test both halves and both quarters of the half containing 40. Charge all 33 pure labels on the original domain, restricting 108 to its selected region. The [two certificates](place108.json.gz) give respectively 70 and 85 tests and normalized margins at least $218864809002/10^{15}$ and $1168705896/10^{15}$.

## Now exclude 96 in either full region

Allow 108 to be placed freely. Suppose 96 points to region 0 or 1. There are 32 such residues. At fixed first ternary digit we need the three choices 0, 2 and 4 modulo 8. Indeed, interchanging the third binary digit just in the half 2 modulo 4 sends 6 to 2 modulo 8 and fixes 40. The fourth and fifth binary digits can be flipped on the entire transformed even parity to send the residue at 96 to the chosen representative. Each change preserves the equivalence relation modulo every allowed modulus, the two full regions, and the restrictions on other placements. The [independent verifier](confirm.py) checks these permutations. No digit of the transformed odd parity changes.

Remove the class at 96. This leaves 32 pure labels, whose prices may still be bounded on the larger domain before removal. Recalculate both the mixed prices and the high profiles on the reduced domain. The [binary tree argument](../quarter389/README.md#high-charges-on-a-binary-tree) now uses both halves and **all four quarters**. There are two groups at binary depth 2 and four groups at each of depths 3 and 4. Each half uses both descendant groups at every higher depth. The use of a single increasing supermodular function for all these increments is justified [as before](../even28/README.md#ruling-out-01011-by-quarters).

On the grid modulo 288 each full region has three rows modulo 9. Before removing 96, a whole, half or quarter test in that parity has respectively 16, 8 or 4 columns per row. The compatible tests in the specified region lose one column per row, by the Chinese remainder theorem. The smallest remaining width is $3/32$, larger than $1/16$, so the binary rank tail starting at 4 is completely occupied whenever the ternary rank is positive. Other regions are tested only whole. The column removed from a compatible quarter also disappears from every test containing it. We never choose that column independently in different tests.

The [six certificates](cert.json.gz) give the following floors of normalized margins multiplied by $10^{15}$.

| Transformed residue at 96 | Original number of choices represented | Tests | Floor |
|---|---:|---:|---:|
| 0 | 4 | 71 | 36,527,793,670 |
| 4 | 4 | 57 | 1,625,841,188 |
| 10 | 8 | 60 | 26,225,161,292 |
| 12 | 4 | 74 | 3,756,093,971 |
| 16 | 4 | 54 | 51,056,934,831 |
| 18 | 8 | 66 | 10,557,119,878 |

## Necessity and transfer

All eight margins are strictly positive. A missing class at either modulus could be inserted in region 0. A class without a private point could be deleted first. A class pointing to an empty region could be moved, because the initial seven classes cover its entire region. Consequently both labels must occur and be in regions 3 or 5, hence originally even. The same reasoning applies to a cover of the selected subsets used in [the transfer to the 50 pairs](../even28/README.md#transfer). The original odd part is preserved pointwise. Only whole tests occur in the two smaller regions, so the transfer of sorted widths and pure maxima is unchanged. A class at 96 or 108 missing the selected positions could again be placed in region 0. Thus both must meet the selected positions.

[The transfer audit](transfer.py) enumerates the previous selection of rows for the 50 exceptions. For 38 pairs there are three choices of two rows in the wider region. Any 108 in that region can be bypassed by choosing the other two rows, so it must be in the narrower region for those pairs. The other 12 pairs have just one such selection. The audit also checks the post-removal widths and pure maxima for all assignments meeting every selection. The next step checks all even assignments directly.

## Replay

Set `NOTE25` and `UPDATE` as in [the setup](../choice389/README.md#replay). After checking [the previous step](../even28/README.md#replay), run from this directory

~~~sh
python3 -B transfer.py
python3 -Bu place108.py "$NOTE25" "$UPDATE" --fast
python3 -Bu confirm108.py "$NOTE25" "$UPDATE" 2
python3 -Bu check.py "$NOTE25" "$UPDATE" --fast
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 3
~~~

Compare [transfer.txt](transfer.txt), [place108.txt](place108.txt), [confirm108.txt](confirm108.txt), [replay.txt](replay.txt) and [confirm.txt](confirm.txt). The second implementation in each pair uses the independent rational kernel. Omit `--fast` for the slower Python implementation of the first.

The optional [search](../quarter389/search.py) uses the [priorities dependencies](../priorities/README.md#replay). For 108, [the initial orders](orders.json.gz) are unweighted proposals only. The proof uses the certificates and replays above.

~~~sh
for z in 0 1
do
  python3 -Bu ../quarter389/search.py "$NOTE25" "$UPDATE" "/tmp/place108-$z.gz" 0 place108 "$z"
done
for r in 0 4 10 12 16 18
do
  python3 -Bu ../quarter389/search.py "$NOTE25" "$UPDATE" "/tmp/trim96-$r.gz" 0 trim96 "$r"
done
~~~
