# Private points in two odd regions of case 389

**Fahd AfwAllah** · 28 December 2026 · [Attribution](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the comparison and numerical inputs of [the odd gap result](../odd389/README.md), including the ordinary ridge-four bounds of [Sergio Pérez's 27 December release](https://github.com/sergiopereez/erdos-273/releases/tag/partial-2026-12-27). No exclusions of residue pairs from that release are assumed.

Consider a finite cover by classes $C_m$ of distinct moduli $m=p-1$ with $p\ge5$ prime. Write $a_m$ for the residue of $C_m$. Assume

```math
(a_4,a_6,a_{12},a_{16},a_{18})=(0,1,2,2,0),\qquad a_{10}\equiv1\pmod2.
```

Let $a=a_{36}$ and $b=a_{72}$, assigning zero to either missing class. Suppose

```math
a\bmod 6,\ b\bmod 6\in\{0,1,2,4\},\qquad
a\not\equiv10\pmod{12},\quad b\not\equiv22\pmod{24}.
```

In addition, require

```math
a\in\{6,30\}\implies a+b\not\equiv0\pmod{36}.
```

Take standard representatives. These conditions select 941 pairs, including $(6,10)$.

**At least one of 28 and 40 has an odd private point.** A private point belongs to that class alone in the original cover.

There is a more precise conclusion when both classes have odd residues. Let $R,S$ be the two regions $3,5\pmod 6$ in either order. The following two statements hold unless $C_{30}\subseteq R$ and $C_{42}\subseteq S$ simultaneously, with both classes present.

1. Deleting 28 and 40 together leaves a gap in $R$.
2. Either 28 has a private point in $R$ or 40 has a private point in $S$.

In particular, when 28 and 40 are both odd, if 42 is odd, $a_{42}\not\equiv1\pmod6$ and 42 meets 28, then **40 has a private point in each of the two regions and is disjoint from 30**. The assertions constrain the cover and do not exclude the pair.

## Proof at (6,10)

Assume both 28 and 40 are odd. Use the translation and digit permutation in [the eight-pair calculation](../choice389/README.md#statement-and-domain). After removing the seven initial classes other than 10, the region counts modulo 144 are

```math
 (24,24,0,3,0,8).
```

The two full regions now carry the even parity. Exchanging their first ternary digits only on the even integers preserves the seven removed classes and all prescribed parities. Thus put $R$ at index 0 and $S$ at index 1. The labels 10, 28 and 40 all have transformed parity 0. For each of 30 and 42 use its transformed region, one of 0, 1, 3 or 5. For an absent class or a class serving no free point use index 3 as an upper estimate of its zero contribution. This convention cannot introduce the excluded assignment $(0,1)$.

Suppose statement 1 fails. The other classes cover all of $R$, so omit 28 and 40 from the comparisons in region 0. Suppose instead that statement 2 fails. In region 0 one may omit 28 while retaining 40. In region 1 one may omit 40 while retaining 28. These regions are disjoint, so preserving the other class in each comparison avoids any assumption about the intersection of 28 and 40.

In either case apply the [weighted comparison](../choice389/README.md#weighted-proof) with the ordinary ridge-four bounds. In each region concerned, set the price of an omitted label to zero. This uses the [telescoping bound](../rederive339/README.md#compression-and-one-hand-calculation) on the sublist with the omitted labels deleted. The marginal prices from the full order still bound the costs on that sublist. All other terms are unchanged, with the same high charges across the tests. In particular no new price is assigned to an intersection.

For each failure hypothesis the [certificate](cert.json.gz) has one leaf for each of the 15 assignments to 30 and 42 outside $(0,1)$. The [checker](check.py) evaluates every weighted sum. Its three-digit keys give the region of omission of 40 followed by the assignments of 30 and 42. The region of omission of 28 is always 0.

| Statement assumed false | Leaves | Regional tests | Shape terms | Least margin, floored at scale $10^{15}$ |
|---|---:|---:|---:|---:|
| 1 | 15 | 295 | 1,550 | 21799569868 |
| 2 | 15 | 299 | 1,583 | 5567344281 |

All margins are positive, contradicting each failure hypothesis.

## Transfer and consequences

Insert any missing 36 or 72 at zero. The [exhaustion](lift.py) checks exactly which pairs among all $36\cdot72$ admit the [subset comparison](../choice389/README.md#extension-to-all-1296-pairs-with-even-36) with the single template $(6,10)$. The eligible pairs are precisely those in the statement. In all 941, the original odd regions have the same widths and pure maxima as the template. The same two are full and the third is empty. Choose subsets and a permutation of the other regions as in the subset comparison. Transport all labels and tests with the same permutation. Keep the two full regions in the order $R,S$, using the template symmetry if necessary. A label at 30 or 42 serving no selected position can still be priced at index 3. Thus each eligible pair inherits both statements. A gap after the specified deletions or a private point in the enlarged cover persists when the inserted classes are removed.

At most one of the two orderings is exceptional, so statement 2 gives the unconditional private point when both classes are odd. If at most one class is odd, use [the odd gap result](../odd389/README.md). Every odd gap after both are deleted has to be private to the unique odd one.

Finally let $R$ contain the indicated odd class at 42 meeting 28. Their residues agree modulo 14. Since $\operatorname{lcm}(14,6)=42$, every point of 28 in $R$ belongs to 42. The ordering with this $R$ cannot be exceptional. Statement 1 forces a private point of 40 in $R$ and statement 2 forces one in $S$. An intersection with 30 would give agreement modulo 10, placing all points of 40 in the region of 30 inside that class. If this region were $1\pmod6$, the intersection would require a redundant 30 already contained in 6. In that case 30 can be moved to a live odd region, keeping agreement modulo 10, contradicting the same argument there. An even 30 cannot meet 40.

## Replay

Set NOTE25 and UPDATE as in [the earlier replay](../choice389/README.md#replay). In this directory run

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" --fast
python3 -B lift.py
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
~~~

Compare [replay.txt](replay.txt), [lift.txt](lift.txt) and [confirm.txt](confirm.txt). Omit `--fast` for pure Python. The [second calculation](confirm.py) uses the independent rational comparison in [choice389](../choice389/confirm.py). It counts 28 only in region 1 and 40 only in the region opposite its omission. Margins may differ by one unit in the last place because of rounding.

For optional floating-point regeneration, install the [search dependencies](../priorities/README.md#replay) and run

~~~sh
python3 -Bu search.py "$NOTE25" /tmp/new-slices389.json.gz "$UPDATE"
~~~

The search supplies proposals only. Any replacement certificate requires its own exact replay.
