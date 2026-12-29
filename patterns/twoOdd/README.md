# At least two odd classes among 250, 280 and 420

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem), word `0100100` and [geometry `555T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42 respectively. Suppose 150 lies in $R_0$ and 210 lies in $R_1$.

**At least two of the classes at 250, 280 and 420 occur with odd residues.** If one of the three is absent or even, both others have private points. All eight orientations and all digits of 70 and 210 are allowed.

## Proof

The [placement alternative](../pairSmall/README.md#conditional-theorem) gives an odd class at 280 or 420. The [second alternative](../both250/README.md#conditional-theorem) gives an odd class at 250 or 280. To prove the third alternative suppose that 250 and 420 are both absent or even.

Repeat [the two comparisons for 250 and 280](../both250/README.md#proof) with **280 unrestricted and 420 small**. A small destination for 420 means any odd transformed residue modulo $\gcd(420,144)=12$. A missing class may receive a nominal small destination. Retain the small destination of 250 and the location of 126 in $R_1$. These changes do not affect the compulsory lengths, since neither 280 nor 420 is marked. All prices are summed over the weighted tests at a common projected address before maximizing for each label.

* In `101` and `111` with different digits of 70 and 210 at 5, use [the odd residue of 250](../union250/README.md). For a common digit use [the grouped comparison](../evenPair/README.md#proof) with quarters 0, 1 and 3 of 88.
* In the other six orientations use [the ordinary targets](../both250/README.md#proof), keeping the quarter of 88 free and using suffix 4.

Every new comparison gives a strictly positive margin, contradicting the nonpositive bound required of a cover. The three alternatives prove the assertion. If one class is absent or even, deleting any redundant class among the other two would violate an alternative without changing the hypotheses. Thus each of those two has a private point.

## Verification

The [verifier](check.py) uses 986 tests in the 12 new comparisons, including 176 tests with grouped prices. The [audit](audit.txt) checks 377,664 projected residues, the two types of physical calculations and the choice of ordinary or grouped prices. The minimum normalized floors in units of $10^{-15}$ are as follows.

| Comparisons | Case | [Fast](fast.txt) | [Signed](signed.txt) |
|---|---|---:|---:|
| Ordinary, unrestricted digits | 1004 | 3454415989 | 3454415990 |
| Common digit | 1011 | 17349924647 | 17349924648 |

The tests from the earlier alternatives provided starting orders for the finite linear programs. Only integer weights enter the verification. Use the [external inputs](../choice389/README.md#replay), [ordinary price evaluators](../more198Z/README.md#replay) and [grouped accelerator](../pairedFast/README.md). Omit `--paired` to evaluate grouped prices in Python. In this directory run with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" --paired | diff -u "$mode.txt" -
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" --minimum
done
~~~
