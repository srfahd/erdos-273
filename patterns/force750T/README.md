# Locating 750 in the two remaining common-digit cases

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In `333T-1010Y` and `555T-1010Y` suppose [the common-digit case `011-G`](../common180T/README.md#conditional-theorem) holds. Then **750 occurs in region 0 and has a private point**. In particular its class differs from those of 10 and 30 modulo 5, from 150 modulo 25 and from 250 modulo 125.

## Address comparison

Assume 750 is absent or outside region 0. Use the [same comparison as in the other five T tuples](../common180T/README.md#domains-and-the-price-of-70). Both large regions have all 81 rows. In region 0 omit 70 on the ninth of 270 and, in tests contained in the odd half of $q$, also on the disjoint third of 180. The weights on the shorter kernel are $1/6$ and $4/6$ respectively. No overlap credit is taken. In region 1 keep the physical marks of 378 and 336, distinguishing the four even octants $v$ of the latter. Keep the four possible parity strings ELL, ELS, ESL and ESS for 112, 352 and 448. Leave 196, 240 and 420 unrestricted.

Since $\gcd(750,24)=6$, take the maximum of the summed charges over regions 1, 3 and 5. Regions 2 and 4 have no free points, so these placements and absence are also covered by a nominal choice in that maximum. Use no physical length from 750.

Distinguish a small or absent 400 from its eight possible large octants. For a large octant $s$, use its [single address across both large regions](../pure576/oct400.md#one-octant-across-both-large-regions). In $x=2q$ the additional length at 5 is $1/25$ at $q=s\bmod8$ throughout both regions, since $400=16\cdot25$. Use this term before computing the mixed discount and the high and pure bands. The largest nominal sum is at most $(888+40)/1000$. Charge 400 at $2s\bmod8$ or use the most expensive odd residue modulo 8 for a small or absent class. The address constraints apply to the sum over compatible tests.

Every comparison gives a strictly positive margin, excluding the assumed placement of 750. Deleting a redundant 750 would preserve the frame, tuple, orientation and digit conditions, hence 750 has a private point. The claimed inequalities of residues follow since 10, 30, 150 and [250](../strong250/README.md) divide 750 and are active throughout region 0. Agreement in their respective coordinates at 5 would put the entire class of 750 inside the corresponding class.

## Exchanging 250 and 750

**250 also has a private point in region 0.** Indeed, if it had none there, every private point of 250 would lie in region 1. Its class lies on the large parity, whose third progression is already covered by the frame. The old classes of 250 and 750 are disjoint, since 750 has a private point and 250 divides 750.

Move 250 to the reduction modulo 250 of the old class of 750. Move 750 to the unique lift of the old class of 250 in region 1. This covers the old class of 750 and all old private points of 250. Disjointness guarantees that no point covered only by both classes has been lost. The frame, tuple, orientation and common-digit hypotheses are unchanged. This contradicts the location just proved for 750.

Consequently 250 differs from 30 modulo 5 and from 150 modulo 25. Agreement would cover every point of the class of 250 in region 0 by 30 or 150 respectively.

## Exact verification

The [verifier](verify.py) evaluates $4\cdot9\cdot4=144$ cases per tuple using 24 weight files. Octants 5, 6 and 7 at 400 reuse the weights of 1, 2 and 3. Each physical address is recalculated separately. Output rows give the tuple, parity string, octant at 400 (−2 for small or absent), tests, double events and margins at $v=0,2,4,6$. Margins are normalized, multiplied by $10^{15}$ and rounded down.

| Tuple | Tests | Double events | Minimum |
|---|---:|---:|---:|
| [333T](333T/replay.txt) | 12,716 | 4,228 | 8,015,102,623 |
| [555T](555T/replay.txt) | 12,012 | 3,356 | 20,272,647,573 |

Run from this directory with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the integer accelerators. Add `--cross` to check the virtual mixed prices in Python.

~~~sh
for grid in 333T 555T
do
  python3 -Bu verify.py "$NOTE25" "$UPDATE" "$grid"
done
~~~
