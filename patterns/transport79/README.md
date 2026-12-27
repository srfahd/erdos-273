# Exactly 79 templates for a rank comparison on 176 targets

**Fahd AfwAllah** · 28 December 2026 · [Attribution](../../README.md#attribution-and-review-status)

## Result

Take Sergio Pérez's [list of 176 targets](https://github.com/sergiopereez/erdos-273/blob/ed6ea538330d6f13715472b260fc74db45e1bc7d/updates/2026-12-27/profiles/targets176.txt). His [selection by row widths](https://github.com/sergiopereez/erdos-273/blob/ed6ea538330d6f13715472b260fc74db45e1bc7d/updates/2026-12-27/profiles/README.md) gives 81 templates. We allow a change of widths using stochastic domination on a small rank grid. **The minimum for the transfer rules below is 79**, including under a relaxation that ignores pure prices and allows larger subsets. The minimum refers to one-step transfers with templates drawn from the given list.

This is a finite statement about two input files. Its proof uses no external estimates on primes. Its application to the open problem depends on the earlier reductions to these targets. The number of actual targets remains 176. We give no exclusion by counting templates.

For the comparison application we use whole regions, ordinary rank compression, fixed low caps within each test and the six pure price bounds below. In particular we do not reserve additional pure classes before compression. The wider range of comparisons allowed under exact matching of widths in Pérez's work need not transfer by the new rule.

## A target and a template

A row records $(g,S,a,b)$, the gap count on the 720 grid, the case label and the two residues at 36 and 72. Read the five residues for 4, 6, 12, 16, 18 and the parity of 10 from `cases.csv` at `once` equal to $S$. Translate these six entries by $1-a_6$. The given $a,b$ are already in translated coordinates. Let $U$ be the set modulo 144 left by the five translated classes and the two classes at 36 and 72. We check that $5|U|-|U\cap A|=g$ where $A$ is the parity of 10.

Separate the addresses into the two parity triples, each of three regions according to the residue modulo 3. Use the parity of 10 first. In a region group the addresses into rows by residue modulo 9. Each row has up to eight binary columns modulo 16. Let $w=(a,b,c)$ be the decreasing list of row widths, allowing ties and zeros. Its compressed diagram has the three rows in this order, aligned on the left. Its size is $n(w)=a+b+c$.

Cut the binary axis into bands $[0,1),[1,2),[2,4),[4,8)$ of **decreasing** rank. The first ternary row is of rank at least two, and the next two are of rank one. On these two rank chains an upper set takes an initial segment of the first row and a possibly shorter initial segment in each of the next two, of equal length in both. Consequently its number of points is

```math
 R_{x,y}(w)=\min(a,x)+\min(b,y)+\min(c,y),\quad 0\le y\le x,\quad x,y\in\{0,1,2,4,8\}.
```

There are just 15 entries including the empty and full sets. If a band is subdivided by higher prime powers, the diagram occupies either all or none of each terminal unit square. Within these squares the refined ranks have the original conditional law.

## The two rules

Take a template $P$ and an actual target $Q$ from the list. Both rules require a bijection of regions preserving the distinction between the parity of 10 and the other parity, and allow arbitrary permutations within each triple. Thus the names even and odd can be exchanged together. Empty template regions impose no condition. In a nonempty template region of widths $p$, choose a subset of the corresponding physical region of $Q$ and denote its widths by $w$.

* **Relaxed rule.** Require $n(w)\ge n(p)$ and $n(p)R_{x,y}(w)\le n(w)R_{x,y}(p)$ at each of the 15 entries.
* **Price rule.** Additionally require equality of sizes. For each of $16,18,36,48,72,144$, the largest number of selected addresses in a single residue modulo that divisor must be at most the corresponding maximum on the template region.

A collection suffices if each of the 176 input rows is served by at least one of its members. Both minima will follow from the same 79-element set. The relaxed rule serves to prove a lower bound. We use only the price rule to transfer inequalities.

## Why this transfers whole-region tests

The entrywise inequalities imply that the average of every increasing function of the two ranks is at most the template average. Indeed, subtract its minimum and express it as a sum of nonnegative increments times indicators of upper level sets. Refined ranks obey the same comparison by first averaging within the terminal squares. Refinements are independent on the two axes and their conditional laws are ordered, so these averages remain increasing.

Use the [loss and rank derivation](../rederive339/README.md) with the initial domain now on the 144 grid. Fix an actual sublist of compatible low labels. **Before taking successive price differences**, its total compressed loss is increasing in the two ranks, since raising either rank can only activate more labels. The average comparison and equality of sizes bound this loss by the same sublist's loss on the template. Only now telescope on the template along the supplied order. This avoids any assumption that a difference of two increasing functions is increasing.

At a high prime, for the actual assignments, the positive part of the active sum is also increasing in these ranks. With other ranks fixed, compare its integral on the two diagrams in exactly the same way. The conditional charge variables are defined before applying the profile. They can therefore still be shared across the tests, transporting parity and region names by the single bijection. Any common cell bounds used must themselves respect this relabeling.

For a listed pure modulus $m$ the direct price is the greatest multiplicity at divisor $\gcd(144,m)$ divided by $\operatorname{lcm}(144,m)$. Enumerating admissible $2^a3^b\le10^6$ outside the seven removed classes gives exactly the six divisors in the price rule. These inequalities thus transfer all pure prices as well. The grouped upper bounds for unlisted labels use only the caps and compatibility with parity and ternary digit. This proves transfer for the stated tests. Physical intersections, clipping arbitrary mixed prices, and cutting smaller domains after removing more classes require further checks.

## Where the savings come from

Two new transfers, using Pérez's numbering, suffice to exhibit the change.

| Template and target | Case | Pair at 36 and 72 | Template widths | Selected widths |
|---|---:|---|---|---|
| 26 to 27 | 423 | $(5,11)$ to $(5,23)$ | $(8,6,4)$ | $(8,8,2)$ |
| 52 to 54 | 407 | $(11,5)$ to $(11,29)$ | $(7,5,3)$ | $(7,7,1)$ |

In the indicated region the first row and the sum of the two shorter rows are unchanged. Moving columns from the shorter of the last two rows to the longer can only decrease the sum of their truncated lengths, because $t\mapsto\min(t,y)$ is concave. All other regions have identical widths after permutation. The pure maxima agree in the changed regions. The replay also makes use of $(7,5,3)$ to $(7,6,2)$ in serving the whole list.

## Certification of optimality

The [checker](transport.py) gives both bounds from the raw rows.

1. For the upper bound, `panel` gives 79 indices, starting at zero. For each target we exhibit a member, a permutation and a 144-bit mask of physical addresses. The code checks the ranks and pure prices on those actual subsets. The [witness file](transport.txt) gives the indices, target data, permutation and hexadecimal mask. A digit at position $i$ specifies the destination of template region $i$, with the parity of 10 first.
2. Use the very same 79 rows as challenges. For every candidate among all 176 rows count how many of the challenges it can serve by the relaxed rule. Given sorted available widths $q$, the possible sorted widths of a subset are exactly the decreasing triples $w$ with $w_j\le q_j$. Necessity follows by sorting, and sufficiency by selecting the required number in each sorted row. Test every such triple and all permutations inside each parity. Of the 176 candidates, 63 serve none and 113 serve just one. **No candidate serves two challenges.** Thus any collection requires at least 79 members, even under the relaxed rule.

This minimum does not constrain synthetic templates, mixtures of several templates or comparisons using additional arithmetic information.

## Reproduction

Use `cases.csv` from the expanded Note 25 in [the archive](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1) and the [pinned 176-row file](https://github.com/sergiopereez/erdos-273/blob/ed6ea538330d6f13715472b260fc74db45e1bc7d/updates/2026-12-27/profiles/targets176.txt). Both digests are checked. Run in this directory with Python 3.10 or later.

~~~sh
python3 -B transport.py "$NOTE25/cases.csv" "$UPDATE/profiles/targets176.txt" > local.txt
cmp transport.txt local.txt
~~~


## Independent checks

Template numbers 26 and 52 in [Pérez's numbering](https://github.com/sergiopereez/erdos-273/blob/ed6ea538330d6f13715472b260fc74db45e1bc7d/updates/2026-12-27/profiles/expected.txt) have zero-based target indices 41 and 100 here. The transfers with changed widths are $41\to44$ and $100\to103,141,151$. All 176 witnesses preserve the actual parity of 10. Consequently the minimum is still 79 if exchanges of parity are forbidden.

The [Hall audit](audit.py) checks transport between the eight rank atoms by subset inequalities and separately checks the matching between regions in each triple. The [grid audit](grid.py) reconstructs the free addresses using the two prime coordinates and finds the upper sets by testing all subsets of the eight atoms. Both read the physical masks and infer the 79 challenges from the witness file.

~~~sh
python3 -B audit.py "$NOTE25/cases.csv" "$UPDATE/profiles/targets176.txt" transport.txt
python3 -B grid.py "$NOTE25/cases.csv" "$UPDATE/profiles/targets176.txt" transport.txt
~~~

Compare [audit.txt](audit.txt) and [grid.txt](grid.txt). Both calculations are internal cross-checks.

## Four optional column removals and a limitation

There is a limited extension when at a given test we set aside some of 96, 192, 256, 768 in a region and remove their positions before compression. Use the same price on the other pure labels as on the original region. Work with 256 binary columns and 243 ternary rows. Each of the three original widths is now multiplied by 16 and repeated 27 times. The chosen labels all have ternary valuation at most one. Deduct from **every positive width** the sum $c$ of the corresponding costs $8,4,1,1$. This gives a selectable set, since the total possible deletion in each row is at most $c\le14$ and even a single original column gives 16 available columns. For a selected label that does not act in the region one can still discard those extra columns. When prices are set to zero locally we use only the selected remainder of that region.

For equal widths the two calculations are identical. In all four changed regions the largest width is unchanged, and the two other positive widths differ by transferring columns from the shorter to the longer. Subtracting $c$ preserves this relation. The top 27 rows are identical and the last 54 belong to the same ternary rank. Concavity of the truncated lengths therefore proves the same rank comparison at every refined threshold. This applies to the actual total losses before pricing. It allows just the uniform column deduction described here.

A direct extension to whole-row deletions can fail. For $41\to44$, reserve 486 and remove a single widest row on each side. Deleting the widest row gives a diagram selectable after any single row deletion, since sorting the remaining widths can only increase the list entrywise. Both guaranteed diagrams have $27\cdot288-128=7648$ points, so equality of size leaves no slack for further trimming. The upper set of ternary rank at least two contains $26\cdot128+96=3424$ points in the template but $27\cdot128=3456$ on the target side. This violates the required inequality. It does not settle what a stronger comparison could do with 486.
