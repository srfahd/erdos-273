# Private residues of pure classes in the distinct case

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

The [direct exclusion of this branch](../finishDistinctV/README.md) is independent of this calculation. We retain this comparison to document the method.

## Conditional theorem

Assume [the hypotheses for distinct digits in `111`](../quarterDistinctV/README.md#conditional-theorem) and suppose 270 lies in $R_1$. Thus 88 lies in quarter 3. No hypothesis about the sizes of witness sets is needed. A private residue of a class modulo $P$ here means a residue modulo $P$ containing at least one integer covered by that class alone.

Let $P=10368$ and

```math
D=\lbrace 432,576,1152,1296\rbrace,\qquad J=D\cup\lbrace 2592,3456,10368\rbrace.
```

* Each member of $D$ occurs in a small region, corresponding to an even residue in original coordinates. In increasing order they have at least **21, 15, 6 and 5 private residues** modulo $P$.
* The classes at 432 and 576 are disjoint, hence differ modulo 144. They and at least one of the classes at 1152 and 1296 form a pairwise disjoint triple.
* The small-region classes in $J$ have **at least 60 distinct private residues** modulo $P$ between them. At least one of the last three moduli occurs in a small region.
* For [the sets of mixed moduli](../massV/README.md#conditional-theorem), at least **344 of the 506** members of $U$ occur, including at least **15 of the 17** in $S$. At least ten of the 27 listed pure moduli remaining after the `555T` deletions occur.

## One comparison for each ninth type

Use [the comparison with 462](../meetDistinctV/README.md) with 112 on eighth 0 and no finer location for 336 than its half and region. As there, 126 is on third zero and 270 is on ninth zero or one in region 1, cases B and C respectively. Use the weights of `B-9-3-180` in both comparisons, **leaving 180 unrestricted**. For this purpose the [verifier](check.py) uses a dummy target 0, checking all permitted addresses against [the previous comparison](../quarterDistinctV/check.py). The positions, mixed strips and physical counts do not depend on the target. No conclusion that excluded a target position is needed here.

Use [the simultaneous charge bound](../massV/README.md#one-inequality-per-geometry-and-orientation). With total regional weight $W$, floor the weighted demand less all maximum charges in units of $10^{-15}W$, obtaining $b$. The larger deficit $-b$ in the [fast replay](fast.txt) is $`71\,870\,224\,295`$. Every saving in these units is rounded down. The sum of valid simultaneous savings cannot exceed $-b$.

Set aside the following members of $U$, already present by the hypotheses and the [preceding placements](../batchDistinctV/README.md#conditional-theorem) with their prerequisites.

```math
112,126,150,198,210,240,250,270,280,330,336,378,396,420,462,600.
```

For each remaining member of $U$ the mixed comparison uses no compulsory support, event or rectangle of that label. In the union comparison in region 1 the marks 70 and 210 stay fixed while the remaining labels telescope. As in the simultaneous bound, an absence saves the full maximum charge, and a parity restriction saves the difference between the maximum and the restricted maximum. For the 27 listed pure moduli this is immediate from the separate charges. Summing the smallest costs of absences in each set proves the three count assertions. The `forced` line gives 36 further compulsory classes, including 768 and 2592. Each has a private point since deleting it otherwise preserves the hypotheses. Testing the large parity excludes it for every member of $D$.

## Paying only for exposed residues

For $z=3,5$ let $W_z$ be the sum of weights of tests in small region $z$, including the [weighted test in region 3](../fifth180V/weighted3.md), and put $L=\min(W_3,W_5)$. Every $m\in J$ is divisible by 6. If it lies in region $z$, the charge at its address in these tests is at least $W_z/m$. The verifier checks the individual upper prices against $1/m$ before weighting. Each test has pointwise weight at most one, with masses relative to the full period.

Choose any subset $A$ of the members of $J$ in the small regions. For any common multiple $N$ of the moduli in $A$, remove those classes and let $E$ be the residues modulo $N$ containing a point uncovered by all other classes. All of $E$ lies in the union of the removed classes projected modulo $N$. Conversely, each such residue is entirely covered by the removed classes because their moduli divide $N$. Thus the remaining classes together with just the residues in $E$ still cover everything. In the [basic loss inequality](../rederive339/README.md#2-a-test-and-its-loss-inequality), the pure term for this group may be bounded by the mass of $E$. There is no need to introduce new labels in any order. The subprobability on every fibre is at most one, and the same mixed, tail and high bounds apply unchanged.

Writing $E_z$ for the part in region $z$ and $A_z$ for the moduli there, the new charge is at most $\sum_z W_z |E_z|/N$. Since $|E_z|\le\sum_{m\in A_z}N/m$, the saving in the normalized units is at least

```math
\left\lfloor \frac{10^{15} L}{NW}\right\rfloor
\left(\sum_{m\in A}\frac Nm-|E|\right).
```

This saving can be added to restrictions and absences outside $A$. For $N=P$ the factor is $`19\,703\,675\,682`$, so the parenthesis is at most three. With singleton $A$ this proves the private residue counts for $D$.

For a pair of intersecting classes in $D$, take $N$ equal to their least common multiple. There is at least one duplicated residue. Any such period at most 2592 exceeds the budget in cost per residue, excluding intersections for $(432,576),(432,1296),(576,1152)$. If both $(432,1152)$ and $(576,1296)$ intersect, take $A=D$ and $N=P$. The two intersections are disjoint since 432 and 576 are disjoint. They duplicate $P/3456+P/5184=5$ residues, again impossible. This proves the triple assertion. Also, if 432 or 576 is in region 3, it must be in the column family $7\bmod 8$ in transformed coordinates. Otherwise the weighted test has weight at most one half throughout that class, costing at least its weight divided by $2\cdot576$ before normalization. The `column family margin` is positive.

Finally take $A$ to be all members of $J$ in the small regions. The verifier splits on the three bits for 2592, 3456 and 10368 in that order. A zero bit saves at least the maximum charge less the maximum on the large parity, even for an absence or a placement in a progression already fully covered by the frame. Let $K$ be the remaining budget divided by the cost per residue and rounded down. With $T=\sum_{m\in A}P/m$, we have $|E|\ge T-K$. At most $K$ members of $E$ are covered by two or more classes in $A$ since each consumes an extra incidence. Every other member contains a private point of its unique class. The all-zero pattern is impossible. The other seven give $T-2K\ge60$ in both comparisons.

## Reproduction

Use [the same external files and evaluators](../massV/README.md#reproduction) with assertions enabled. Both [fast](fast.txt) and [signed](signed.txt) arithmetic give the stated bounds.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
