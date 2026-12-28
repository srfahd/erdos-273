# Removing 1111 in 313T and locating 396 and 330 in 1010Y

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. Use [the tuples and orientation codes](../extend355/README.md#conditional-theorem) for 162 outside the region of 108. For this comparison consider the following cases.

| Tuple | Initial orientation | Necessary conditions |
| --- | --- | --- |
| `353T` | `1010Y-E` | 352 on the small parity, 396 in region 1 with odd $q$, 330 in region 1 |
| `313T` | `1010Y-ESS` | 396 in region 1 with odd $q$, 330 in region 1 |
| `313T` | `1111-ESL` | Impossible |

The [octant comparison](../oct240/README.md) treats the other case `313T-1010Y-ESL` of the preceding comparison separately. The first three letters after the orientation refer in order to 112, 352 and 448. As before, write a transformed large coordinate as $2q$. The even half of $q$ is the half of 28. In particular **396 occupies the half opposite 28** in both surviving rows.

## Proof

Use exactly the [same domains, orientation tests and high and pure bounds](../extend355/README.md). In `353T` first exclude a large 352 for either parity of 448. This uses the two files ending in `ELL` and `ELS`. A missing 352 can be charged on the large parity. Thus in each row we may assume a small 352. In the first row the parity of 448 is now free.

The only further changes are to the maximizations of the low prices for 396 and 330 in [the checker](../join210/check.py). A single address $r$ modulo $\gcd(24,m)$ simultaneously determines which of the regional, half and quarter tests can charge a label $m$. In particular $z=3(r\bmod 2)+(r\bmod 3)$ gives its region. For $m=396$ this address has modulus 12. For $m=330$ it has modulus 6.

In each row, use the following three mutually exclusive suffixes.

* `N` allows 396 only with $z\ne1$.
* `P` places 396 at $z=1$ with $r=0\pmod4$, the even half of $q$.
* `I-N` places 396 at $z=1$ with $r=2\pmod4$, the odd half of $q$, and allows 330 only with $z\ne1$.

All three alternatives give positive margins in each row. In `313T-1111-ESL` add the complementary case `I-Y` with 396 at $z=1$ and $r=2\pmod4$ and 330 at $z=1$. The last certificate gives positive margin as well. This excludes the entire third row, including all destinations of 198, and leaves the stated restrictions in the first two. The usual nonnegative nominal charge permits a missing 396 in `N` or a missing 330 in `I-N`. Removal of a redundant class at either modulus preserves the hypotheses and placements used here. Both classes therefore have private points. The same holds for 352 by the first comparison above in `353T` and by the preceding theorem in `313T`. This also gives a private point of 88 by [replacing 352 by its containing class at 88](../t355/README.md#conditional-theorem).

## Reproduction

Run [the verifier](confirm.py) with [the two external inputs](../choice389/README.md#replay) from this directory. The [optional accelerators](../digit210/README.md#exact-checks) are selected by adding `--fast --paired`.

~~~sh
python3 -Bu confirm.py "$NOTE25" "$UPDATE"
~~~

The [replay](replay.txt) checks 12 certificates with 1,162 tests, including 387 double events, 857 distinct price requests and 303 sets of widths. The smallest normalized margin is 32,176,511 in units of $10^{-15}$.
