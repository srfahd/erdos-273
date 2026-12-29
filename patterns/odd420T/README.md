# An odd residue at 420 in 555T for 0101100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `555T`](../loss0100/README.md#geometry). **The class at 420 must have odd residue.** It already [has a private point](../twins555T/README.md).

## Proof

Use [the placement of 126](../need126L/README.md) and [the odd residue at 250](../finishA555T/README.md). Suppose 420 has even residue. This puts 420 on the small parity in the [transformed regions](../routes389/README.md#proof). Use [comparison F](../caseB555T/README.md#joint-width-at-5-and-7), taking the outside count $d_*$ without the extra reduction from 100, and no separate mixed credit. Thus neither the GT nor the NG assumption on 100 is needed. The last flag in the [verifier](check.py) disables the extra NG reduction, and the verifier uses only the first three outputs of the factors routine.

Separate the addresses of 198 in region 1 (`Y`) from those outside it (`N`), allowing absence in N. Use 198 in the mixed comparison and omit its optional contribution to the physical length at 11 in both cases. The region 1 addresses are 4, 10 and 16 modulo 18. For 420 allow every odd transformed residue modulo 12. The two positive comparisons contradict the necessary nonpositive margin for a cover.

The table reports normalized floors in units of $10^{-15}$. The unsuccessful file `U` leaves 198 unrestricted. Its negative margins explain the split and are not used in the proof.

| File | Regional tests | [Fast](fast.txt) | [Signed](signed.txt) |
|---|---:|---:|---:|
| U | 189 | −4819514896 | −4819514894 |
| N | 99 | 104575566645 | 104575566647 |
| Y | 117 | 5582149116 | 5582149117 |

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), then run here with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
