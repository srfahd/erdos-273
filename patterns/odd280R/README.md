# An odd class at 280 when 210 lies with 30

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem) and word `0100100`. Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42 respectively. **If 210 lies in $R_0$, the class at 280 is odd and has a private point. It is disjoint from the class at 70.** This holds in all [35 geometries](../loss0100/README.md#geometry).

## Proof

Use [the placement of 126 and 150](../jointR0/README.md) in $R_1,R_0$ respectively, and [the common digit of 70 and 210](../unionGrid/README.md) at 5. Suppose 280 is absent or even. Use [the same grouped comparison as for 420](../odd420R/README.md#proof) with the following changes.

1. Allow 420 to use **all** its projected residues, even though its parity has been determined separately.
2. Allow 280 to use precisely the odd projected residues in the transformed coordinates. If absent, choose one of those addresses. Thus its only possible charges come from the small regions. Its projected modulus is $\gcd(144,280)=8$.

Each of 280 and 420 retains its own binary and ternary depths, low type and price. All prices are recomputed. The compulsory lengths and enlarged events in the large regions are unchanged. In particular 70 is charged in both and grouped with 210 in region 0 if $2v_7\le1$. No position of 280 modulo 5 or 7 is used.

The positive comparisons contradict the necessary nonpositive bound. A redundant 280 could be deleted without changing any hypothesis. It must have a private point. Since 70 divides 280, the two classes cannot intersect.

## Verification

The [verifier](check.py) uses 280 comparisons with 15,058 regional tests per mode. Of those, 2,714 use grouping. The minimum normalized floor is 1,998,130,555 units of $10^{-15}$ in `1S-101` in both modes. The [audit](audit.txt) tests the projection rules and reconstructs physical lengths, prices of pure labels and sorted bounds for each rank from the literal row lists. Each compressed file holds eight sets of weights.

Use the [external inputs](../choice389/README.md#replay) and [ordinary price evaluators](../more198Z/README.md#replay). In this directory run with assertions enabled. Optionally append `--paired` to the verifier command after building [the grouped price accelerator](../pairedFast/README.md).

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" 2 | diff -u "$mode.txt" -
done
~~~
