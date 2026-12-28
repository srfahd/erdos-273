# Locating 162 and 192 after separating 96 and 108

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. Use [the transformed regions](../routes389/README.md#proof). Write $x,y,z,d,e$ for the destinations of 108, 162, 486, 96 and 192 respectively. Let $t$ equal 0 or 3 for the large or small parity of 256. Region 0 contains the class at 30 and region 1 contains the class at 42.

**Each of 96, 108, 162 and 192 has a private point. The first two occupy different small regions, and neither of the last two lies in region 0.** In particular $x+d=8$. There are further implications.

* If $y\ne x$, then $e=d$, $t=3$ and $z\ne0$. Both 256 and 486 have private points. If also $y=d$, then $z$ is small.
* If $e\ne d$, then $y=x$ and 486 has a private point outside region 0. In particular $e=x$ forces $y=z=x$.
* If 486 is absent or in region 0, then $y=x$ and $e=d$.

At this stage 36 nominal assignments remain. Later comparisons [reduce the list to fourteen](../thirds0103/status.md#counting-the-remaining-assignments). By the destinations of 108 and 162 their numbers are

| 108 | 162 in 0 | 162 in 1 | 162 in 3 | 162 in 5 |
|---|---:|---:|---:|---:|
| 3 | 0 | 3 | 14 | 2 |
| 5 | 0 | 3 | 1 | 13 |

## Reduction

First use the [exclusion of LSX](../by112/LSX/README.md) and [the two large-placement tests](../small96/large108/README.md) with their earlier inputs. These force 96 and 108 into small regions and leave 384 nominal assignments. If $y=x$, the [previous result](../by112/README.md) forces $d=8-x$. If $y=8-x$, the [opposite comparison](README.md) gives the same conclusion, eliminating 64 assignments. For large $y$ the [simultaneous comparison](../smallpair/README.md) eliminates 186 more and proves all the claims for the six remaining assignments there. In particular no assignment has $y=0$. Removing a redundant 162 would allow its nominal assignment to 0, so 162 has a private point.

This leaves 128 assignments with $x,y$ small and $d=8-x$, plus those six. We exclude another 98 of the 128. The proof below treats a missing class by allowing **any** nominal placement. Its price is nonnegative, and if the class is deleted from a test region we may still discard the indicated rows or columns.

## Comparisons with two small ternary destinations

The three digits of each grid give $x,y,z$. Delete 108, 162 and 486 by removing nine, three and one of the widest rows in their respective regions. All these counts are upper bounds. After deleting the actual rows, trim the sorted surviving widths to the list obtained by dropping this many widest rows. This works also for nested or missing classes. Remove 96 in region $d$ by deducting eight columns per remaining row. The [suffix](../columns1100/confirm.py) gives the additional restrictions.

| Suffix | Restriction | Additional deletion |
|---|---|---|
| `O` | $e\ne d$ | None |
| `D` | $e=d,\ t=0$ | Four columns per row in $d$ |
| `T` | $e=d,\ t=3$ | Four in $d$ and one in each small region |
| `U` | $e=x$ | Four in $x$ |
| `V` | $e=x,\ t=3$ | Four in $x$ and one in each small region |
| `W` | $e=1,\ t=3$ | One in each small region |

The four-column deletion removes 192 and the one-column deletion removes 256. Subtract the losses even if deleted columns coincide. Every original nonempty row in a small region has at least 16 columns. Even the combined deduction of 13 leaves a positive width. The [independent check](columns.py) enumerates [131,072 combinations](columns.txt) of vertical masks and checks 80 sets of shapes and retained labels. In a large region all retained rows have width 128 before the binary restriction. Only the single row of 486 can be lost there.

Keep the [full prices and additional discount](../full331/README.md#an-additional-discount-off-the-common-digit), with [the adjustments for deleted rows](../more210/README.md#changes-when-a-large-region-loses-rows). A deleted label has no price. For a retained label take a single compatible residue modulo $\gcd(24,m)$ maximizing the sum of its weighted charges, as in the [exact comparison](../join210/check.py). For 192 use the indicated transformed regions. In `D` or under `--large256` use the even residues modulo 8 for 256. This retains both large regions in the same charge.

The [partition check](../by112/check.py) enumerates all [fourteen orientations](../more70/README.md#comparison) and all eight triples of parities for 112, 352 and 448. Letters after the last hyphen restrict these three in order, `L` for large and `S` for small, with `A` or a missing letter leaving that parity unrestricted. The greatest common divisor with 24 is 8 in each case. Each prescribed parity leaves four possible residues. We use no compulsory length from these three labels. Each orientation and triple must occur exactly once for each grid under the specified restriction. In particular [555V](../by112/555V/replay.txt) splits `1010Y-LS` by 448.

| Archive | Suffix | Prefixes |
|---|---|---|
| [by112](../by112/) | `O` | 350, 351, 530, 531 |
| [by112](../by112/) | `D` | 350, 351, 353, 355, 530, 531, 533, 535 |
| [by112](../by112/) | `T` | 350, 351, 530, 531, 533 |
| [by112](../by112/) | `U` and `W` | 330, 550 |
| [by112](../by112/) | `V` | 331, 335, 353, 355, 533, 535, 551, 553, 555 |
| [192 in 0](../zero192/) | `O` | 330, 331, 333, 335, 550, 551, 553, 555 |
| [192 in 0 or 1](../large192/) | `O` | 353, 355, 533, 535 |
| [256 large](../large256/) | `O` | 330, 331, 335, 353, 355, 533, 535, 550, 551, 553 |

Each listed folder contains the weights, `replay.txt` and `audit.txt`. Every minimum is positive. The smallest is 21,922,055 in units of $10^{-15}$ in [555V-1110Y-LS](../by112/555V/replay.txt). The [union check](coverage.py) counts each excluded tuple once. It checks the stored inventories and conclusions. The [full replay](../thirds0103/status.md#reproduction) recomputes the underlying inequalities.

## Reading the exclusions

If $y=d$, for $z$ large the first three rows of the archive table exclude every possibility. For small $z$ the restricted `O` comparisons exclude $e$ large and also $t=0$ with $e\ne d$. The `V` comparison excludes $e=x$ with $t=3$, and `D` excludes $e=d$ with $t=0$. This leaves only $e=d,\ t=3$, with `533T` also excluded.

If $y=x$, the restricted `O` comparisons always exclude $e=0$. When $z=0$, `U` excludes $e=x$ and `W` excludes $e=1,\ t=3$. The large-parity `O` comparison excludes $e=1,\ t=0$. If $z$ is 1 or $d$, the large-parity `O` comparison and `V` together exclude $e=x$. This proves the claimed implications. The remaining exclusions in the table give the precise count.

An absent or redundant 192 would allow $e=0$. The private-point claims for 256 and 486 follow identically whenever the large parity or region 0 respectively is excluded with the other destinations fixed. The congruences at 96 and 192 must be disjoint, since otherwise the latter would be redundant.

## Consequences by exchange

* If $e\ne d$, private points of 96 occupy both lifts modulo 192. Otherwise put 192 on the sole occupied lift and move 96 over the old 192. Their old classes were disjoint. All nonprivate points of 96 remain covered and the resulting destination of 96 contradicts $d=8-x$.
* If 486 is absent or in region 0, private points of 162 occupy at least two lifts modulo 486. Otherwise move 486 onto the only lift and 162 over the old 486, omitting 162 if necessary. The old classes were disjoint since $y\ne0$. This contradicts the necessity of 162 outside region 0. The same exchange works when $y=1$ and $z=d$, since the resulting $y=d,\ z=1$ is impossible.
* If $y=d$, private points of 108 occupy at least two residues modulo 81. Otherwise put 162 on the sole such residue with the original even parity. Move 108 to the old region of 162, taking the old residue modulo 27 and residue 2 modulo 4. Every old point of 162 outside the frame lies in this new class, since the frame covers 0 modulo 4. The old 108 and 162 were disjoint. Now 108 and 96 occupy the same small region, a contradiction.

## Reproduction and limitation

Run the [reproduction guide](../thirds0103/status.md#reproduction) or check individual entries from this directory. The following example uses [the external inputs](../choice389/README.md#replay). Commands using the optional integer accelerators accept `--fast --paired`.

~~~sh
python3 -Bu ../by112/check.py "$NOTE25" "$UPDATE" 555V
python3 -Bu ../by112/audit.py 555V
python3 -Bu ../by112/check.py "$NOTE25" "$UPDATE" 353O --large192
python3 -Bu ../by112/audit.py 353O --large192
python3 -Bu columns.py
python3 -Bu coverage.py
python3 -Bu transfer.py "$NOTE25" "$UPDATE"
~~~

The [transfer experiment](transfer.py) tests three archived weight vectors on `355T-1110Y-LS`. All three original margins are positive but the [new margins](transfer.txt) are negative. This tests those particular weights only. The [current enumeration](coverage.txt) also applies the later comparisons. None of the surviving tuples has been shown to yield a covering system.
