# Binary comparisons for the locations of 198, 270 and 330

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Exclusion of 0100000

**Theorem under the external estimates.** Assume [Pérez's numerical and high-stage estimates](../high389/README.md) and [the frame and twelve pairs represented by (10,6)](../trim88/README.md#conditional-theorem). In any such finite cover by distinct moduli $p-1$ with $p\ge5$ prime, **66 lies in the progression of 42 modulo 6, and 22 and 66 each have a private point there**. A private point belongs only to its own class. In the [seven-symbol convention](../trim88/README.md#sixteen-exclusions) only `0100100` and `0101100` remain.

**Proof.** Write $R_0,R_1$ for the progressions of 30 and 42, respectively, in the original coordinates. These are 3 and 5 modulo 6 in some order. The [previous reduction at 88](../finish0103/README.md) left these two words and `0100000`. Suppose the last of these occurs. Use the [location results](../frontier0000/README.md) before splitting the triple of regions of 198, 270 and 330. The [comparison at 270](../chain270Z/README.md) leaves 3,305 of 16,384 nominal assignments, and [the possible lifts at 396](../lifts396Z/README.md) leave 2,974. At this stage the [parity comparisons at 112 and 196](../both28Z/README.md) apply. The additional [alignment comparison](../merge112Z/README.md) is optional here.

For these last assignments, make the binary splits and the comparisons below. They use the common digit at five, a correction for repeated digits and, in specified cases, an additional saving at rank one. The [inventory](inventory.txt) exhausts all remaining assignments and all eight orientations in each. The [two price calculations](#replay) give strictly positive margins throughout, contradicting the necessary nonpositive comparison for a cover. This excludes `0100000`. The restrictions obtained inside that contradiction are not assumed for the two surviving words.

In both remaining words 66 lies in $R_1$ and [has a private point](../force66/README.md). In particular the old 22 and 66 are disjoint. If 22 had no private point in $R_1$, put 22 on the projection of the old 66 modulo 22 and put 66 on the intersection of the old 22 with $R_0$. This intersection is a single class by the Chinese remainder theorem. The new 22 covers the old 66. Nonprivate points of the old 22 remain covered by unchanged classes by disjointness. Its private points are all in $R_0$ since 6 covers the third odd progression. This gives another cover in the same frame with 66 in $R_0$, a contradiction.

**A further consequence.** Let $m$ be an admissible multiple of 22 other than 22 and 66. If $m$ is absent or has odd residue, removing 66 and $m$ leaves gaps in at least two residues modulo $m$ in $R_1$. Otherwise place $m$ on the single gap residue there, which exists because of the private point of 66. Cover the old $m$ in $R_0$, if necessary, with 66 on its projection modulo 22 intersected with $R_0$. The old classes have no even points, and 6 covers the third odd progression. Again the frame is unchanged and 66 would be absent or in $R_0$. This reasoning counts all gaps, including any points covered by both removed classes.

## Scope of the last comparisons

Assume the [frame, twelve pairs and external estimates](../trim88/README.md#conditional-theorem). Take word `0100000`. Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. A triple $ijk$ records the regions of 198, 270 and 330 in that order. We use the [previous location results](../frontier0000/README.md), including 126 and 210 in $R_1$, 150 in $R_0$ and the odd classes at 100 and 250. Both large regions receive the charge of 88. For `010` the [placement of 396](../lifts396Z/README.md) fixes it in $R_0$. For both `010` and `000` we use [odd residues for 112 and 196](../both28Z/README.md).

Each positive certificate excludes the geometry, triple and orientation specified by its filename, under these hypotheses. A final `J` in a triple permits either large region for 330. The [inventory](inventory.txt) specifies which triples and orientations this directory covers. For `010` and `000` the high and pure bounds also use [the common digit at five](#the-common-digit-at-five).

The [audit](inventory.py) starts with the [remaining locations](../lifts396Z/README.md). Each remaining geometry and triple requires all eight orientations. There are 31 geometries for `000`, 21 for `010` and 19 for `101`. The 14 files marked `10J` count once each and additionally cover `100` in two geometries on seven orientations. Two more files complete `100` there. This is redundant with the separate location proof for `100`. Thus 570 files cover the 568 required cases and the 16 additional cases, with 14 reuses. The audit also checks the overlap reservation by enumerating the first digits at 5.

## Coordinates and physical lengths

Use the [transformed regions](../routes389/README.md#proof) and [geometries](../loss0100/README.md#geometry) already defined for this frame. Write $q=\lfloor x/2\rfloor\bmod8$ and $j=\lfloor x/3\rfloor\bmod9$. Normalize 28 to even $q$ and 40 to $q\equiv s\bmod4$, where $s\in\lbrace 0,1\rbrace$. Let $h,p$ be the parities of $q$ for 60 and 100. These give the last three digits $shp$ in each filename. Within its region $r$ put 270 in row $j=0$. If $r=0$, independently put 126 in the third $j\equiv0\bmod3$ of region 1. These changes are permutations of the binary and ternary digits within prefixes.

In thousandths, use the following mandatory lengths at 5.

```math
L=208+240[z=0]+40[q\equiv p\bmod2]+200[q\equiv s\bmod4]
+200[z=0,\ q\equiv h\bmod2]+200[z=r,\ j=0].
```

The terms come from 10 and 250, 30 and 150, 100, 40, 60 and 270. At 7 and 11 use the fractions

```math
b=([z=1]+[q\equiv0\bmod2]+[z=1,\ r=0,\ j\equiv0\bmod3])/7,\qquad c=(1+[z=0])/11.
```

These come from 42, 28, 126 and from 22, 66 respectively. With 270 in region 1 omit the extra saving from 126, so no relation between its third and the row of 270 is required. Include every listed label in the mixed comparison. In particular 198 remains charged even though it provides no extra term in $c$.

Use [three simultaneous discounts](../thirds0103/README.md#three-simultaneous-discounts) formed before sorting, with $w_5=L/1000,w_7=b,w_{11}=c$. The binary tests are whole regions, halves and quarters on the large parity. Use the [binary assignment and increment bounds](../quarters0100/README.md). Every mixed or pure label pays at one common address modulo $\gcd(144,m)$ over all its eligible tests. The small regions use their original prices.

## The common digit at five

Use this improvement in both regions for `000` and only in region 1 for `010`. By [the first digit comparison](../digit0000/README.md), 70 and 210 have a common digit $G$ modulo 5. It differs from that of 10 and 30 by [the two private points of 70](../join0000/README.md) and from that of 40 by [the quarter calculation](../overlap0000/README.md#a-further-restriction-at-40). Also the digits of 30 and 40 each differ from that of 10 by their respective private points at [30](../routes389/README.md) and [40](../trim108/README.md), since 10 divides both moduli. Hence among the digits other than $G$, the number available to the measure after singleton deletion is at most

```math
e=2\quad(z=0),\qquad e=3-[q\equiv s\bmod 4]\quad(z=1).
```

Indeed 10 and 30 exclude two in region 0. In region 1, use 10 and, on its quarter, 40. On $G$ itself the label 70 is active in both regions and 210 in region 1. Each gives an additional individual length $1/7$ at 7. Both have binary valuation one and the ternary condition of 210 is automatic in region 1.

Write $\gamma_t=(1-\delta_t)^{-1}$ for cap $\delta_t$, $v_t=\gamma_t/t$, $\alpha_t=1-v_t$ and $H_t(w)=\min(\alpha_t,\gamma_t(w-\delta_t)_+)$. Define

```math
 U=1-H_5(L/1000),\quad V=1-H_7(b),\quad W=1-H_{11}(c),
 \qquad V'=1-H_7(b+(1+z)/7),\quad M=\min(U,e v_5).
```

Use the [simultaneous pair bounds](../strong250/README.md#three-discounts-at-once) conditionally on the point at 5. At rank zero of 7 split the available upper width into $V'-v_7$ everywhere and $V-V'$ off $G$. On the two parts the total mass at 5 is bounded by $U$ and $M$ respectively, both at least $v_5$. As in the [digit comparison](../digit210/README.md#using-the-digits-in-the-high-and-pure-bounds), apply initial interval domination separately to each part with the same positive-depth bounds $\gamma_5/5^k$. This reduces just the joint zero-rank width at 5 and 7 by $B=(U-M)(V-V')$. The new width is nonnegative since it is

```math
 (U-v_5)(V'-v_7)+(M-v_5)(V-V').
```

Thus before sorting, if both indicators vanish, subtract $B/(\alpha_5\alpha_7)$ from the product of the two relative weights, then multiply by the weight at 11. When either denominator factor vanishes, $B=0$ and there is no correction. The pure factor becomes $(UV-B)W$. Mixed prices receive no such correction. This is compatible with the overlap credit and the retained saving in [the rank-one calculation](retained.md). Every physical cell with either of those credits has $L\ge800$, hence $U=M=v_5$ and $B=0$ there. This improvement is used in regions disjoint from the high rank-one improvement below.

## Retaining part of the saving at rank one

First take $z=0$, $r=1$ and $s=h$. Thus 270 is in the other region. Write $\gamma_t=(1-\delta_t)^{-1}$ and $\alpha_t=1-\gamma_t/t$ for the caps of a test. Put $D=(L-800)_+$, which is zero except in the quarter of 40, where it is $48+40[s=p]$. Use the ordinary [rank-zero saving](../loss0100/README.md#a-sharper-comparison) $H_5$ and additionally remove mass

```math
J=\gamma_5 D/1000
```

from exact rank one. Indeed the total length $a$ of singleton restrictions at 5 is at least $L/1000$. We can use a measure of total mass at most $1-H_5-J$ with the original singleton loss bound. The lower target mass $\max(0,1-\gamma_5(a-\delta_5)_+)$ is feasible by the union bound. Where $D>0$, no spare capacity is needed for suppressing targets, and

```math
\gamma_5/25\le 1-H_5-J=\gamma_5(1-L/1000)<\gamma_5/5.
```

Thus the bounds on total mass and on depth-one cylinders both become $1-H_5-J$, with no change at depths two and higher. Equivalently, rank zero disappears there and exact rank one loses $J$ from its usual length $\beta=4\gamma_5/25$. Elsewhere use the original bounds.

### High costs

At fixed rank indicators for 7 and 11 let $W_+$ be the ordinary product weight on positive ranks at 5, and put $W_1=(1-D/160)W_+$. The preceding measure bounds give $W_1$ on exact rank one and $W_+$ on higher ranks. Compress each of these nonnegative weights separately as below. Use the same letters for their compressed values. Since order statistics are monotone, $W_1\le W_+$.

**Apply the binary upper bound before taking a difference.** At fixed other ranks let $B_k$ denote that bound at exact rank $k$ of 5. The [nonnegative increments increasing in the other ranks](../high389/README.md#whole-and-half-charges) give $B_1\ge B_0$. With $\beta_k$ the ordinary lengths of the positive ranks, the high contribution from positive ranks is at most

```math
W_+\sum_{k\ge1}\beta_k B_k-\beta(W_+-W_1)B_0.
```

Here the left-hand contribution before this last inequality uses $B_1$ in the subtraction. The full positive sum uses the original conditional distribution of the ranks. The subtraction is measured against the reference mass $4/5$ of rank zero, so the verifier subtracts $\gamma_5(W_+-W_1)/5$ from the coefficient at rank zero, retaining the usual factors at 7 and 11. This step uses monotonicity on the already constructed binary bound. The level-set and binary domination arguments themselves all used nonnegative weights.

### Mixed costs

Use this refinement only for tests with $\delta_5\le448/1000$ in which the first four labels in order are 10, 30, 150 and 250. These are active on the whole test and contribute at least $448/1000$ before any pair requirement can appear. This remains true in the compressed calculation since all four labels have binary depth one and ternary depth at most one. Every subsequent prefix and the physical active list therefore need no target suppression.

At exact rank one of 5 let $C_1$ be the [pair loss](../rederive339/README.md#pair-loss) at 7 and 11 using the labels with exponent of 5 at most one and with at least one of 7 and 11. Its coefficient becomes $\beta-J$. The analogous rank-zero coefficient remains $\alpha_5-H_5$. All other contributions are unchanged. Without target suppression these are nonnegative weighted sums of increasing supermodular terms. Apply the level-set compression separately to each rank. The discount $J$ is sorted increasingly from the inside in each row. It is constant along the ternary direction. Its support is one quarter, hence in a whole-region test its average in binary rank one is half its nonzero value. In the corresponding half test its nonzero value occupies rank two. In the corresponding quarter it occupies all ranks present. It vanishes on the disjoint tests.

For the additional subtraction the verifier sets the exponent of 5 to zero on the labels used by $C_1$ and recomputes their pair increments in relative order on the specified strip. Subtracting one unit from each upward-rounded integer, with a lower limit of zero, gives a lower bound before multiplying by the discount. The ordinary mixed prices retain their own upward rounding. The two computations use the Note 25 price helper and an independent direct evaluation of the pair maximum, respectively.

## Row deletions and compression

In each row sort the high weights decreasingly, and the mixed discounts increasingly. After sorting binary strips, the three largest high weights agree for each strip, as do the three smallest mixed discounts. In each region only one ninth or one third can have an additional restriction. A geometry removing $k$ of the 81 rows modulo 243 can remove at most $k$ copies of the most favorable entry for the proof. In particular the 27 entries on the inside can use their maximum high weight and minimum mixed discount. For the other $54-k$ entries, take nine times the sum over the other six ninths and subtract $k$ times the smallest high weight or the largest mixed discount respectively, then divide by $54-k$. This is the [marked-row comparison](../all270/README.md) applied to each strip.

For a pure label use the mean of the largest surviving weights compatible with its binary depth in each row. Take the maximum row mean if $9\mid m$. Otherwise use the average over the $81-k$ rows with the $k$ smallest values removed. Unlisted groups prime to 5 use the minimum discount at 5. All these estimates retain full binary width in every surviving large row. The listed geometry restrictions include 486 in a small region for suffix `S`, 108 large and 162 small for `LSX`, 96 or 192 outside the opposite small region in `B` or `O` respectively, and 256 large in `D`.

## The overlap correction

Suppose $r=0$ and $s=h$. Set $d=48+40[s=p]$. The high rank-one refinement is off. For triple `000` a [further mixed discount](retained.md) may still be applied on ternary rank one after reserving the overlap used here. Use the [truncated correction](../quarters1103/octaves.md#how-much-can-enter-a-certificate) once after combining tests. For each eighth $q$ put

```math
P_q=\sum_{t:\ z_t=0,\ t\text{ contains }q}\frac{v_t}{432(1000-a_t)},
```

where $v_t$ is the multiplier and $a_t$ the cap at 5 in thousandths. Each physical cell $(q,j)$ before trimming has absolute measure $1/432$. Write $A=P_s+P_{s+4}$ and $B=P_{s+2}+P_{s+6}$. If $k$ rows were removed in region 0, add to demand

```math
\frac{9-k}{9}\left(dA+\min\{(200-d)A,dB\}\right).
```

In the two cells $q=s,s+4$ of row zero, the five classes 10, 30, 40, 60 and 270 are active, along with finer classes totalling $d$. A repeated digit among the five gives overlap at least 200 in each cell. The truncation threshold $L-800$ is $200+d$, so this credits $200A$ before trimming.

If the five digits differ, the two cells give at least $dA$. Of the finer lengths, let $a$ fall on the digit of 40. On these same eighths in the eight other rows, at least $a$ is lost. On $q=s+2,s+6$ of row zero, at least $d-a$ is lost. In each of these cells $L=800+d$, so the truncation allows these credits. The additional $8aA+(d-a)B$ is at least the displayed minimum since $8d\ge200-d$. Each ninth retains at least $9-k$ copies out of nine. This proves the trimmed correction for both possible values of $d$. No correction is used if $s\ne h$.

## Replay

The final comparisons use 570 certificate files with 56,211 regional tests. Both columns of minima below are normalized margins rounded down in units of $10^{-15}$. The kernels for mixed prices are different. They share the input data, geometric reductions and high-price implementation.

| Prefix | Files | Tests | Note 25 | Signed kernel |
|---|---:|---:|---:|---:|
| `000` | 248 | 23,374 | [919952295](replay000.txt) | [919952296](confirm000.txt) |
| `010` | 168 | 14,696 | [15752041502](replay010.txt) | [15752041505](confirm010.txt) |
| `10` | 154 | 18,141 | [3144078529](replay10.txt) | [3144078533](confirm10.txt) |

The [inventory](inventory.py) checks exhaustion and 156,250 choices for the overlap. A [second enumeration](retained_audit.txt) checks 93,750 digit cases after fixing the digit of 40, and 90 combinations of strips. The [width audit](widths.txt) recomputes 193,392 factors by directly using the conditional widths and the physical rows. The [transcript audit](audit.txt) checks the files and both lists of margins. Rerun the price calculations to check the margins themselves.

Use the [external inputs](../choice389/README.md#replay), the [Note 25 helper](../col88/README.md#reproduction) and the [signed integer accelerator](../loss0100/FAST.md). Run from this directory with assertions enabled. Omitting both the accelerator and the prefix selects the slower Python implementation on all files.

~~~sh
for prefix in 000 010 10
do
  python3 -Bu check.py "$NOTE25" "$UPDATE" 2 --fast "$prefix"
  python3 -Bu check.py "$NOTE25" "$UPDATE" 2 --signed "$prefix"
done
python3 -B inventory.py
python3 -B retained_audit.py
python3 -B widths.py
python3 -B audit.py
~~~

For the combined replay beginning with the [preliminary location calculations](../frontier0000/README.md#reproduction), run

~~~sh
python3 -B ../last378/reproduce.py "$NOTE25" "$UPDATE" --word 0100000 --parallel 4
~~~
