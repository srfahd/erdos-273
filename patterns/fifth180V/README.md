# The class at 180 is odd for a proper first witness set

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements for a proper first witness set](../proper111/README.md#conditional-theorem). We are in `0100100`, `555T`, orientation `111`, with 150 in the region of 30 and 210 in the region of 42.

**The class at 180 lies in the progression of 30 or of 42 modulo 6.** If it lies with 30 it agrees with 28 modulo 4.

## Proof

By [the previous exterior exclusion](../third180V/README.md), it suffices to rule out transformed region 5 for 180. Indeed 180 [has a private point](../all180V/README.md), and the third odd progression is covered by 6. The final assertion follows from [the half restriction](../half180V/README.md#excluding-one-half).

Suppose 180 lies in transformed region 5. Take [the same mixed restrictions](../third180V/README.md#proof) with residue 5 modulo 6 at 180. We keep the original price in region 5. We use both the original test in region 3 and [a weighted test in that region](weighted3.md), on the same underlying cover with the same assigned residues. These two inequalities may use different subsets of the available points. For a fixed label its coefficients from the two tests are added at each residue before taking the maximum. All of 108, 162, 486 and 180 miss region 3 as they are assigned to a different residue modulo 6. The new test weights the surviving columns in one binary class by one and the other by one half. This exploits the fact that labels divisible by 8 cannot meet both classes.

Use the seven domains of the first witness set $A$ and quarter $q$ of 88. In each, take three cases.

| Case | Physical position of 270 | Rule at 5 |
|---|---|---|
| `D` | Ninth 0 with 30 | Digit of 10, 30, 40 or 60 |
| `F` | Ninth 0 with 30 | Remaining digit, shared with 100 and 150 |
| `R` | Ninth 0 or 1 with 42 | No digit restriction |

Split `D` when $q=3$, and `F` and `R` when $q=3$ and $A=$ `013`. The suffix on a split case is the binary eighth $h=0,2$ of 112. Its transformed mixed address is $2h$ modulo 16. The two eighths inside any quarter are interchangeable together with their descendants, and 112 occupies an even quarter. Count an additional singleton at 7 on the chosen eighth in both large regions, keeping the cap of four compulsory singletons. Suffix 8 leaves only the previous half restriction in the mixed prices, without this extra singleton.

In `D` and `F` use [the physical comparison at 600](../low600V/README.md#physical-comparison) with no singleton for 198. This includes the removal of one repeated row in `D` on quarter 1 of the ninth of 270. In `F` on that ninth outside quarter 1, remove the lifts of 100 and 150 where present, taking only the saving of 100 in missing quarter 3. Restore nominal mixed prefixes and use the singleton credit there. In `R` use [the previous physical comparison](../third180V/README.md#proof), including the alternatives for 378 relative to 126 and 270. Use the same extrema in each case. The comparisons use no extra 462 discount and no subdivision of region 5. All 25 margins are positive.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) in 2,056 regional tests including 613 grouped tests. The smallest lower bound occurs at `012-3-F8` and equals 427,843,383 in units of $10^{-15}$ in [both](fast.txt) [modes](signed.txt). The [audit](audit.py) checks coverage, projected residues, physical counts, rank profiles, mixed support and grouped and averaged prices. It also checks the equality of the projected address sets for the two tests in region 3. See [the audit transcript](audit.txt) and [the separate column verification](weighted3.md#verification).

An [independent transport check](transport.py) follows the original positions to [115 representatives and 16,560 cells](transport.txt). A [separate direct evaluation](direct.py) reconstructs the weighted areas from the two rectangles and works with 515 labels after removing 150 and 210. The [121 distinct weighted tests](direct.txt) give 62,315 prices compared with signed arithmetic.

Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
python3 -B transport.py | diff -u transport.txt -
python3 -B direct.py "$NOTE25" --signed | diff -u direct.txt -
python3 -B audit3.py | diff -u audit3.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
