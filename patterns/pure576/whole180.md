# Locating 180 in both D tuples

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In `333D` and `555D` with orientation `1010Y`, **180 belongs to region 0 and has a private point**. Region 0 is the progression of 30 modulo 6. This result uses neither the locations of 432 and 576 nor any of their later profiles.

Use the [ordinary domains and orientations](../bothD/README.md#proof) of the two assignments. In particular 112 is in the half of 28. Take $x=2q$ on the large parity with even $q$ at 28 and 60, $q=0\bmod8$ at 112, $q=1\bmod4$ at 40 and odd $q$ at 100. Use region 1 for the progression of 42. The [positions of 378 in both tuples and 336 in `555D`](../marks378/README.md) and [the regional comparisons](../pair330/README.md) put 330, 336, 378 and 396 in region 1. In `333D`, 336 also has even $q$. In `555D` allow either half at 336.

## Comparisons

Suppose 180 is outside region 0. Use the [position codes](../third180/README.md#the-nine-positions). The code `300` allows both small regions and charges 180 at the more expensive of their admissible addresses. This includes absence, by assigning a nominal nonnegative charge with no added physical length. The two unused progressions modulo 6 are covered by the frame. For region 1 use `100` or `101` with even $q$ and `110` or `111` with odd $q$. In either half the third of 180 may agree with the third of 126 or differ from it. The two unmarked thirds are interchangeable since 378 ranges over all nine ninths and no other physical length distinguishes those thirds.

The [verifier](whole180.py) uses the original widths in regions 3 and 5, with the full charges at 432 and 576. Use [the support bound for unlisted labels](../tail355/README.md). For each $m$ among 330, 336, 378 and 396, maximize its weighted charge over $r$ modulo $\gcd(24,m)$ with $r\equiv4\bmod6$. In `333D` require $r\equiv0\bmod4$ for 336. For 180 in region 1 use its address modulo 12, fixing the region and the half.

In region 1 label the ninths by $y$ with 126 on $y\equiv0\bmod3$. Use [the physical widths at 378](companions.md#the-second-comparison) for all nine choices of its ninth $t$. This rule applies directly from the location of 378, the [restriction at 100](../mark100/README.md) and the 81 intact rows of region 1 in both tuples. For 180 in region 1 with half $h$ and third $u$, add

```math
\frac15[q\equiv h\bmod2][y\equiv u\bmod3]
```

to the nominal singleton length at 5 in the mixed discount and the high and pure bounds.

For `110` and `111` in `333D` distinguish the actual octant $`s\in\{0,2,4,6\}`$ of 336. Since $336=16\cdot3\cdot7$, require $r\equiv2s\bmod8$ for its low charge. Its additional singleton length in the high and pure bounds gives

```math
7b_7=1+[y\equiv0\bmod3]+[q\text{ even}]+[q=0\bmod8]+[y=t]+[q=s\bmod8].
```

On the common digit $G$ of 70 and 210 add $2/7$ as usual. In every other case omit the last indicator in the displayed formula and leave the octant free within the stated half or region. In particular no restriction on the half of 336 enters `555D`.

The table describes the [stored vectors](whole180/). A denotes unrestricted parity for 352 or 448, and L or S denotes the large or small parity. Named parity strings start with the fixed alternative E at 112. For `333D` the last digit of a vector name in the odd half is $s\bmod4$. All four actual octants are checked separately.

| Tuple | Code | Parities | Comparison | Number |
|---|---|---|---|---:|
| `333D` | 100, 101, 300 | EAA | Plain | 3 |
| `333D` | 110, 111 | ELL, ELS, ESL, ESS | Split at 5, four octants | 96 |
| `555D` | 100, 101 | EAA | Plain | 2 |
| `555D` | 300 | EAA | Split at 5 | 3 |
| `555D` | 110, 111 | ELL, ELS, ESL, ESS | Split at 5 | 24 |

Plain uses the full price of 70. For the split at 5 use the [three alternatives in region 0](odd180.md#a-split-at-5). This argument requires only the `1010Y` orientation, the [digit of 100 distinct from G](../mark100/README.md), 81 intact rows and 180 outside region 0. Thus `G270` shortens 70 on the ninth of 270. When 270 differs from $G$ the H1 credit holds. Use it with the H0 credit in `H0` or with the shorter event at 150 in `G150`.

All five positions are excluded. Deleting a redundant 180 would preserve the orientation, tuple and frame. The absence comparison therefore gives the private point as well.

## Verification

The [replay](whole180.txt) records 128 positive comparisons from 16 vectors. They use 11,497 regional tests, including 4,259 double events. The minimum normalized margin, multiplied by $10^{15}$ and rounded down, is **1,212,823,938** for `555D-300-G150`.

Use [the external inputs](../choice389/README.md#replay) and run from this directory. The optional flags `--fast --paired` select the integer accelerators. Add `--cross` to recompute each virtual price in Python.

~~~sh
python3 -Bu whole180.py "$NOTE25" "$UPDATE"
~~~
