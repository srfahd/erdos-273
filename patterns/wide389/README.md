# A private point at 36 throughout case 389

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [combined high comparison](../high389/README.md), the [preceding parity theorem](../trim108/README.md), the [quarter comparison](../quarter389/README.md) and their external estimates of Sergio Pérez. Consider a finite covering of the integers by single residue classes at distinct moduli $m=p-1$, with $p\ge5$ prime. Take case 389,

```math
 (a_4,a_6,a_{12},a_{16},a_{18})=(0,1,2,2,0),\qquad a_{10}\equiv1\pmod2 .
```

**The class at 36 must be present and have a private point, for every choice or absence of 72.** In standard representatives its residue must be 3 or 5 modulo 6 or one of $6,10,22,30,34$. Together with the quarter comparison this excludes 1,500 pairs $(a_{36},a_{72})$ out of 2,592 in this frame.

## Reduction to two grids

Write $a=a_{36}$, $b=a_{72}$, inserting zero if a class is missing. Consider the 19 values of $a$ outside the asserted list. Each is 1 modulo 6 or even. Each of the corresponding classes is contained in the union of the initial classes at 4, 6, 12 and 18. Indeed the odd values are 1 modulo 6. Among even values, discard multiples of 4 and values 2 modulo 12. What remains is 6 or 10 modulo 12. The 10 cases are in the asserted list, and among 6, 18 and 30 only 18 needs to be discarded. It is 0 modulo 18.

For these 19 values the [parity theorem](../trim108/README.md) forces 28 and 40 both to have odd residues. When $b$ is even or 1 modulo 6 and differs from 6 and 30, the [quarter comparison](../quarter389/README.md#conditional-theorem) already gives a contradiction. It remains to handle 38 pairs with $b=6,30$ and 456 pairs with $b$ congruent to 3 or 5 modulo 6.

Delete the seven classes at 4, 6, 12, 16, 18, 36 and 72. Translate by one and interchange ternary digits 0 and 1 on the transformed odd parity. Write $z=3(x\bmod2)+(x\bmod3)$. The following representatives suffice, with point counts on the grid modulo 144.

| Representative | 0 | 1 | 2 | 3 | 4 | 5 | Pairs |
|---|---:|---:|---:|---:|---:|---:|---:|
| (0,6) | 24 | 24 | 0 | 4 | 0 | 9 | 38 |
| (0,3) | 24 | 22 | 0 | 6 | 0 | 9 | 456 |

For $b=30$ exchange 3 and 6 modulo 9 on the transformed odd parity while keeping binary columns fixed. This maps the remaining grid onto the one for $b=6$. For $b$ originally 3 or 5 modulo 6 work on the transformed even parity only. Exchange the two large regions if needed to put the deleted pair of points in region 1. Translate the second ternary digit to put it at 4 modulo 9, and translate the binary coordinate by $3-b$ to put it at 4 modulo 8. This gives the deleted pair for $b=3$. Region 2 stays empty. The [finite check](check.py) verifies equality of the resulting grids. Each relabeling extends to the integers by acting on prime-power digits, preserving the higher digits and all other prime coordinates. These maps preserve the partitions modulo every even modulus and so are valid simultaneously for all the remaining classes.

## Whole-region comparisons

Follow [the weighted derivation](../rederive339/README.md) and [the seven placement codes](../force389/README.md#proof-at-1034). The classes at 10, 28 and 40 have transformed even parity. In order, specify the destinations of 30, 42, 22, 60, 66, 70, 88. For multiples of 3 allow $0,1,3,5$. For other labels use 0 and 3 for the even and odd transformed parities. A missing label or a label missing the selected grid can be given any nominal code since its true contribution is zero. At $(0,6)$ exchange regions 0 and 1 on the entire transformed even parity to omit code 1 at 30. At $(0,3)$ both codes must be kept.

Each prefix specifies only the listed destinations up to its length. Every subsequent placement is free. A label with a fixed region pays the sum of its weighted prices on that region, and a label with a fixed parity pays on both its live regions. For a free label maximize over all permitted choices after taking the sums. Use individual pure maxima on the actual grid. No further removal or assignment discount is used. Each `p` record is one whole-region demand with three caps and an order of the mixed labels. Each `H` record uses one of the high shape inequalities. Apply the common and specific elimination with the combined cell allowances, using the same schedule and error allocation throughout each comparison.

For a cover the weighted demand minus the total upper price must be nonpositive. Divide this difference by the sum of test weights. Both implementations give positive lower bounds. The table shows the smaller of the two minima multiplied by $10^{15}$ and rounded down.

| Pair | Tuples after symmetry | Leaves | Region tests | Shape terms | Least scaled margin |
|---|---:|---:|---:|---:|---:|
| (0,6) | 1,536 | 15 | 868 | 1,901 | 3,682,552,289 |
| (0,3) | 2,048 | 4 | 290 | 515 | 42,735,208,655 |

The checkers verify that each tuple has exactly one applicable prefix. The [first calculation](replay.txt) rounds demand down, prices for the remainder up at scale $10^{16}$ and coefficients for the high charges up at scale $10^{14}$. The [second calculation](confirm.txt) uses rational arithmetic there. This can change the last displayed units. For instance the two lower bounds for prefix `0100100` differ by one unit at scale $10^{15}$.

This excludes all 19 redundant residues for every $b$. If 36 had no private point, one could delete it and add the redundant class 0 modulo 36, a contradiction. The new $38+456$ pairs are disjoint from the earlier 1,006. None is another row of the [176-target list](https://github.com/sergiopereez/erdos-273/blob/ed6ea538330d6f13715472b260fc74db45e1bc7d/updates/2026-12-27/profiles/targets176.txt). In particular $(10,6)$ is outside this conclusion.

## Replay

Set `NOTE25` and `UPDATE` following [the setup](../choice389/README.md#replay). In this directory run

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" --fast
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 5
~~~

The integer accelerator for `--fast` is optional. The last argument of `confirm.py` is a worker count. The two compressed JSON dictionaries map prefixes to weighted records. With [the search dependencies](../priorities/README.md#replay) the following optional commands generate numerical proposals in a new directory.

~~~sh
python3 -Bu search.py "$NOTE25" "$UPDATE" /tmp/wide389 6
python3 -Bu search.py "$NOTE25" "$UPDATE" /tmp/wide389 3
~~~
