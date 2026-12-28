# Locating 150 in the progression of 30

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem). **If 88 is absent or even, 150 has a private point and lies in the progression of 30 modulo 6.** In particular its residue differs from that of 30 modulo 30 and from that of 10 modulo 10.

Indeed, the [word reduction](../quarters1103/README.md) leaves only `0100103` when 88 is absent or even. The [first location theorem](../locate210/README.md) already gives a private point of 150 and excludes its even placement. Here we exclude placement `P`, where 150 is in the progression of 42. A congruence with either smaller modulus in the conclusion would make 150 redundant.

## Exhaustion

In transformed coordinates write $R_0,R_1$ for the regions of 30 and 42. In `P` the [second comparison](../case150/README.md) leaves 1,892 tuples over 27 geometries. In these tuples 126, 150, 198, 210, 330, 378 and 396 all lie in $R_1$, while 270 is in $R_0$ or $R_1$. All these restrictions hold simultaneously. The classes at 10, 22, 28, 40, 70, 100 and 250 occupy the large parity. We use 88 on the small parity and 60 in $R_0$, 66 in $R_1$.

Use the [binary normalization](../quarter66/README.md). Put $q=\lfloor x/2\rfloor\bmod4$, place 28 on the even half of $q$, and place 40 in quarter $s=0$ or $1$. Write $h,p$ for the halves of 60 and 100. In the filename the first three digits after the hyphen are $s,h,p$. For `111` split again according to the region of 270, given by the last digit 0 or 1. In all seven other cases the last digit 2 allows both regions and does not use a compulsory length from 270. There are $1892\cdot8\cdot2=30272$ extensions, covered by $27\cdot9=243$ files.

Each listed label pays on compatible tests using one address modulo $\gcd(24,m)$. Respect the [35 geometries](../loss0100/README.md#geometry), including the restrictions on 108 and 162 in `LSX`, 486 in `0S` and `1S`, 192 in `O` and 256 in `D`. The leftmost seven labels defining the word and the mandatory 100 and 126 keep their destinations throughout. Use the same binary increments, small-region profiles and unlisted costs as in the [quarter comparison](../lift270/README.md), with just the discount at 5.

## Prices

For a large region $z$ and quarter $q$ the ordinary sum of compulsory singleton lengths at 5, in thousandths, is

```math
 A_q=208+200[z=0]+40[z=1]+200[q=s]
       +200[z=0,\ q\equiv h\bmod2]+40[q\equiv p\bmod2].
```

These terms come from 10 and 250, then 30, 150, 40, 60 and 100. If the last digit names the current region, add 200 in the rows of 270. All large rows have full binary width before the test. If $n$ of 81 rows remain, at least $n-72$ of the nine rows of 270 remain. Keep the extra length on just $n-72$ of them. The 27 inner rows of the compressed comparison can all be ordinary.

Use the [rank-zero discount and the correction for excess](../rows180/README.md#the-physical-lengths). For cap $d/1000$ apply $H(A)=(\min(A,800)-d)_+/(1000-d)$. Within each row sort the eligible quarter discounts increasingly. The smallest goes to ranks at least three, the second if present to rank two, and the mean of the last two in a whole-region test to rank one. On each binary strip use the ordinary discount for ternary ranks at least two and the average on the remaining $n-27$ rows for rank one. The extra rows have no smaller discount on any strip. For pure labels take the mean of the smallest discounts on the number of eligible quarters they meet. Average this over all rows if $9\nmid m$ and use the least row value otherwise. The only excess above 1 is 48 thousandths in quarter 1 of the marked rows of region 0 in `1110`. Its contribution to absolute demand in a test containing that quarter is

```math
 \frac{48(n-72)}{24\cdot81(1000-d)} .
```

These bounds depend only on guaranteed counts. They allow the row of 270 to have any relative address with respect to the deleted rows.

## Verification

The [integer calculation](replay.txt) and the [independent rank calculation](confirm.txt) give minimum normalized margins of 5289890675 and 5289890676 in units of $10^{-15}$ in `333T-1012`. The [audit](audit.txt) counts 16,172 tests and recomputes 3,950 distinct combinations of grid, orientation, location and singleton cap from the individual labels.

Use the [external inputs](../choice389/README.md#replay) and run in this directory. The first command accepts `--fast` after both paths for the optional Note 25 integer helper. The second accepts `--fast` after the worker count for the [independent accelerator](../loss0100/FAST.md).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE"
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py "$NOTE25" "$UPDATE"
~~~
