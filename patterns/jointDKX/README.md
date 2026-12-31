# Distinct private cells after deleting eight pure classes and two mixed classes

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates of the joint placement theorem](../batchDKX/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression of 30 and 210 in the progression of 42. Suppose 270 has even residue. Use the transformed coordinates of the [free grid](../gridDV/README.md#the-small-parity). Put

```math
P=256\cdot243,\qquad J=\lbrace432,576,1152,1296,2592,3456,3888,10368\rbrace .
```

A private cell of a class contains an integer of that class belonging to no other class in the full covering. Count cells modulo $P$ on the small parity only.

**The sixteen labels in $J$ and $\lbrace96,108,162,192,256,270,486,1008\rbrace$ have at least 2,277 distinct private cells.**

* At least six members of $J$ occur on the small parity. They have at least 396 private cells.
* The classes at 1008 and 270 have at least 333 and 347 private cells respectively. With 1008 included the bound for $J$ rises to 751. With both included it rises to 1,037.
* Any two small members $m,n$ of $J$ such that $P/\operatorname{lcm}(m,n)\ge12$ are disjoint. In region 3 each of 432, 576, 1008, 1152, 1296 and 2592 must have residue 7 modulo 8.

The joint count accounts for cells private to both mixed labels at different integers.

## The prices on the small parity

Use the refined list at each of the [fourteen surviving placements](../batchDKX/support.txt). In particular $1008$ and the first five members of $J$ lie on the small parity, and [270 lies in region 5](../outsideX/README.md). Multiply all charges and gaps by $P$, without dividing by the total test weight. Thus a whole cell costs at most $W_z$ in region $z$ for $z=3,5$, where $W_z$ is the sum of all test weights in the region. This includes the [weighted test](../fifth180V/weighted3.md), which has pointwise weight at most one. Set $L=\min(W_3,W_5)$.

Write $q$ for the scaled gap including the intersection credit. Write $M_n$ for the scaled maximum price of $n$ and $s_n$ for the decrease on restricting this maximum to placements outside the small parity, including a zero charge for absence. Let $A$ be the set of members of $J$ present on the small parity. Put

```math
z_\ast=q+\sum_{n\in J\setminus A}s_n,\qquad I=\sum_{n\in A} P/n .
```

All members of $J$ divide $P$. The verifier checks $-12L<q\le0$ and that at every permitted small address in region $z$, the scaled charge of each $n\in J$ is at least $W_z P/n$.

By the [pure exposure argument](../restoreX/README.md#the-eight-pure-labels), $z_\ast\le0$ and at most $K=\lfloor -z_\ast/L\rfloor$ of the $I$ incidences can be lost on passing to cells exposed by deleting $A$. In particular at least $I-2K$ cells are private. The eight choices for the last three labels give the stated bounds on $|A|$ and private cells. An intersection of two classes in $A$ would lose at least $P/\operatorname{lcm}(m,n)$ incidences. This proves the disjointness criterion.

## Rates for 1008 and 270

For each regional test $i$ of weight $w_i$ write $d_i,e_i$ for the caps in thousandths at 5 and 7. Put

```math
x_i=\frac{1000}{7(1000-e_i)},\qquad y_i=\frac{1000}{5(1000-d_i)}.
```

Put $u=\max_{z=3,5}\sum_{i\text{ in }z}w_i x_i$, $v=\sum_{i\text{ in }5}w_i y_i$ and $\delta=\sum_{i\text{ in }5}w_i x_i y_i$. The calculation checks

```math
0<2\delta<u<v,\qquad 2(u+v)<L.
```

Within any cell where their traces are nonempty, 1008 imposes one residue modulo 7 and 270 imposes one modulo 5. By the [exception argument](../private1008X/README.md#exception-rates), these parts cost at most $u$ and $v$ respectively. On a common cell the intersection costs at most $\delta$ and the union costs at most $u+v-\delta$. Indeed in test $i$ the first marginal at the prescribed residue of 5 has mass $p\le y_i$. Conditional on a value at 5, the residue at 7 takes at most the fraction $x_i$. The mass of the union is bounded by $p+(1-p)x_i\le y_i+(1-y_i)x_i$. The same bounds hold for a starting mass smaller than one.

We may remove one or both mixed classes inside the comparison while keeping the original upper prices of all remaining classes. Neither participates in the physical counts, intersection credits or clipped prefixes. Increasing differences give the [bound on the remaining order](../rederive339/README.md#3-derivation-of-the-low-prices). The address restrictions are those of the original covering. Removing one of these two classes alone thus gives the individual lower bounds $\lceil (z_\ast+M_{1008})/u\rceil$ and $\lceil (z_\ast+M_{270})/v\rceil$.

## Paying once for a cell

Now remove $A$, 1008 and 270 together. Let $p_J$ count the private cells of $A$ and $C$ the distinct private cells of 1008 or 270. A cell meeting a member of $A$ is entirely in that class, so none of the $C$ cells can meet $A$.

On cells meeting $A$, the saving against the pure charges is at least $(I-p_J)L/2$.

* For $k\ge2$ pure incidences on a cell in region $z$, the exceptions cost at most $W_z$, saving at least $(k-1)W_z\ge kL/2$.
* For a single pure incidence without a private point, every exception must lie in 1008 or 270. This costs at most $u+v<L/2$. For a single incidence with a private point, use the whole cell.

Off $A$, pay $u$ for each of the $C$ cells and a further $v-u$ for every cell private to 270. The latter number is at most $47\cdot9=423$. Indeed 270 meets nine rows in region 5. The class of 256 has a [private point in region 3](../restoreX/README.md#disjointness-and-private-cells), so occupies a column among families 7, 11 and 15 modulo 16. This same column belongs to the 48 free columns in region 5 and is unavailable for privacy there.

A further allowance of $u-\delta$ on each common cell of 1008 and 270 suffices in all cases. Their projected classes have moduli $\gcd(1008,P)=144$ and $\gcd(270,P)=54$, giving at most $P/\operatorname{lcm}(144,54)=144$ common cells.

* If both classes have a private point there, the charge becomes $v+u-\delta$.
* If only one does, every exception lies in that class, including the shared points.
* If neither does, any exception lies in their intersection and costs at most $\delta\le u-\delta$.

Together these estimates give

```math
z_\ast+M_{1008}+M_{270}+(I-p_J)L/2
\le uC+423(v-u)+144(u-\delta).
```

Since $L/2>u$, this yields

```math
p_J+C\ge I+
\left\lceil
\frac{z_\ast+M_{1008}+M_{270}-423(v-u)-144(u-\delta)}{u}
\right\rceil .
```

Removing only $A$ and 1008 gives the same argument with numerator $z_\ast+M_{1008}$. The respective minima are 1,037 and 751. In each of the [thirteen earlier placements](../restoreX/signed.txt) the two counts for the six reserved classes sum to at least 1,240. Their cells cannot meet any of the private cells just counted because each reserved modulus divides $P$. This gives 2,277.

## Families in region 3

The only live families are 7, 11 and 15 modulo 16. For 432, 576, 1296 and 1008 the exclusion of family 11 follows from [the earlier pure bounds](../restoreX/README.md#the-eight-pure-labels) and [the disjointness at 1008](../private1008X/README.md#intersections).

If 2592 were in family 11 it would occupy eight columns on three rows, since $2592=32\cdot81$. The twelve columns occupied by 96 and 192 in this family would meet at least four of the eight. At least twelve incidences would be lost, exceeding $K$.

If 1152 were in family 11 the weighted test would charge at most half a cell for each of its 54 cells. This saves at least $27W'_3$, where $W'_3$ is the weight of the weighted test. The verifier checks $27W'_3\ge12L$, again impossible.

## Verification

The [verifier](check.py) uses 1,998 regional tests with multiplicity. The [fast](fast.txt) and [signed](signed.txt) transcripts agree. The [audit](audit.py) sets both mixed charges to zero directly and recovers the joint bounds without enumerating the eight choices. For each of the final three pure labels it verifies $s_n\ge uP/n$, so dropping that label cannot lower the joint bound. It also checks [3,808 local combinations](audit.txt) of pure incidences and exception types.

Reproduce the [support table](../batchDKX/README.md#verification) and [restoration counts](../restoreX/README.md#verification) first. Use the [external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -B check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
