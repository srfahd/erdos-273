# A class at 336 in one of the two regions for proper first witness sets

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates for the twelve pairs](../trim88/README.md#conditional-theorem), the word `0100100`, [geometry `555T`](../loss0100/README.md#geometry) and orientation `111`. Suppose 150 lies in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. Suppose the first set $A$ of [witnessing quarters](../liftR1/README.md#two-tests-on-the-same-grid) is proper.

**The class at 336 lies in $R_0$ or $R_1$. It has a private point unless it lies in the missing quarter of $R_0$.** In particular its digit at 7 differs from that of 42 whenever it lies in $R_1$.

## Proof

Suppose 336 is absent or outside both regions, assigning a nominal exterior address in case of absence. The [joint restrictions](../joint111/README.md#conditional-theorem) give odd 250 and 280, both 240 and 270 in the union of the two regions, 330 in that union and 378 in region 1. Also [420 lies in the union](../full420/README.md). In transformed coordinates use the following restrictions.

| Label | Transformed address |
|---|---|
| 88 | $2r$ modulo 8, for the prescribed quarter $r$ |
| 240, 420 | 0 or 4 modulo 6 |
| 250, 280 | even |
| 336 | outside 0 and 4 modulo 6 |
| 378 | 4 modulo 6 |

Use the [seven choices](../batch111/README.md#seven-domains) of $A$ and $r$. For each choice use five comparisons, varying the positions of 330 and 270.

* In U put 330 in region 0, with residue 0 modulo 6. Keep 270 at either 0 or 4 modulo 6. Use [the physical comparison at 240](../place240V/README.md#comparison-on-the-physical-fibres) without the mark at 330 or the term $200[Y]$ from 270. Take the same extrema over $k=0,1,2$ for the ninth of 378. Only the third of 126 distinguishes these positions.
* Otherwise put 330 in region 1, with residue 4 modulo 6. Use the same [four cases D, F, B, C of 270](../place240V/README.md#proof) as in the comparison at 240, including the corresponding restriction modulo 6, the ninth of 270 and the mark for 330. Use exactly the physical lengths, grouped and ordinary prices, and the same extrema over the positions of 378. Apply the same [overlap reductions and selected mass bounds](../place240V/README.md#overlaps-on-the-ninth-of-270) with one further reduction in F as follows.

### A second deletion in the missing quarter

In F the digit of 270 modulo 5 coincides with the digit of both 100 and 150. When $A$ is `012`, consider quarter 3 of the ninth $Y$ of 270 in region 0. In the **original** positions the row of 270 there covers both lifts. Hence here one may delete 150 and 100 simultaneously and keep all other positions unchanged. In particular there is no need to reassign any row on this intersection. Use the usual failing first test to omit 150 on the rest of the missing quarter.

The nominal mixed support already omits 150 on the whole quarter. It still includes 100. Thus the effective length in thousandths drops from 848 to 808, and we take only the credit for the 40 of 100. Both lengths exceed 800, so at cap $d/1000$ this credit is $40/(1000-d)$. As in the previous reductions keep the nominal mixed prefixes and use the effective length for the physical comparison, including the pure term. For `013` the missing quarter is even, with 100 inactive there, so no additional credit is used. In every case, including U, apply the selected mass bound whenever the effective length exceeds 800.

The 35 strict margins give the claimed location. A class at 336 acts on one eighth in one region. If it is outside the missing quarter of region 0, deleting it leaves all fibres of that missing quarter unchanged. Were it redundant, this would give a cover with a proper first witness set and no class at 336, a contradiction. This proves privacy in the stated cases. In region 1 equality at 7 with 42 would put the entire class of 336 inside that of 42, as $42$ divides $336$. Likewise in any of the cases with privacy, if 336 agrees with 28 modulo 4 it must differ from 28 modulo 7.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 3,218 regional tests, 891 grouped. The minimum floor in units of $10^{-15}$ occurs at `013-0-C` and is 776,860,303 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.py) checks the projected addresses, recomputes the physical reductions and sorted bounds over all nine positions of 378 after normalizing 270, and verifies the averaged and grouped prices. See [the audit transcript](audit.txt).

Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
