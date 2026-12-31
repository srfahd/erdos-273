# Restoring two reservations at once when 112 is even

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the theorem for even 112](../even112DV/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, the class at 150 lies in the progression of 30 and the class at 210 in the progression of 42. The class at 112 has even residue. Use the [transformed grid](../gridDV/README.md#the-small-parity). Its cells are residues modulo $P=256\cdot243=62208$. A private cell of a class contains an integer covered by that class alone.

**The quarter of 88 differs from the quarter of 40. Twelve moduli together have at least 1,470 distinct private cells on the small parity.**

* In region 3, 96 and 192 occupy twelve disjoint columns, all congruent to 11 modulo 16. They have at least 599 private cells there. The column of 256, if present, avoids these twelve. The surviving width $d$ on the narrow rows is 3 or 4.
* In region 5, 108 and 162 occupy twelve disjoint rows. They have at least 505 private cells there.
* At least five members of $J=\lbrace432,576,1152,1296,2592,3456,3888,10368\rbrace$ occur on the small parity. They include 432, 576 and 1152, and also 1296 except possibly in tag `0DL9`. The members of $J$ have at least 366 private cells on the small parity.

## Three comparisons

Use the [twelve original tags for even 112](../even112DV/README.md#reductions) after the even-quarter symmetry. The first character is the transformed quarter of 88. The second gives the case of 270 and `L9` indicates a large 250 and small 112. Use the [six required placements](../even112DV/README.md#six-simultaneous-requirements). Thus 240 and 280 are on the large parity, 420 has transformed address 0, 4 or 10 modulo 12, 336 has address 4 modulo 12, and 198, 330, 378 and 462 have address 4 modulo 6.

Keep the [individual counts, singleton credits and clipped prices](../small280V/README.md) with the contribution of 250. Leave 378 unmarked. In region 1 add the [mark at 330](../even112DV/README.md#six-simultaneous-requirements) and [the rectangle of 462](../markRightFV/README.md#the-rectangle-of-462) for high and pure terms. Here $g=2$, $n=0$, $T=W_1$ with no lift reduction, $b\le4$ and $2v_7\le1$. The physical length at 5 is at most 648 thousandths. No other changes are made to the marks or mixed prices.

Use the [ordinary domains and exception rule](../narrowDV/README.md#three-comparisons) with the following widths. Recompute the demand, ordinary mixed histogram, pure costs and refined high profile. The [weighted region 3 comparison](../fifth180V/weighted3.md) uses its original domain throughout. Each ordinary domain is chosen once for all its caps and orders.

| Stage | Ordinary region 3 | Region 5 | Lists |
|---|---|---|---|
| S | $27\times35+27\times3$ | $41\times47$ | Nine, sharing B and C |
| W | $27\times47+27\times15$ | $41\times47$ | Four, indexed by quarter and region of 270 |
| M | $27\times35+27\times3$ | $53\times47$ | Four, indexed as in W |

The four S comparisons in quarter 1 have positive margins, excluding this quarter. For both remaining quarters the [calculation](signed.txt) gives the following lower bounds on exceptions. For each stage W or M the domain of the enlarged test avoids the unchanged reservations in that region. When the two restored classes are omitted, let $k$ count the cells of this domain containing an integer that loses coverage. Each costs at most $1/P$ in that test, since its fibre has subprobability mass at most one. If $B$ is the sum of the base and credit floors at scale $10^{15}$, $w$ the weight of the enlarged test and $W$ the total weight of the regional tests, then

```math
k\ge\left\lceil\frac{B P W}{10^{15}w}\right\rceil.
```

## Forced disjointness and private cells

In W restore 96 and 192, keeping the deletion of 256. At least 47 columns on the broad rows and 15 on the narrow rows remain available. **Every such choice** requires at least 599 exceptions. A column congruent to 11 modulo 16 meets at most 54 rows. Every other column meets at most 27. Each of 96 and 192 has all its columns in a single residue modulo 16. If either class were missing or outside this family of 11, their union could meet at most $8\cdot54+4\cdot27=540$ cells. If they shared a column then the binary class modulo 64 would be contained in the one modulo 32, leaving at most $8\cdot54$ cells. Hence there are twelve distinct columns in the required family. If 256 occupied one of them the selected domain could contain at most $11\cdot54=594$ relevant cells. Thus $3\le d\le4$.

In the tag `3FL9`, W requires 638 exceptions. If $d=4$, one may select 15 columns on the narrow rows by omitting one of the twelve restored columns, leaving at most $27\cdot(12+11)=621$ cells. Thus $d=3$ in this tag.

In M restore 108 and 162, still avoiding the row of 486 and the column of 256. Take 53 rows of 47 columns. All columns of the original small grid agree modulo 4. Thus 108 meets at most nine rows determined modulo 27, and 162 at most three determined modulo 81. If one class misses the grid or their occupied rows overlap, the union has at most nine rows, since an intersecting class modulo 81 is contained in the class modulo 27. This allows at most $9\cdot47=423$ exceptions, contradicting the lower bound of 505.

For either restored pair the two classes meeting the grid have now been shown disjoint there. Consequently every exception is a private cell of one class in the original covering.

## Accounting for the other eight pure classes

Use S with its original domains. Let $W_z$ denote the weight of the tests in small region $z$, including the weighted test, and put $L=\min(W_3,W_5)$. Measure savings in units of $L/P$ before normalizing by $W$. Their total cannot exceed

```math
D=\frac{-BWP}{10^{15}L}<26.
```

Each $m\in J$ divides $P$ and has address modulus 144. Let $f_m(r)$ be its cumulative price at address $r$ in the verifier's units of $10^{-16}$. The verifier checks $f_m(r)\ge 10^{16} W_z/m$ for every address in small region $z$. A placement outside both small regions, including an absence, saves at least

```math
s_m=\frac{P}{10^{16} L}
\left(\max_r f_m(r)-\max_{r\bmod 6\notin\lbrace3,5\rbrace} f_m(r)\right).
```

For the set $A$ of members placed in either small region, remove their classes and pay only for cells exposed by the removal. In region $z$ an exposed cell costs at most $W_z/P$. As in [the pure incidence argument](../narrowDV/pure.md#paying-once-per-exposed-cell), a class of $A$ in region $z$ has $P/m$ full cells there. With $I=\sum_{m\in A} P/m$, the difference between $I$ and the number of exposed cells is at most

```math
K=\left\lfloor D-\sum_{m\in J\setminus A} s_m\right\rfloor.
```

At most $K$ exposed cells have multiple incidences. Each singly incident exposed cell is private. Hence $I-2K$ is a lower bound. The verifier tries all 256 sets $A$ per tag, discarding negative budgets. This gives the stated minima and compulsory members. Private cells in these three counts are distinct since all twelve moduli divide $P$.

For example, the small classes at 432 and 576 must be disjoint, as must those at 576 and 1152. Otherwise at least $P/\operatorname{lcm}(432,576)=36$ or $P/\operatorname{lcm}(576,1152)=54$ duplicate incidences would be lost. Likewise 576 and 1152 must both avoid 256 if present. An intersection would make at least 27 cells unexposed. The class of 432, if in region 3, has transformed residue 7 modulo 8. Indeed in family 11 modulo 16 it would lose at least twelve columns on each of its nine rows to 96 and 192, and all other families except 7 and 15 miss the original grid.

## Individual consequences

In the W domain the other class in the restored pair accounts for at most $4\cdot54$ or $8\cdot54$ exceptions. Subtracting these numbers from 599 gives at least 383 private cells of 96 and 167 of 192. In the M domain subtract $3\cdot47$ or $9\cdot47$ from 505 to obtain at least 364 for 108 and 82 for 162.

For each of 432, 576 and 1152, remove just that one class while keeping the maximum prices for all other members of $J$. Every exposed cell is now private to that class. The same S bound loses at most 25 of the $P/m$ cells. Thus the respective individual lower bounds are 119, 83 and 29. These individual bounds need not add up to the stronger joint bound.

## Verification

The [verifier](check.py) uses [17 lists](weights.gz) in 28 comparisons with 3,357 tests. The [fast](fast.txt) and [signed](signed.txt) minima agree. The [audit](audit.py) checks [881,216 projected addresses and 74,196 physical cells](audit.txt) with multiplicity, the pure charges and the high profiles. The [direct integration](review.py) checks the [clipped prices](review.txt).

Use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
