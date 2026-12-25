# All half choices of the mode 0 assignment

**Fahd AfwAllah** · 25 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

**Conditional result.** Under the same comparison and 96-cell inputs from [Sergio Pérez](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1) as in the [binary split](../binary339/README.md), no covering can extend the [mode 0 assignment](../priorities/README.md#a-finite-obstruction-at-339). This holds for arbitrary high charges satisfying the indicated inequalities, including changes between branches. We have not independently derived all the external estimates. The other assignments in the odd-odd case require separate study.

## Statement with fewer hypotheses

As in the [339 setup](../case339/README.md), use translated coordinates and fix

```math
(a_4,a_6,a_{12},a_{16},a_{18})=(1,1,3,2,5).
```

Impose the conditions in the table on those of the listed classes which occur. Here region $z$ specifies parity $s$ and residue $j$ modulo 3 by $z=3s+j$.

| Restriction | Moduli |
|---|---|
| Odd | 36, 72 |
| Even | 10, 256 |
| Region 0 | 30 |
| Region 1 | 42, 162, 192 |
| Region 2 | 66, 96, 108, 486 |

Under the stated inputs **these restrictions exclude a covering**. All higher digits are free. In particular this calculation does not prescribe assignments at 22, 28, 40 or 60. The table agrees with mode 0, where 36 and 72 have residues 11 and 35. The previous [fractional calculation](../obstruction339/README.md) allowed the classes at 96, 108, 192 and 256 to be split across halves. Here each of these four must actually be in one half. Other labels can still split fractionally in the estimates.

## Sixteen domains

Insert classes from the table if absent, respecting its restrictions. Put $n=2^8 3^5=62208$. Use the [free rectangle argument](../binary339/README.md#selecting-rectangles-of-free-positions) after removing the initial five classes, 36, 72, 96, 108, 162, 192, 256 and 486. On the odd side use the same rectangle of 32 columns and 27 rows in region 5. On the even side the column is the residue modulo 256, the row is the residue modulo 243 and the half is $u=0$ or $1$ according as the residue modulo 4 is 0 or 2.

For $m$ among 96, 108, 192 and 256 let $u_m$ be its half. The mask is $u_{96}+2u_{108}+4u_{192}+8u_{256}$. Let $B_0=64$, $B_1=48$ and $I_m$ be the indicator of $u_m=u$ for the current half. Each of the 16 masks permits the following rectangles of free positions.

| Region | Columns in half $u$ | Rows in half $u$ |
|---|---:|---:|
| 0 | $B_u-I_{256}$ | 81 |
| 1 | $B_u-I_{256}-4 I_{192}$ | 78 |
| 2 | $B_u-I_{256}-8 I_{96}$ | $80-9 I_{108}$ |

Indeed 256 removes at most one column across every row. The 192 and 96 classes remove at most four and eight columns in their respective regions. The 162 and 486 classes remove three and one rows respectively in both halves. In the half of 108 remove at most nine additional rows from region 2. Choose the 71 remaining rows there inside the 80 rows chosen for the other half. Extra free positions can be discarded. These choices make the rows nested even when the removals overlap. Therefore the sorted row widths of the two rectangles and of their union are determined by the table. [rectangles.py](rectangles.py) builds canonical sets having those widths. Mask 13 gives the domains from the earlier binary split.

## Price bound and replay

Use the [binary-split price inequalities](../binary339/README.md#pricing-the-low-moduli) on each mask. The remaining pure labels are bounded using the rectangle dimensions, allowing all actual row and column addresses. The other low prices depend on the sorted widths via their compressed profiles. For the upper high profile use the maximum over finer rank fractions. The two high increments are charged using their monotonicity and the identity that their sum is the whole charge less its binary-rank-one value. This allows different whole charges and different splits in every mask. Only 10, 30, 42 and 66 are fixed among the remaining 544 listed labels. The verifier takes the maximum over all allowed assignments of each other label after adding weighted prices. No assignment masks from the high-stage archive are needed.

The [certificate](cert.json.gz) has one list per mask and uses the same four record types as the [earlier verifier](../binary339/README.md#certificate). There are 2,225 region tests in total. The least margin occurs at mask 13 and exceeds $0.000003687005990$. See [replay.txt](replay.txt).

Prepare NOTE25 as in the [375 calculation](../case375/README.md#replay). In this directory run

~~~sh
python3 -Bu check.py "$NOTE25" --fast
~~~

Omit `--fast` for the pure Python prices. A further optional flag `--compact` uses [speed.py](speed.py) to pre-count the number of columns in each row instead of recounting for each test. Both ways give identical results.

The optional floating-point [search](search.py) takes suggested orders from the earlier binary split and the cap lists of the [priorities calculation](../priorities/README.md#replay). It uses the dependencies of that calculation and the compiled integer accelerator. When proposing multipliers it can restrict a few more assignments than the checker. The checker recomputes all the bounds under only the hypotheses of the table. Solver output can vary with platform. Use a fresh directory, then verify the new file separately with the checker.

~~~sh
c++ -O3 -std=c++17 -fPIC -shared ../priorities/quick.cpp -o ../priorities/quick.so
for m in $(seq 0 15)
do
    python3 -Bu search.py "$NOTE25" /tmp/mode0-new "$m" --fast
done
python3 -B combine.py /tmp/mode0-new
~~~

## Independent checks

[geometry.py](geometry.py) counts addresses directly for all 648 odd residue pairs, 65,536 choices of binary addresses and 39,366 choices of ternary addresses. [audit.py](audit.py) recomputes the bound on the charges by interchanging which increment is retained. The [geometry counts](geometry.txt) and [two sets of margins](audit.txt) can be checked in this directory.

~~~sh
python3 -B geometry.py
python3 -Bu audit.py "$NOTE25" --fast --compact
~~~

## Removing the conditions on 256 and 486

**Stronger conditional result.** We can omit both 256 and 486 from the hypotheses table. In particular we need only 36 and 72 odd, 10 even, 30 in region 0, 42, 162 and 192 in region 1, and 66, 96 and 108 in region 2, whenever the indicated classes occur. The initial five classes and the external inputs are unchanged.

Continue removing 256 and 486 when constructing the free domain. If absent, insert a representative arbitrarily. Encode the location of 256 by two bits $u,t$ with $(u,t)=(0,0),(1,0),(0,1)$ for half 0, half 1 or odd, respectively. Encode the location of 486 by $r=0,1,2,3$ for region 2, region 0, region 1 or odd, respectively. Use the mask

```math
 u_{96}+2u_{108}+4u_{192}+8u+16r+64t .
```

This gives 96 masks including the 16 already checked. For odd 256 we retain its column in both even halves, setting $I_{256}=0$ in both, and reduce the odd rectangle by one column. The odd rectangle loses at most one row for odd 486. Even an odd class that misses the rectangle permits discarding a row or column in this way. Thus its size is

```math
 (32-t)\times(27-\mathbf{1}_{r=3}) .
```

The even row counts in the three regions, respectively, become

```math
 81-\mathbf{1}_{r=1},\quad 78-\mathbf{1}_{r=2},\quad 81-\mathbf{1}_{r=0}-9 I_{108}.
```

In fact 486 can remove at most one row in the relevant region. In region 1 it can overlap a removal from 162. Discard excess rows and choose the region 2 rows nested as before. All prices are recomputed for the new rectangles.

The [extra check](extend.py) uses the base multipliers for 74 of the new masks, with the half 1 multipliers used for odd 256. Six masks require [additional multipliers](extra.json.gz) for this replay. The [80 margins](extended.txt) are all positive, the least at mask 57 exceeding $0.000002311732744$. To verify the extension run

~~~sh
python3 -Bu extend.py "$NOTE25" --fast --compact
~~~

As above, both flags are optional. To regenerate the additional multipliers after building the optional search dependencies run

~~~sh
for m in 25 29 37 41 45 61
do
    python3 -Bu search.py "$NOTE25" /tmp/mode0-new "$m" --fast
done
python3 -B combine_extra.py /tmp/mode0-new
~~~

The independent [geometry check](allgeo.py) now checks all 96 masks, including 131,072 binary and 236,196 ternary choices. See [the counts](allgeo.txt). Run it with `python3 -B allgeo.py`. The [second check of the charges](audit.py) also includes the six new lists of multipliers.
