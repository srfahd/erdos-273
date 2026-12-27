# Two distinct private residues in case 389

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the reference-cell inequalities specified in [the weighted comparison](../rederive339/README.md#1-local-statement-and-inputs) for the actual cover, with the early table from [Pérez's Notes 1–25](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1) and the ordinary ridge-four table, localized errors and 64 common units from [his 27 December release](https://github.com/sergiopereez/erdos-273/releases/tag/partial-2026-12-27). These estimates on the high primes have not been independently proved here. No prior exclusion of a residue pair is needed.

Consider a finite covering of the integers with pairwise distinct moduli $m=p-1$ for primes $p\ge5$. Suppose

```math
 (a_4,a_6,a_{12},a_{16},a_{18})=(0,1,2,2,0),\qquad a_{10}\equiv1\pmod2 .
```

Let $J$ consist of the moduli among 28 and 40 present with an odd residue. Put $k=|J|$. Remove just those $k$ classes and let $G$ be the set left uncovered. Then

```math
 \left|\{x\bmod 280:x\in G\}\right|\ge k+1.
```

**In particular there are two odd integers distinct modulo 280, each belonging to just one class of the original cover, at 28 or 40.** The two private points may belong to the same class. The assertion holds with arbitrary placements or absence at 36 and 72. It applies to every one of the seven 389 entries in [the target list](https://github.com/sergiopereez/erdos-273/blob/ed6ea538330d6f13715472b260fc74db45e1bc7d/updates/2026-12-27/profiles/targets176.txt). It does not exclude any whole entry.

## A replacement argument

The [earlier odd gap theorem](../odd389/README.md) rules out $k=0$. For $k>0$ the set $G$ is entirely odd, and all even integers remain covered. Assume it projects to at most $k$ residues modulo 280. Cover those residues by $k$ auxiliary odd classes at 280, adding arbitrary odd residues to complete the list if necessary. This gives a cover. It may now contain the original class at 280 and up to two extra ones.

We justify using this new family in the comparison. Normalize the original cover first. Each relabeling below preserves congruences, including equivalence modulo 280 in both directions. The original upper bounds for the high charges still apply. The actual high moduli and all their residue classes are unchanged by the replacement in normalized coordinates. In particular the high-prime parameters and reference charges from the original cover can be used without applying any theorem about distinctness to the enlarged multiplicity at 280.

The [low comparison](../rederive339/README.md#3-derivation-of-the-low-prices) takes a **list** of requirements at each point. Repetition only increases a union bound, and the flow estimate counts all forbidden rectangles with multiplicity. For compression, each entry has its own indicator of activity. The telescoping inequality for a sublist still applies when two indicators coincide. There is one contribution per list entry. All copies here have exponent vector $(3,0,1,1,0)$ in the order $2,3,5,7,11$. The original 280 stays free to take either parity. None of the auxiliary classes belongs to the pure list or the unlisted tail. The geometric upper bound for the unlisted tail continues to subtract the original listed moduli, since the *unlisted* classes themselves have not changed. The only modified term is the list of 517 mixed requirements.

## Domains and certificates

Insert missing 36 or 72 with residue zero if needed. If a cover has been enlarged before the argument, the odd gaps obtained after deleting the specified classes are also gaps in the original reduced family. If 36 is odd and contained in 6, delete it and use the even case with a new 36 at zero. Restoring the redundant class cannot fill any of the odd gaps, since 6 remains. Otherwise normalize odd 36 to 3 by [digit permutations](../odd389/README.md#proof-by-parity-of-the-class-at-36). Translate by one and permute the first ternary digit on the new odd parity as in [the 389 comparison](../choice389/README.md#statement-and-domain). Thus original odd classes have transformed parity 0.

For even 36, use the same eight templates and the [subset comparison for all 1296 pairs](../choice389/README.md#extension-to-all-1296-pairs-with-even-36). For odd 36 use the one domain with 72 still priced as a free pure label. There is no physical placement condition on an auxiliary 280 beyond its parity. Its price uses the row widths just like every other mixed requirement. Thus the same subset comparison transfers each modified list without requiring any relation between physical residues of the auxiliary classes.

Each replacement takes the name of the removed label in the stored orders. For instance, in `m28` the entry named 28 denotes an extra 280 with transformed parity 0. The entry named 40 denotes the original 40 with transformed parity 3. If missing, it may be added with this parity. In `both` the two replacement entries are distinct. All orders have length 517. The programs change the binary and the other prime exponents of every replacement before pricing it.

The branch keys are prefixes of assignments at 30, 42, 22, 66, 60, 70 and 88, in that order. Multiples of 3 can use regions 0, 1, 3 and 5, and the other labels use parities encoded by 0 and 3. Absent labels or labels meeting no selected position can take any permitted destination for the upper estimate. When a template has even 72, regions 0 and 1 are identical. Exchange their names together for every region-specific assignment if 30 is in region 1. No branch identifies the two regions in the odd-36 domain. [The path check](paths389.py) tests that every assignment through the maximum depth meets exactly one certificate.

| List | Leaves | Regional tests | Shape terms | Least normalized margin times 10^15, rounded down |
|---|---:|---:|---:|---:|
| [Both replaced](both.json.gz) | 41 | 1849 | 4413 | 1777219516 |
| [Only 28 replaced](m28.json.gz) | 54 | 2516 | 6207 | 509506105 |
| [Only 40 replaced](m40.json.gz) | 54 | 2398 | 6247 | 915811566 |

The [integer calculation](check.py) gives a strictly positive margin in each leaf. Hence the replacement cover is impossible, proving the bound.

For $k=1$ all gaps are private to the unique removed class. For $k=2$ at most one residue modulo $\operatorname{lcm}(28,40)=280$ can belong to both removed classes, by the Chinese remainder theorem. Of the at least three projected gap residues, at least two therefore give private points. This rules out the hypothesis of [the earlier recoloring argument](../odd389/README.md#if-neither-class-has-an-odd-private-point).

## Verification

Set NOTE25 and UPDATE as in [the earlier instructions](../choice389/README.md#replay). In this directory run

~~~sh
python3 -B ../choice389/lift.py
python3 -Bu check.py "$NOTE25" "$UPDATE" --fast
python3 -Bu audit.py "$NOTE25" "$UPDATE" --fast
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 5
~~~

Compare [the integer replay](replay.txt), [the alternative label replay](audit.txt) and [the rational comparison](confirm.txt). Omit `--fast` for the pure Python backend. The audit renames the replacements with unused identifiers, rebuilds their exponents and checks all seven assignment coordinates jointly, including the region exchange. The second pricing implementation [integrates ranks](../rederive339/kernel.py) on the original grid. It copies the activity and valuation data of 280 at every rank into each replacement position. It keeps rational high coefficients until the last step. Floors can differ by one unit.

The optional floating search requires the [priorities dependencies](../priorities/README.md#replay), including `quick.so`. With NOTE25 and UPDATE exported, run `sh generate.sh /tmp/new-gaps389` from here with a fresh destination. The initial search allows both even labels and the auxiliary ones. It omits even labels in more difficult branches. The [packer](pack.py) removes every unused label and gives its identifier to the corresponding replacement. The resulting orders are checked from scratch, independently of the search margins. New proposals may differ and require their own replay.
