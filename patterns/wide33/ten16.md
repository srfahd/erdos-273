# The binary columns of 96 and 192 in region 3

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. Use [the transformed regions](../routes389/README.md#proof). **Each class at 96 or 192 that lies in region 3 has original residue 10 modulo 16.** If both are there, then

```math
a_{192}\equiv a_{96}+48\pmod{96}.
```

Indeed, they then agree modulo 16 and modulo 3. Agreement modulo 96 would make 192 redundant, contrary to [the private point of 192](../opposite/locations.md#conditional-theorem). Thus, among the four lifts of their common residue modulo 48 to modulus 192, two belong to 96, one to 192 and exactly one to neither class.

## Three comparisons

The [frame enumeration](../routes389/audit.py) shows that the narrow rows in region 3 consist of original columns 10 modulo 16. The relabeling on the small parity preserves the binary digits up to translation. Hence any class at 96 or 192 with a different original residue modulo 16 misses every narrow row. It costs at most eight or four columns respectively on a wide row. Region 5 starts with 54 wide rows. We use [the common destination of 108 and 162](../extend355/README.md#conditional-theorem) and [the opposite destination of 96](../opposite/locations.md#conditional-theorem).

* **55XR.** If 96 lies in region 3 and misses the narrow rows, delete eight columns per wide row there and none on the narrow rows. Delete twelve rows in region 5 for 108 and 162. Keep 192 unrestricted.
* **55XC.** Suppose 192 and 96 both lie in region 3 and 192 misses the narrow rows. Delete at most twelve columns per wide row and eight per narrow row. Delete the same twelve rows in region 5.
* **333C.** Suppose 192 lies in region 3, misses the narrow rows, and 96 lies in region 5. Then 108 and 162 lie in region 3. The [location result for 192 in the region of 108](../opposite/locations.md#conditional-theorem) puts 486 there as well. After removing at most thirteen rows for 108, 162 and 486, at least fourteen wide rows remain. Keep 44 columns on fourteen wide rows after removing 192 and 16 on 27 others. Any additional wide row has at least 44 columns available. Remove eight columns per row in region 5 for 96.

The table lists retained widths with multiplicities. Both large regions keep all 81 rows of width 128. All comparisons leave 256 unrestricted.

| Comparison | Region 3 | Region 5 | Removed from pure prices |
| --- | --- | --- | --- |
| `55XR` | 27 × 40, 27 × 16 | 42 × 48 | 96, 108, 162 |
| `55XC` | 27 × 36, 27 × 8 | 42 × 48 | 96, 108, 162, 192 |
| `333C` | 14 × 44, 27 × 16 | 54 × 40 | 96, 108, 162, 192, 486 |

Use [the same prices, orientations and retained-width rule](README.md#one-comparison-for-both-labels), with 112, 352 and 448 unrestricted throughout. All 42 margins are positive. This excludes every way a class at 96 or 192 could lie in region 3 with residue different from 10 modulo 16.

## Reproduction

Run [the verifier](ten16.py) from this directory with [the two external inputs](../choice389/README.md#replay). Append `--fast --paired` to use the [integer accelerators](../digit210/README.md#exact-checks).

~~~sh
python3 -Bu ten16.py "$NOTE25" "$UPDATE"
~~~

The [replay](ten16/replay.txt) checks 42 certificates with 3,624 tests, 1,266 double events, 1,355 distinct price requests and 832 sets of widths. The smallest normalized margin is 47940628268 in units of $10^{-15}$.
