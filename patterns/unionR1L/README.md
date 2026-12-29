# The digits of 70 and 210 for 0101100 in 555T

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `555T`](../loss0100/README.md#geometry). **The residues of 70 and 210 must agree modulo 5 and differ modulo 7.**

Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42. The [private points of 70](../trace70allL/README.md) occur in both progressions. [210 lies with 42 and has a private point](../finish210L/README.md). Thus their residues differ modulo 70 and both differ from 10 modulo 5. Once agreement modulo 5 is proved, disagreement modulo 7 follows. Assume for contradiction that the two digits at 5 are distinct.

## Locations

Use the [transformed regions](../routes389/README.md#proof). By the word, the [placement of 100](../odd100L/README.md) and [the location of 150](../loc150allL/README.md) charge 10, 22, 28, 40, 70, 88 and 100 on both large regions, 30 and 150 in region 0, and 42, 60, 66 and 210 in region 1. There are 81 full rows in each large region. As in [the ninth comparison](../ninth555T/README.md) use

$$
q=\lfloor x/2\rfloor\bmod8,\qquad j=\lfloor x/3\rfloor\bmod9.
$$

Put 28 on even $q$ and 40 on $q\equiv s\pmod4$ with $s=0,1$. Orient 60 and 100 on halves $h,p$ of $q$ modulo 2. In the first seven orientations $shp$ use no further restrictions. In `111` split as follows.

| Suffix | 250 | 126 | 198 |
|---|---|---|---|
| A | Small parity | Free | Free |
| B | Large parity | Outside region 1 | Free |
| C | Large parity | Region 1 | Outside region 1 |
| D | Large parity | Region 1 | Same third of region 1 as 126 |
| E | Large parity | Region 1 | Different third of region 1 |

A missing or inactive label among these three can be assigned to a small region. When 126 is in region 1 in C, D or E, put it on $j\equiv0\pmod3$. In D and E put 198 on third 0 or 1 respectively. This uses a permutation of the three thirds within the region. Use the specified thirds in the physical bounds. In maximizing the mixed charges keep only the region restriction for 126 and 198. No locations of 180, 270, 330, 396 or 420 are assumed.

## Physical bounds

In large region $z$ use these compulsory lengths at 5, 7 and 11. Indicators of suffixes are zero if there is no suffix.

$$
1000a=200+240[z=0]+8[BCDE]+40[q\equiv p\bmod2]+200[q\equiv s\bmod4]+200[z=1][q\equiv h\bmod2],
$$

$$
7b=[q\text{ even}]+z(1+[CDE][j\equiv0\bmod3]),\qquad
11c=1+z(1+[D][j\equiv0\bmod3]+[E][j\equiv1\bmod3]).
$$

The first line counts 10, 30, 150, 250, 100, 40 and 60. The second counts 28, 42, 126 and 22, 66, 198 respectively. Other locations can be omitted from these lower bounds. For cap $\delta_i$ and prime $i$ write

$$
\gamma_i=(1-\delta_i)^{-1},\quad v_i=\gamma_i/i,\quad \alpha_i=1-v_i,\quad
H_i(t)=\min(\alpha_i,\gamma_i(t-\delta_i)_+).
$$

Set $U=1-H_5(a)$, $V=1-H_7(b)$, $V'=1-H_7(b+1/7)$ and $W=1-H_{11}(c)$. Put $v=v_5$ and $T=\min(U,2v)$.

In region 0 let $G$ be the digit of 70 at 5. In region 1 let $G$ be the union of the two digits of 70 and 210. Exactly one extra individual condition of length $1/7$ applies on $G$. In either region at most two available digits lie outside $G$. Indeed in region 0, 10 and 30 exclude distinct digits by the [private point of 30](../routes389/README.md). Both differ from 70 by its private point there. In region 1, 10 excludes one digit outside the union. Thus the mass off $G$ is at most $T$.

Apply the [conditional high and pure bounds](../digit210/README.md#using-the-digits-in-the-high-and-pure-bounds) to the same singleton measure at 5. At rank zero of 7 take width $V'-v_7$ everywhere and additional width $V-V'$ off $G$. The whole-axis bounds at 5 are $U$ and $T$, both at least $v$. The positive ranks keep their usual bounds. At joint rank zero of 5 and 7 the resulting upper width is

$$
(U-v)(V'-v_7)+(T-v)(V-V')=(U-v)(V-v_7)-J,\qquad J=(U-T)(V-V').
$$

Use the [three discounts](../strong250/README.md#three-discounts-at-once) with this correction before multiplying by the factor for 11. For pure labels the factor is $(UV-J)W$. Sort the high and pure weights on eighths and ninths as in [the ninth calculation](../ninth555T/README.md#compression-and-verification). The unlisted labels keep the ordinary bound using the minimum discount at 5 for groups prime to 5. Keep the two small regions unchanged.

## Union in region 1

Use ordinary mixed prices in region 0. In region 1 the mass **on** $G$ is also at most $T$, now because it is a union of two digits. This bound and the bound **off** $G$ in the preceding calculation both hold for the same measure.

Use the [compulsory event method](../digit210/README.md#the-union-event-in-mixed-prices) with its mass truncated to $T$. At fixed physical coordinates write $C$ for the [pair loss](../rederive339/README.md#pair-loss) from the labels prime to 5 and $C^+$ for the same loss with one extra individual condition of length $1/7$ at 7. Either digit gives this same input. Integrate the constant $C$ against mass at most $U$ and the increment $C^+-C$ against mass at most $T$. All other positive-depth conditions at 5 have mass at most $v\le T$. Thus in the initial interval comparison the extra condition comes first, is present on every positive rank of 5, and leaves at rank zero the term

$$
(U-T)C+(T-v)C^+ .
$$

This works even if $a<\delta_5$. In the [spare capacity procedure](../rederive339/README.md#singleton-loss-and-spare-capacity) suppress only targets other than the two compulsory labels. Leave any remaining spare capacity unused. The mandated upper bounds on all other targets are achieved with the same capacity budget. On exact rank one interpolate the pair loss at one plus the surviving count of these other targets. The shift by one preserves convexity, increasing differences and the upper bound $\gamma_7/7$ on the slopes. The singleton term together with the positive ranks is therefore increasing and supermodular on arbitrary sublists of the remaining labels.

Both coefficients at rank zero are nonnegative and nondecreasing in $U$. Each of $C,C^+$ is nonnegative, increasing and supermodular. Apply [level set sorting](../loss0100/README.md#sorting-the-discount) to each product separately. Both sort with the largest $U$ on the inner binary ranks. Each coefficient has a histogram independent of the ternary row. Telescope the remaining labels in their stored order and allocate the value at the empty sublist to 210, with zero allocated to 70 in this region. Both compulsory labels are present throughout region 1 on the binary and ternary axes. No separate mixed intersection credit is taken.

## Exact checks

The [verifier](check.py) uses the [ordinary assignment and increment bounds](../quarters0100/README.md) with one physical address per label. In region 1 it starts with a virtual compulsory condition at 7 in place of 210 and drops the final increment for 70. This gives $(1-v)C^+$ at rank zero. Subtract $(1-T)C^+$ and add $(U-T)C$ to obtain the displayed formula. For each rank-zero correction the labels used have no condition at 5. They can be priced first in their relative order.

The fast kernel rounds each strip price up. Before subtracting a strip discount, decrease that rounded price by one unit with lower bound zero and round the product down. Round each added product up. The signed kernel incorporates the subtraction before rounding. For the addition use the difference between the ordinary price rounded up and the price discounted by $U-T$ rounded up then decreased by one unit with lower bound zero. The [direct calculation](direct.py) extends [the separate kernel](../digit210/separate.py). It integrates $C$ and $C^+$ directly with integer arithmetic on the compressed ranks without modifying the label table.

The [audit](audit.txt) covers 2,304 nominal placements, 6,204 projections of mixed labels and 19,314 physical cells. The twelve files contain 1,173 regional tests, 1,236 shape inequalities, 1,724 increment inequalities and 1,123 signed coefficients. The minimum normalized floors in units of $10^{-15}$ are **205307080** and **205307083** in the [fast](fast.txt) and [signed](signed.txt) runs, both in `111E`. The [direct run](direct.txt) gives **205307084** in the same case. A cover requires a nonpositive comparison, proving the claimed digit restrictions.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -Bu direct.py "$NOTE25" "$UPDATE" 3 | diff -u direct.txt -
~~~
