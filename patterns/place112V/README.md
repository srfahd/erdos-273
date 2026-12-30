# An odd class at 112 for proper first witness sets

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates for the twelve pairs](../trim88/README.md#conditional-theorem), the word `0100100`, [geometry `555T`](../loss0100/README.md#geometry) and orientation `111`. Suppose 150 lies in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. Suppose the first set $A$ of [witnessing quarters](../liftR1/README.md#two-tests-on-the-same-grid) is proper.

**The class at 112 occurs with odd residue. If its quarter belongs to $A$, it has a private point.**

## Proof

Suppose 112 is absent or even, taking a nominal even address if absent. Use the locations of [240](../place240V/README.md), [250](../place250V/README.md), [270](../proper270T/README.md), [280](../place280V/README.md), [330](../place330V/README.md), [336](../place336V/README.md), [378](../place378V/README.md) and [420](../full420/README.md). In transformed coordinates use odd parity at 112, even parity at 250 and 280, residue 4 modulo 6 at 330 and 378, and either 0 or 4 modulo 6 at 240, 336 and 420. There is no placement restriction on 198 or 600.

Use the [seven choices](../batch111/README.md#seven-domains) of $A$ and the quarter $r$ of 88, imposing residue $2r$ modulo 8 at 88. Use [the four cases D, F, B, C of 270](../place240V/README.md#proof), including the same region and ninth for 270. In the mixed prices impose residue 0 modulo 6 at 270 in D and F and residue 4 modulo 6 in B and C. Use the physical lengths, marks, overlap reductions, selected mass bounds, grouped prices and extrema over the positions of 378 from that comparison, including the [extension of F to the missing quarter](../place336V/README.md#a-second-deletion-in-the-missing-quarter). In particular the mark at 330 is used in region 1. No mark at 112 occurs in either region.

All 28 comparisons are strict. Thus 112 occurs with odd residue. Its trace in region 0 occupies one eighth. If its quarter belongs to $A$, deleting it leaves all fibres of the missing quarter of region 0 unchanged. Redundancy in this case would therefore give a cover with a proper first set and no class at 112, a contradiction. In particular, if this quarter is even and belongs to $A$, the class differs from 28 modulo 7, since agreement would put the entire class inside 28.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 1,528 regional tests, 689 grouped. The minimum floor in units of $10^{-15}$ occurs at `012-3-B` and is 1,136,302,418 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.py) checks the projected addresses, physical profiles and sorted bounds over all nine positions of 378 after normalizing 270, and verifies the averaged and grouped prices. See [the audit transcript](audit.txt).

Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
