# Nine necessary classes if 28 is absent in case 389

**Fahd AfwAllah** · 28 December 2026 · [Attribution](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the comparison and numerical inputs of [the odd gap result](../odd389/README.md), including the ordinary ridge-four bounds of [Sergio Pérez's 27 December release](https://github.com/sergiopereez/erdos-273/releases/tag/partial-2026-12-27). No exclusions of residue pairs from that release are assumed.

Consider a finite cover by classes $C_m$ of distinct moduli $m=p-1$ with $p\ge5$ prime. Write $a_m$ for the residue. Suppose that 28 is absent and that

```math
(a_4,a_6,a_{12},a_{16},a_{18})=(0,1,2,2,0),\qquad a_{10}\equiv1\pmod2.
```

Take $`a=a_{36}\in\{6,30\}`$ and $b=a_{72}$ in standard ranges, with $b=0$ if 72 is absent. Suppose

```math
 b\bmod 6\in\{0,1,2,4\},\qquad b\not\equiv22\pmod{24},\qquad a+b\not\equiv0\pmod{36}.
```

These conditions select 86 pairs, including $(6,10)$.

**The eight classes at 22, 30, 42, 60, 66, 70, 88 and 100 occur with odd residues. The class at 96 occurs with residue 10 modulo 12. Each of these nine classes has a private point in the full cover.** A private point belongs to that class alone.

Let $R$ be the residue class modulo 6 containing $C_{30}$. It is one of $3,5\pmod 6$. Let $S$ be the other.

* Both $C_{42}$ and $C_{66}$ lie in $S$.
* The classes at 22, 70 and 88 each have a private point in $S$. The class at 100 has a private point in $R$.
* The classes at 22, 66 and 88 are pairwise disjoint. Also 70 is disjoint from 42, and 100 is disjoint from 30.

These restrictions leave the possibility of a cover open.

## Proof

By [the odd gap result](../odd389/README.md), 40 occurs with odd residue. Insert 72 at zero if absent. First work on the template $(6,10)$ with the translation and digit permutation of [the eight-pair calculation](../choice389/README.md#statement-and-domain). As in [the two-region comparison](../slices389/README.md), regions 0 and 1 are full and interchangeable, regions 3 and 5 contain 3 and 8 points respectively, and the others are empty. In these coordinates 10 and 40 have even parity.

Apply the [whole-region comparisons](../choice389/README.md#weighted-proof) with the ordinary ridge-four bounds. In each test set the price of 28 to zero. This uses the [telescoping bound](../rederive339/README.md#compression-and-one-hand-calculation) on the sublist with 28 removed. As usual a label serving no free point, including an absent label, may be priced at any live destination. The class at 96 is a pure label. Its contribution uses individual maxima in the specified region.

The [certificate](cert.json.gz) has 25 leaves. Each contradicts necessary coverage under the assumptions of that leaf. The [checker](check.py) verifies 1,445 weighted regional tests and 2,842 shape terms. The least positive normalized margin, rounded down at scale $10^{15}$, is 4922014453 at `private88=1`.

### Consequences of the first 21 leaves

Use the order 30, 42, 22, 60, 66. For a modulus divisible by 3 take the four live regions 0, 1, 3, 5. For other moduli use parity codes 0 and 3. By exchanging 0 and 1 first, the initial choices for 30 reduce to 0, 3, 5. Carry every other placement along with that exchange.

* The paths `3` and `5` force 30 to region 0, now called $R$. Give an absent or inactive 30 index 3 to rule out that possibility.
* The paths `03`, `05`, `000`, `003` and `013` leave only the prefix `010`. Thus 42 lies in region 1, now called $S$, and 22 has parity 0.
* The paths `0103`, `0105` force 60 into one of the two full regions. The paths `01000`, `01010` now rule out 66 in region 0.
* With prefix `010`, the leaves `66=3`, `66=5` leave only region 1 for 66. The leaf `70=3` forces parity 0 at 70. The three leaves `96=0`, `96=1`, `96=3` leave only region 5 for 96.
* Also with prefix `010`, for each of 88 and 100 the two leaves with its parity code 3 exhaust both choices for the parity of 112. Thus 88 and 100 have parity 0.

Each of the nine labels is compulsory. If absent or serving no selected position, it could be assigned one of its prohibited destinations in the corresponding comparison. If it lacked a private point, it could be deleted, contradicting this necessity. In original coordinates parity code 0 means odd.

### Last four leaves

For each of 22, 70 and 88 in turn suppose it lacks a private point in $S$. Test the prefix `010` with that label assigned parity 0 but omitted in region 1. This is valid because the other classes cover that entire region. Do the same for 100 in region 0. As in [the two-region argument](../slices389/README.md), the prices of all retained labels in the original order are still upper bounds. These four comparisons prove the asserted locations of the private points.

### Transfer to the 86 pairs

Use the [subset comparison](../choice389/README.md#extension-to-all-1296-pairs-with-even-36). For both values of $a$ the checker tests all 72 values of $b$. Exactly the claimed pairs admit the transfer. The two original odd regions remain full. The choices of subsets and the permutation of the original even regions are common to all tests. Any placement giving zero contribution on the selected subsets can be assigned a prohibited destination as above. The only possible source of the eight selected even positions corresponding to region 5 is the original region $x\equiv1\pmod3$. Indeed among the original even positions the region $x\equiv0\pmod3$ has fewer than eight available, and $x\equiv2\pmod3$ is empty. Hence the even class at 96 has residue 1 modulo 3. Since it has a private point it avoids the prescribed class at 4, so its residue is 2 modulo 4 and therefore 10 modulo 12. Any private point in the enlarged cover persists on removing the inserted class at 72.

### Disjointness

The modulus 22 divides 66 and 88, so neither of the latter two classes can meet 22 without losing its private point. An intersection of 88 with 66 gives agreement modulo 22. In $S$, agreement modulo 22 implies agreement modulo 66, contradicting the private point of 88 there. Similarly 70 meeting 42 gives agreement modulo 14 and forces every point of 70 in $S$ into 42. For 100 meeting 30 the same argument uses agreement modulo 10 in $R$.

## Replay

Set NOTE25 and UPDATE as in [the eight-pair calculation](../choice389/README.md#replay). In this directory run

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" --fast
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
~~~

Compare [replay.txt](replay.txt) and [confirm.txt](confirm.txt). Omit `--fast` for pure Python. The [second calculation](confirm.py) enumerates branch decisions separately and uses [the rational comparison](../choice389/confirm.py). Its margins may differ by one unit in the final place because of rounding.

## Trimming the region used by 96

**Further conditional conclusion.** In 80 of the 86 pairs above, 28 must occur with a private point. The six remaining pairs have $`a\in\{6,30\}`$ and $`b\in\{10,34,58\}`$. In those six, absence of 28 requires

```math
a_{96}\in\{22,46,70,94\}.
```

As above, use $b=0$ for an absent 72. This conclusion concerns a full cover satisfying the initial conditions on the frame and the pair. It removes the hypothesis of absence of 28 for the 80 pairs.

Suppose 28 is absent. Apply the preceding theorem first, on the full cover. Its restrictions on the actual labels remain valid when choosing any new subsets for a second comparison. In particular 96 lies in the original even region $x\equiv1\pmod3$, which gives region 5 in the template. Write $r=a_{96}$. The case $r\equiv2\pmod{16}$ is excluded since the class would then be contained in 16. Test every other $r\equiv10\pmod{12}$.

On the grid modulo 144, a point is compatible with 96 exactly when it agrees with $r$ modulo 48. Each compatible grid point contributes mass $1/288$ by the Chinese remainder theorem. Thus it suffices to retain at most two such points to reduce the bound for 96 to $1/144$.

The [enumeration](cut96.py) works in the original coordinates. It checks that both odd regions remain full and that the other two even regions admit the usual subset comparison without interchanging them. For the indicated region of 96 there are eight or nine available positions.

* If there are nine, try deleting each single position in turn.
* If there are eight, keep them all.

Require the three row widths to be $2,3,3$ after sorting and the six pure maxima to be no larger than on the template. The selected eight positions are used unchanged in **every** test of that comparison. The selection can depend on the actual residue at 96 because a cover must cover every such subset. The price bound for the fixed 96 now uses its actual count on the selected set. Every other pure price retains the corresponding template maximum. The mixed prices and high profiles depend only on the row widths. If a previously fixed class happens to serve no selected point, its original placement is still an upper estimate for its zero cost.

For every admissible choice achieving the bound $1/144$, use the [two further certificates](cut96.json.gz). Take 30 in region 0, 42 and 66 in region 1, 96 in region 5, and transformed parity 0 at 10, 22, 40, 70, 88 and 100. Keep 28 absent. Split 60 between regions 0 and 1. The two leaves have 72 and 77 tests, with 116 and 122 shape terms. Their normalized margins rounded down at scale $10^{15}$ are 394724754807 and 415654109343. Both contradict coverage.

The enumeration finds a successful subset for every candidate $r$ in 80 pairs. Thus 28 must occur in those pairs, and deletion rules out its having no private point. For the remaining six pairs the only $r$ without such a subset are precisely the four listed residues. This proves the further conclusion.

~~~sh
python3 -Bu cut96.py "$NOTE25" "$UPDATE" --fast
python3 -Bu confirm_cut96.py "$NOTE25" "$UPDATE" 3
~~~

Compare [cut96.txt](cut96.txt) and [confirm_cut96.txt](confirm_cut96.txt).

The [direct enumeration](direct96.py) repeats the counting step on the original grid. It considers 516 triples after removing residues at 96 already covered by 4 or 16. Of these, 492 admit a cut to two positions modulo 288. For the other 24 the class at 96 is disjoint from all eight prescribed classes at 4, 6, 10, 12, 16, 18, 36 and 72. This follows by checking disagreement modulo the respective greatest common divisors, using parity for 10. Run `python3 -B direct96.py` and compare [direct96.txt](direct96.txt).

Thus the result here adds 80 pairs to [the previous 1584](../class40/README.md) with no overlap in the residue at 36. For all 1664, both 28 and 40 have private points. For 40 on the additional 80 pairs this follows from [drop40](../drop40/README.md), since none meets its exception. The [region test for 60](../cut60case/README.md) further restricts the six outstanding pairs of this calculation.
