# The classes at 30 and 42 must disagree

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem). In every such cover **the classes at 30 and 42 have different residues modulo 6**. One is 3 and the other 5. Write $R_0$ for the progression of 30 and $R_1$ for that of 42.

It suffices to exclude [the two agreement words](../trim88/README.md#the-weighted-inequality) `0000100` and `0001100`. In transformed coordinates 10, 22, 28, 40, 70 and 88 pay in both large regions. The classes at 30 and 42 pay in region 0, and 66 pays in region 1. The first digit of the filename is the region of 60.

## The extra term from 150

Use the [35 geometries and discount at five](../loss0100/README.md) with the [rule for either region of 60](../even66/README.md#proof-of-exclusion). A letter `J` after the first hyphen allows 150 in any region at its maximum price. Otherwise use two comparisons.

* `N` allows 150 in regions 1, 3 or 5. A missing class may be charged here, as may a class disjoint from the free grid.
* `S` fixes 150 in region 0. Keep this label among the 517 mixed charges. Since $150=2\cdot3\cdot5^2$, its condition on the first two axes is satisfied at every point there. The lower bound on the sum of singleton lengths in region 0 increases by $1/25$.

For `S` replace $H_t$ in region 0 only by

```math
H'_t=\frac{(\min(800,200t+40)-d)_+}{1000-d}.
```

This is bounded both by the available loss and by $\alpha_0$. With spare capacity to suppress targets it is zero. It applies even when the new restriction intersects other cylinders at 5. Keep all other terms of the [sorting argument](../loss0100/README.md#sorting-the-discount), with the following adjustment. When 60 lies in region 0, the outer saving for aligned halves is $(H'_4+H'_3)/2$. For opposite halves we can still use $(3H'_3-H'_2)/2$ on the outer strip and $H'_2$ on all inner strips by the monotone comparison of ranks one and two. The cap at 800 can break convexity. Therefore use the **minimum of the two outer savings**. If 60 is in region 1, the outer saving in region 0 is simply $(H'_2+H'_3)/2$. In either case charge pure labels of binary valuation one with the mean of the outer and inner discounts and use the minimum $H'_2$ for the other pure labels and the unlisted groups prime to 5. The [finite audit](../loss0100/audit.txt) includes both choices for the extra term.

This is why the [fractional obstruction](../barrier0100/README.md) on the same `555T` grid poses no contradiction. The point there is allowed to split 150 and the test coefficients there take no extra saving for that label.

## Exhaustion

The second column lists the cases requiring two certificates. Each other case uses `J`.

| Word | Cases split by 150 | Files |
|---|---|---:|
| `0000100` | `333D`, `333T`, `335T`, `35X`, `53X`, `553T`, `555D`, `555T` | 43 |
| `0001100` | `333D`, `333T`, `555D`, `555T` | 39 |

The [first verification](replay.txt) covers $2\cdot2048\cdot4=16384$ assignments by 512 comparisons with 7,053 tests. Its minimum normalized margin at scale $10^{15}$ is 686269253. The [second verification](confirm.txt) gives 686269254, also in `0-J-555O`. A cover requires a nonpositive margin. This proves the theorem.

## Two residues after deletion

Return to the original coordinates. Let $n=30$ or $42$, let $R$ be its progression and $R'$ the other large progression. Let $m$ be a distinct odd-residue class modulus in the cover, divisible by $n/3$. Require that the two classes can be reassigned without changing the fixed frame, the parity of 10 or the other member of the pair 30, 42.

**After deleting $m$ and $n$, the uncovered integers in $R$ occupy at least two residues modulo $m$.** Otherwise use $m$ on the sole residue there, omitting it if none is needed. In $R'$ all gaps belong to the old class at $m$. As $n$ is the least common multiple of $n/3$ and 6, these gaps can be covered by one class modulo $n$ in $R'$. If there are none, place $n$ anywhere in $R'$. The third odd progression is already covered by 6. This gives a cover where 30 and 42 agree, a contradiction. When $m=10$ and no residue is needed, retain an arbitrary odd class there to preserve the parity hypothesis.

In particular this applies to $m=10,40,60,70$ for $n=30$ and to $m=28,70$ for $n=42$. The case $m=10$ forces a private point of 10 in $R_0$, since 30 lies over just one residue modulo 10 and is disjoint from 10. **If 60 lies in $R_1$, the private points of 30 occupy both lifts of its residue modulo 60**. In that case 60 contributes nothing in $R_0$, so all gaps there after the two deletions are private points of 30.

## Reproduction

Use the [same two external directories](../choice389/README.md#replay) and run here. The first command accepts `--fast` after the worker count. The last line is an optional search using the [numerical dependencies](../priorities/README.md#replay).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 3
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 5
python3 -Bu ../loss0100/search.py "$NOTE25" "$UPDATE" /tmp/new-agree --agree 0-S-333T 1-S-555D
~~~
