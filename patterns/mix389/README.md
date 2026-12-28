# Five reserved classes and a half test at (10,34)

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional statement

Use the frame and external estimates of [odd389](../odd389/README.md), including the early table, the ordinary ridge-four table with localized error, and the [comparison with shared half charges](../rederive339/README.md). In particular we assume a finite cover by distinct moduli $m=p-1$, with $p\ge5$ prime, and

```math
 (a_4,a_6,a_{12},a_{16},a_{18})=(0,1,2,2,0),\qquad a_{10}\equiv1\pmod2.
```

Write $(a,b)=(a_{36},a_{72})$ in standard ranges, inserting zero if missing. The first pair considered here is $(10,34)$. More generally suppose the following three conditions hold.

* Each of $a,b$ is either even or 1 modulo 6.
* $`a\notin\{6,30\}`$ and $`b\notin\{6,30,42,66\}`$.
* If $a\equiv10\pmod{12}$ and $b\equiv22\pmod{24}$, then $a\equiv b\pmod9$.

These conditions define 962 pairs. For either ordering $(R,S)$ of the residues 3 and 5 modulo 6, **no such cover can meet all the following placement conditions**. A condition on a missing label is vacuous.

| Moduli | Required placement |
|---|---|
| 22, 70, 88 | odd |
| 30, 60 | $R$ modulo 6 |
| 42, 66 | $S$ modulo 6 |
| 96, 192, 768 | 4 modulo 6 |
| 108 | 0 modulo 6 |
| 256 | even |

There is no assumption on 100 or 112. For these pairs [the previous comparison](../class28/README.md) already forces 28 and 40 both present and odd. The result excludes a family of assignments within each pair. The pair $(10,34)$ itself remains open.

## Widths after five removals

Translate by one and relabel as in [choice389](../choice389/README.md). Use region $z=3(x\bmod2)+x\bmod3$ after the transformation. Original even residues 0 and 4 modulo 6 go to 3 and 5 respectively. Choose the order of the two full regions of the original odd parity so that $R$ goes to 0 and $S$ to 1. Apply a common permutation of the second binary digit on all transformed even integers, including those in the empty region, so that 28 has residue 0 modulo 4. Every allowed modulus is even, so these digit permutations preserve congruences having any allowed modulus. In particular all five reserved classes in the last three rows of the table lie on the other parity, and their assignments are preserved.

Remove 4, 6, 12, 16, 18, 36 and 72. At $(10,34)$ count free columns modulo 16 in each row modulo 9. Regions 0 and 1 each have three rows of width 8. In region 3 there are two rows of width 3. In region 5 there are rows of widths 3 and 2. Regions 2 and 4 are empty. Now increase the resolution to 256 columns and 27 rows, of total area 6912. Each earlier row gives three rows with 16 times the original width.

* In region 3, 108 can hit only one of the six rows since 27 divides 108. Discard such a row, or any of the six if it misses them all. Class 256 removes at most one column per remaining row. Retain exactly five rows of width 47.
* In region 5 the classes at 96, 192, 768 and 256 remove at most $8+4+1+1=14$ columns per row. Retain three rows of width 34 and three of width 18.
* In regions 0 and 1 keep nine rows of width 128 each. For half tests choose one of the two residues modulo 4 within the region. There are nine rows of width 64 in each half.

This leaves masses $1152,1152,235,156$ divided by 6912 in regions 0, 1, 3 and 5. All selected points must still be covered by the other classes. The five removed classes are charged nowhere. For every remaining pure label we use the maximum on the earlier domain, **before** the five removals, using the corresponding half for a half test. This upper estimate needs no knowledge of the selected columns. The checker uses a representative of the stated widths only for the mixed ranks, high profiles and demand. In particular it never uses pure prices from a fictitious placement of the selected columns. The high profile takes the maximum of the refined fractions for every coarse rank cell.

## Half comparisons

In transformed coordinates 10, 22, 28, 40, 70 and 88 have parity 0, 30 and 60 are in region 0, and 42 and 66 are in region 1. The [nine certificates](cert.json.gz) use prefixes of the decisions at 40, 60, 88, 100 and 112. Codes 0 and 1 for a listed decision denote the two transformed halves with residues 0 and 2 modulo 4. Code 3, available at 100 and 112, means the other parity with either half allowed. The 72 complete assignments each have exactly one prefix. All missing labels can be charged at an allowed destination, since zero is at most that charge.

The [integer and rational verifier](check.py) uses the [half calculation](../halves339/README.md#combining-the-tests) with updated domains and cell rates. The nine contradictions use 722 tests, 999 shape terms and 623 half differences. No assignment discounts are used. The minimum normalized margin, rounded down after multiplication by $10^{15}$, is 197979295. The [second calculation](confirm.py) works on the original positions. It prices the same 517 mixed labels, 28 remaining pure labels and 16 tail groups. It enumerates compatible placements modulo $\gcd(m,12)$ to enforce one half per class when $4\mid m$. Its minimum is 197979308. It eliminates the two nonnegative half increments directly using their fixed sum, where the first verifier uses the weaker bound by the whole charge on any leftover positive coefficient. This accounts for the slightly different margins.

## Transfer

The [finite check](lift.py) takes the same four physical regions on all $36\cdot72$ pairs. It requires the two original odd regions to agree in full. In each original even region it chooses a subset with the same three widths as the template in some order, and with no larger multiplicities modulo $\gcd(m,144)$ for every pure label left after removing 96 and 108. This also suffices when 192, 256 and 768 are reserved. These checks are made before the five removals. Their column and row bounds hold on any such subset, since they bound the number of possible hits in each row even when some hits coincide. Neither of the two modified regions is ever split in half. The transfer therefore preserves the estimates, the region assignments and the common half choices, for exactly the 962 pairs stated above.

## Replay and limitation

Set NOTE25 and UPDATE as in [the earlier replay](../choice389/README.md#replay). From this directory run

~~~sh
python3 -B lift.py
python3 -Bu check.py "$NOTE25" "$UPDATE" --fast
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 6
~~~

Compare [lift.txt](lift.txt), [replay.txt](replay.txt) and [confirm.txt](confirm.txt). Omit `--fast` to use the Python pricing backend.

The [optional generation](search.py) uses the [priorities dependencies](../priorities/README.md#replay). The first run split at 40, 60 and 88. The prefix 110 needed fresh tests on 100 and 112. In a separate [probe](probe.txt) we kept the assumptions on 96 and 108 but left 192, 256 and 768 free. All four last branches with the opposite half at 40 had negative floating objectives at the stopping point. This does not show that they are feasible. New proposals require exact replay.

~~~sh
python3 -Bu search.py "$NOTE25" "$UPDATE" /tmp/new-mix389.gz full
python3 -Bu search.py "$NOTE25" "$UPDATE" /tmp/probe-mix389.gz probe
~~~
