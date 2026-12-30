# A private point of 330 in the progression of 42 for proper first witness sets

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates for the twelve pairs](../trim88/README.md#conditional-theorem), the word `0100100`, [geometry `555T`](../loss0100/README.md#geometry) and orientation `111`. Suppose 150 lies in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. Suppose the first set $A$ of [witnessing quarters](../liftR1/README.md#two-tests-on-the-same-grid) is proper.

**The class at 330 lies in $R_1$ and has a private point there. Its residue differs from 10 modulo 5 and from both 22 and 66 modulo 11.**

## Proof

By the [joint restrictions](../joint111/README.md#conditional-theorem), 330 occurs in one of the two regions. Suppose it is in region 0. Use the locations of [240](../place240V/README.md), [250](../place250V/README.md), [270](../proper270T/README.md), [280](../place280V/README.md), [336](../place336V/README.md), [378](../place378V/README.md) and [420](../full420/README.md) established for a proper first witness set. In transformed coordinates use even parity at 250 and 280, residue 0 modulo 6 at 330, residue 4 modulo 6 at 378 and either 0 or 4 modulo 6 at 240, 336 and 420. The location of 600 is unrestricted.

Use the [seven choices](../batch111/README.md#seven-domains) of $A$ and the quarter $r$ of 88, imposing residue $2r$ modulo 8 at 88. Use [the four cases D, F, B, C of 270](../place240V/README.md#proof) with the same region and ninth for 270. In the mixed prices impose residue 0 modulo 6 at 270 in D and F and residue 4 modulo 6 in B and C. Use exactly the physical lengths, overlaps, grouped prices, and extrema over the positions of 378 from that comparison, including the [extension in F to the missing quarter](../place336V/README.md#a-second-deletion-in-the-missing-quarter).

### The mark at 11 in region 0

Move the mark for 330 from region 1 to region 0. Keep the mark of 70 throughout and that of 210 in region 1. In the [bound with one pair and additional marks](../halves02/README.md#one-pair-and-additional-marks), the extra event at 11 now occurs precisely in region 0. Apply the same mixed intersection calculation with this change. In particular 330, of type 55, stays fixed under the first test.

Let $u$ be the effective length in thousandths at 5 after the stated reductions. Only in region 0 can $u$ exceed 800. For $u=1088$ the five rows cover all digits, so all physical high and pure terms are zero before sorting. For $800<u<1000$ there is no compulsory singleton at 7 and there is one marked event on each of 7 and 11. At cap $d/1000$ on 5 both event capacities equal $v=200/(1000-d)$. By [the simultaneous enlargement](../six/events.md#suppression-order-and-events) each enlarged event fills the entire selected measure, since its mass is at most
```math
M=\frac{1000-u}{1000-d}<v.
```
Thus the pure term is at most $M(1-B_1)(1-C_1)$ in the notation of the joint bound. The ordinary pure coefficient there is $v(1-B_1)(1-C_1)$, so multiply it by $(1000-u)/200$. Keep the high terms unchanged on these fibres. This argument imposes no relation between the digits of 70 and 330 modulo 5.

All 28 comparisons are strict, excluding region 0 for 330. If 330 were redundant in region 1, deleting it would preserve the cover and the proper first set, contradicting the necessary presence of 330. Finally, 10, 22 and 66 divide 330. The three asserted digit inequalities follow because agreement in the stated digit would give containment of the entire class, using the common parity for 10 and 22 and the common region for 66.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 2,166 regional tests, 584 grouped. The minimum floor in units of $10^{-15}$ occurs at `013-0-B` and is 836,176,847 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.py) checks the projected addresses, reconstructs the physical bounds including both marked events, checks the sorted bounds over all nine positions of 378 after normalizing 270, and verifies the averaged and grouped prices. See [the audit transcript](audit.txt).

Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
