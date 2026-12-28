# The region of 60 when 28 is absent in case 389

**Fahd AfwAllah** · 28 December 2026 · [Attribution](../../README.md#attribution-and-review-status)

## Conditional conclusion

Use the hypotheses and notation of [the calculation without 28](../without28/README.md), including the external ordinary ridge-four bounds. In the six pairs left by [the trim at 96](../without28/README.md#trimming-the-region-used-by-96), if 28 is absent then **60 lies in the same region modulo 6 as 30**. In particular $a_{60}\equiv a_{30}\pmod6$. The classes at 30 and 60 are nevertheless disjoint since 30 divides 60 and 60 has a private point.

## Proof

By the preceding results 60 is odd with a private point. It cannot be contained in 6. Suppose it lies in the region $S$ of 42. Apply the same translation and permutations as in [the two-region calculation](../slices389/README.md). Place $R$ at index 0 and $S$ at index 1. In these coordinates 30 is in region 0, the classes at 42, 60 and 66 are in region 1, and 10, 22, 40, 70, 88 and 100 have even parity. The parity of 40 follows from [the odd gap result](../odd389/README.md).

Remove the prescribed classes at 4, 6, 12, 16, 18, 36, 72 and 96. Use the original addresses to compute the widths on the grid modulo $6912=256\cdot27$. At every remaining pure label use the individual maximum **before** removing 96, an upper bound after removal. The [enumeration](geometry.py) verifies the same widths and pure upper bounds for the 24 triples

```math
(a_{36},a_{72},a_{96})\in\{6,30\}\times\{10,34,58\}\times\{22,46,70,94\}.
```

Regions 0 and 1 are full. Hence on the transformed even integers we may swap the two second binary digits, fixing the low bit and preserving all the removed classes. This puts 40 in half 0, where half $h$ means residue $2h$ modulo 4. We check both halves for 60. Each full region has nine rows of width 128, or nine of width 64 in a half. Region 3 has three rows of width 48. In region 5 the class at 96 removes eight columns per row, leaving six rows of width 40 and three rows of width 24. Regions 2 and 4 are empty.

Apply the [shared half comparisons](../halves339/README.md#combining-the-tests) using only records `p`, `H`, `d0` and `d1`. No assignment bounds are used. The [checker](check.py) drops 28 from the mixed list and from each order, recomputing the remaining marginal prices. The [independent calculation](confirm.py) retains the full order, assigns zero cost to 28 and uses the [sublist bound](../rederive339/README.md#compression-and-one-hand-calculation). It eliminates the two increments jointly using their sum. Both methods charge 100 across the even parity and keep a single half assignment for it across the relevant tests.

| Half of 60 | Tests | Margin after dropping 28 | Margin keeping its place |
|---|---:|---:|---:|
| 0 | 38 | 106828138920 | 105893299341 |
| 1 | 36 | 735087029818 | 734737697011 |

Margins are normalized, multiplied by $10^{15}$ and rounded down. Both branches contradict coverage, proving the conclusion. This leaves open the case of 60 in $R$.

## Replay

Set NOTE25 and UPDATE as in [the eight-pair calculation](../choice389/README.md#replay). In this directory run

~~~sh
python3 -B geometry.py
python3 -Bu check.py "$NOTE25" "$UPDATE" --fast
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
~~~

Compare [geometry.txt](geometry.txt), [replay.txt](replay.txt) and [confirm.txt](confirm.txt) for the [certificate](cert.json.gz). Omit `--fast` for pure Python.

There is a further consequence. In these six pairs, if 28 is absent, **10, 30, 40 and 60 are pairwise disjoint**. The first three are disjoint by [meet389](../meet389/README.md). Class 60 has a private point, so cannot meet either 10 or 30 by divisibility. By the [two-region extension](../meet389/README.md#a-private-point-in-each-odd-region), 40 has a private point in each live odd region, in particular the one containing 60. If 40 and 60 met, agreement modulo 20 and membership in that region modulo 6 would put this point of 40 inside 60, a contradiction.

The [optional generation](../mix389/search.py) uses the [priorities dependencies](../priorities/README.md#replay). In a [separate probe](probe.txt) with 60 in the region of 30, the same search stayed negative at the cutoff for either choice of half. The second command reproduces that diagnostic only. Both commands use floating point.

~~~sh
python3 -Bu ../mix389/search.py "$NOTE25" "$UPDATE" /tmp/no28-alternate.gz no28
python3 -Bu ../mix389/search.py "$NOTE25" "$UPDATE" /tmp/no28-probe.gz no28probe
~~~
