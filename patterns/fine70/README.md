# The remaining placements of 70 in orientation `1010Y`

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. Use the [six destinations](../opposite/locations.md#conditional-theorem) in the order 108, 162, 486, 96, 192, 256. **Orientation `1010Y` is impossible in `353T` for `ELL`, `ELS`, `ESL`, `ESS` and in `313T` for `ESL`, `ESS`.** The three letters specify the [address of 112](../t355/aligned/README.md) and the parities of 352 and 448, in that order. The letter E puts the address of 112 at zero after normalization. The letters L and S refer to the large and small parities. For a missing 352 or 448 use either parity as its nominal destination. A missing 112 may be assigned the small parity in the preceding split, so E uses an actual 112. Equivalently, one can insert an absent class at its assigned address before the comparison.

Use the [transformed coordinates](../digit210/README.md#locations) with large regions $R_0,R_1$ containing 30 and 42 respectively. Write $x=2q$ on the large parity. In this orientation 28 occupies even $q$, 40 occupies $q\equiv1\pmod4$, and 100 occupies odd $q$. The labels 30 and 150 are active throughout $R_0$, and 60 is active there for even $q$. The label 270 is present in $R_0$ on one ninth $Y$ of its ternary rows. The label 198 is in $R_1$. The normalization at 112 preserves the even half as a set, which suffices for 60 in this orientation. Both geometries retain all 81 rows in $R_0$.

By the [digit restrictions](../full331/README.md), 70 and 210 have the same digit $G$ modulo 5. The digits of 10, 30 and 40 are pairwise distinct and differ from $G$. For the tests below keep all the high and pure bounds of that comparison with [112 aligned](../t355/aligned/README.md). The only changes are in region 0.

## Two tests for overlap

Restrict attention to $Y$. Two physical cells have the following compulsory singleton labels at 5. A repeated digit or any overlap counts with multiplicity in the nominal sum.

| Cell | Binary condition | Length $1/5$ | Length $1/25$ | Length $1/125$ | Nominal sum |
| --- | --- | --- | --- | --- | --- |
| H0 | $q$ even | 10, 30, 60, 270 | 150 | 250 | $106/125$ |
| H1 | $q\equiv1\pmod4$ | 10, 30, 40, 270 | 100, 150 | 250 | $111/125$ |

In each case suppose that the nominal sum exceeds the length of the union by at least $1/25$. We use the [truncated overlap estimate](../t355/joint.md#recovering-the-overlap-at-5) with saving $u=1/25$. In detail, at each point of the cell let $a$ be the full singleton sum, $\delta=\delta_5\le4/5$ and $\gamma=(1-\delta)^{-1}$. The available capacity on the complement of the forbidden union is at least $\gamma(1-a+u)_+$. This mass is at most $\gamma/5$, since $a-u\ge4/5$. We can use it with loss at most $\gamma(a-\delta)-\gamma u$. No spare capacity adjustment is needed there, and the extra 7 discount off $G$ has zero bonus there. Thus the original rank bounds for the mixed, high and pure costs still apply. The saving comes off the physical loss before compression.

In H0 use this saving only in the test on the even half. In H1 use it in the test on the odd half and the test on quarter 1. The areas in the full space are $1/(12\cdot9)$ for H0 and $1/(24\cdot9)$ for H1. Per unit of test weight and with $i=1000\delta$, the increase in demand is therefore $80/(24\cdot9(1000-i))$ or $40/(24\cdot9(1000-i))$ respectively. Both comparisons give positive margins in all six cases.

Consequently, in each cell the four whole digits are distinct, since a repetition wastes at least $1/5$. Every class of length $1/25$ lies in the one remaining digit, since intersection with a whole digit wastes $1/25$. Moreover 100 and 150 are distinct modulo 25, since equality would also waste $1/25$ in H1. The digit of 150 is common to both cells, so 40 and 60 agree modulo 5. In H1 the five digits of 10, 30, 40, 270 and 150 exhaust the possibilities. Since $G$ differs from the first three, **either $G$ is the digit of 270 or it is the common digit of 100 and 150**. These last two alternatives are disjoint.

The [independent partition check](partition.py) counts overlap in units of $1/25$ before adding 250. Normalize 10, 30 and $G$ to 0, 1 and 2. The [12,500 choices](partition.txt) allow all compatible digits of 40, 60 and 270 and both residues of 100 and 150 modulo 25. There are 11,500 with a collision in H0 and another 920 with a collision in H1. The 80 remaining choices split equally between the two alternatives for $G$. Ignoring 250 here can only decrease the estimated overlap.

## When 270 has digit G

Every point of 70 in $Y$ is covered by 270. Omit 70 there when estimating the mixed loss in region 0. On this ninth the singleton measure already has zero mass on $G$, so all bounds on that measure and all uses of 70 at 7 for the high and pure bounds remain valid.

After this omission, in each whole, half or quarter test in $R_0$, 70 is active on its full binary width and on 72 of 81 ternary rows. Compress the mixed loss first along the binary direction and then along the ternary direction by the [initial interval inequality](../rederive339/README.md#compression-and-one-hand-calculation). For the second step at every binary position the length bound for 70 is exactly 72 rows. Every other label uses its ordinary length bound. In the first 27 compressed rows 70 is present. The outer strip of 54 rows has ternary rank one throughout, so all other compressed indicators are constant there at each binary position. Of those rows 45 have 70 present and 9 have it absent. The [sorted rank-zero discount](../loss0100/README.md#sorting-the-discount) multiplies a charge built only from labels prime to 5 and is unaffected by 70. Its dependence on the marked ninth therefore does not change this average. This shows that the contribution for each prefix is a mixture of two ordinary computations. Give weight $5/6$ to the original kernel and $1/6$ to the kernel with the ternary depth of 70 changed from zero to two. The latter kernel makes it active on just the first 27 rows. This change only represents a bound on lengths for the compressed loss. The actual destination and binary address of 70 stay fixed.

## When 100 and 150 have digit G

Use this refinement only on region 0 tests with $\delta_5\le448/1000$. Otherwise keep the original bounds. At each point of these tests the physical list of singleton restrictions includes 10, 30, 150 and 250, with nominal sum $448/1000$. Hence the [spare capacity rule](../rederive339/README.md#singleton-loss-and-spare-capacity) requires no target suppression for that list.

The singleton measure at 5 is supported off 150, and also off 100 if the test lies in the odd half of $q$. The two forbidden cylinders in $G$ are disjoint modulo 25. Set $k=2$ for a test contained in that odd half and $k=1$ otherwise, including whole-region tests. By the density bound, the event of 70 on this axis has mass at most
```math
  \gamma\left(\frac15-\frac{k}{25}\right)
   =\left(1-\frac{k}{4}\right)\frac{\gamma}{5}
      +\frac{k}{4}\frac{\gamma}{25}.
```
Apply the initial interval inequality to the pair loss, shortening this event only. All other events of positive depth at 5 have length at most $\gamma/25$ or use the full $\gamma/5$ bound, because the spare capacity parameter is zero. Thus their indicators are constant on the open interval between the two displayed endpoints. The pair integral with the shortened event equals the mixture with weights $1-k/4$ and $k/4$ obtained by assigning 70 depth one and two at 5 respectively. At either endpoint the label still contributes the same individual length at 7 when active. Only in the original kernel is it eligible for the spare capacity rule. Both endpoints leave the rank-zero correction unchanged.

This inequality was established for the **full physical list** before any compression at 2 or 3. To bound it by certificate prices, each endpoint uses its own ordinary [supermodular loss](../rederive339/README.md#singleton-loss-and-spare-capacity), including its own rule for spare capacity on shorter lists. At the second endpoint 70 has depth two at 5 and therefore is excluded from the count of targets of exact product $5\cdot7$. Each endpoint admits the original binary and ternary compression and telescoping along the stored order. Taking their weighted mean gives the claimed prices. No lower bound on singleton lengths is assumed for an arbitrary prefix. The high and pure bounds continue to use 70 as a requirement at 7 on the true digit $G$.

## Exact verification

The [verifier](replay.py) checks exactly six filenames per comparison. For H0 and H1 the only change in the [common calculation](../join210/check.py) is the corresponding addition to demand. For G270 and G150 it combines mixed prices rounded up in each kernel and rounds the weighted mean up again. Both kernels use the same order. No refined comparison uses a saving from either overlap test. The tests in the other three regions remain unchanged.

The [replay](replay.txt) covers 24 certificates, 2,661 tests including 1,031 double events, 90 distinct virtual price calculations and 195 sets of widths. The minimum normalized lower bound, multiplied by $10^{15}$ and rounded down, is **5,056,824,166** in H1 for `353T-1010Y-ESS`. This excludes every branch of the stated six cases.

Use the [two external paths](../choice389/README.md#replay) and run in this directory.

```sh
python3 -Bu partition.py
python3 -Bu replay.py "$NOTE25" "$UPDATE"
```

Append `--fast --paired` to use the [integer accelerators](../digit210/README.md#exact-checks). Append `--cross` together with those two flags to compare every virtual price against the Python calculation, including each individual increment in the order.

The independent checks [at 270](direct.py) and [at 150](direct150.py) implement the shorter supports directly. For 270 use 45 of the 54 outer rows. For 150 change only the interpolated target count at rank one. Both compare the resulting prices with the mixture, allowing at most one unit at scale $10^{16}$ for rounding the endpoints separately. The [first check](direct.txt) covers 80 requests and the [second](direct150.txt) covers ten.

~~~sh
python3 -Bu direct.py --fast
python3 -Bu direct150.py --fast
~~~

For [the later W comparisons](../extend355/vertical.md) the script takes the option `--vertical` and uses only H0, G270 and G150, with the shorter argument given there.
