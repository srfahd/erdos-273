# A necessary class at 256 and lower bounds on private points

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. Use [the two pairs theorem](../extend355/pairs.md) and [the restrictions on 486](../pairs550/others.md). A cell is one residue modulo $N=256\cdot243$. Write $P_m$ for the number of cells containing a private point of the class at $m$. Count zero for an absent class.

**The class at 256 always has a private point.** More precisely,

* For 256 odd in the original coordinates, $P_{256}\ge16$ and $P_{486}\ge3$.
* For 256 even and 486 in either small region, $P_{256}\ge24$.
* If 486 is absent or in region 0 then $P_{256}\ge72$. If 486 has no private point then $P_{256}\ge71$. In either of these situations the original residue at 256 is 10 modulo 16, and 256 is disjoint from 96 and 192.

## Paying for cells

Use the [comparisons on `330D` and `550D`](../fine70/short.md) with the [support bound for unlisted moduli](../tail355/README.md). Write $x=3,5$ for the common region of 108 and 162, choosing the grid beginning with $x$. Keep the same deletions for 108, 162, 96 and 192. Discard a row of region 0 for 486, the actual row if 486 lies there and an arbitrary row otherwise. In the latter case we will pay separately for any required points of 486. No other mandatory placement or discount in these comparisons depends on 256 or 486.

For one certificate let $W_z$ be the sum of all regional test weights in region $z$. Let $D$ be its **unnormalized** positive margin, using a lower bound obtained by rounding the normalized margin down at scale $10^{15}$ and multiplying by the total weight. Let $C$ be the cost charged there for 256 on the large parity. This is the [ordinary pure cost](../join210/check.py) with binary rank 4 (capped), ternary divisibility flag $9\nmid256$ and a maximum over the four even transformed addresses modulo 8, summing over all compatible tests before maximizing.

In the [covering inequality](../rederive339/README.md) one can pay for a cell in region $z$ at cost at most $W_z/N$. Indeed the first two coordinates have uniform initial mass, the singleton and pair steps use subprobabilities, and later stages preserve earlier marginals. Each test in the region therefore needs at most $1/N$ for that cell. If the cell is outside a test the true cost is zero. This uses no discount on the cells purchased. Keep every other term of the inequality, including all shape and ordering constraints, unchanged. Thus replacing the charge $C$ by a payment strictly below $C+D$ still gives a contradiction. It suffices to pay for cells containing points which would otherwise be uncovered. This is a union bound within the original cover, so private-point assumptions used in the other charges are unchanged.

The [verifier](verify.py) establishes the following three strict inequalities for every certificate.

```math
\begin{aligned}
N(C+D)&>71\max(W_3,W_5),\\
N(C+D)&>48W_x+15\max(W_0,W_1),\\
ND&>2W_x.
\end{aligned}
```

## Consequences

When 256 and 486 are each small or absent, the first inequality requires at least 72 cells containing a point covered only by one or both of these labels. A small 486 occupies one row of at most 48 cells outside the frame. Therefore 256 must have at least 24 private cells. If 486 is absent this gives at least 72. If 486 is in region 0 its discarded row takes care of it, so again at least 72 private cells of 256 are necessary when 256 is small.

By [the five exclusions](../pairs550/others.md), an absent or odd 256 forces 486 into $x$. Absence has just been ruled out. For odd 256 the two classes are disjoint by parity. Paying for the row of 486 and all private cells of 256 now gives $P_{256}\ge16$ by the second inequality. Alternatively keep the full charge $C$ and pay only for the private cells of 486 in addition. The third inequality yields $P_{486}\ge3$. When 486 is in region 1, the five exclusions already give the required private point of 256. These cases prove the first assertion.

If 486 has no private point, remove it. In the remaining cover 256 has at least 72 private cells. At most one can be lost when restoring 486, since the intersection of 256 and 486 is empty or a single cell modulo their least common multiple $N$. This also handles two individually redundant classes without assuming that both may be removed at once.

Finally, when 486 is absent, in region 0 or redundant, the five exclusions give $x=3$ and even 256, applying them after deletion if necessary. By the [frame geometry](../extend355/widths.md) and the [wide residue result](../wide33/README.md), 108 and 162 remove twelve different wide rows of region 3. A column other than 10 modulo 16 misses all narrow rows, so it can have at most $15+54=69$ private cells. If 256 meets 96 or 192, that class covers its entire column within region 5, leaving at most 42 possible cells in region 3. Both bounds contradict $P_{256}\ge71$.

## Reproduction

Run in this directory with [the two external inputs](../choice389/README.md#replay). The optional flags `--fast --paired` enable the integer accelerators. The [replay](replay.txt) reports the minima of the three ratios, multiplied by 1000 and rounded down.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
