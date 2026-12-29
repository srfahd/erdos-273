# Separating the common digit from 40

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and word `0101100`. Use the original coordinates and denote the residue at modulus $m$ by $a_m$. Let $R_0,R_1$ be the progressions of 30 and 42 modulo 6 respectively. Assume 210 is in $R_0$.

**The common residue $G$ of 70 and 210 modulo 5 differs from that of 40.** Together with the [first digit theorem](../digitL/README.md) and [two private halves of 70](../half70L/README.md), this gives

$$
G\notin\lbrace a_{10},a_{30},a_{40},a_{60}\rbrace\pmod5.
$$

## Placements and the quarter of 40

Suppose $a_{40}\equiv G\pmod5$. Use the [locations of 100, 150 and 250](../pin210L/README.md), [location of 126](../loc126L/README.md) and [35 geometries](../loss0100/README.md#geometry). In transformed coordinates charge 10, 22, 28, 40, 70, 88, 100 and 250 on both large regions. Charge 30, 150 and 210 on region 0, and 42, 60, 66 and 126 on region 1. Suffix `0` puts 270 in region 0. Suffix `N` allows 270 in 1, 3 or 5, with a nominal small destination available for absence. No further placements are imposed.

Write $q=\lfloor x/2\rfloor\bmod4$ on the large parity. By [the overlap comparison](../overlapL/README.md), 40 and 28 differ modulo 4 under the supposition. By permutations within binary prefixes, put 28 in the even half of $q$ and 40 on quarter 1. Write $h,k$ for the parities of $q$ at 60 and 100.

Number the large regions by $z=0,1$. Each has $77\le n\le81$ retained rows modulo 243 of full binary width. In region 0 with suffix `0`, mark $n-72$ surviving rows of the nine originally occupied by 270. In region 1 mark $n-54$ surviving rows of the 27 originally occupied by 126. Use $j=1$ for a marked row and $j=0$ otherwise. No marks are needed in region 0 with suffix `N`. The [implementation](factors.py) may designate $n-72$ rows there too, with identical weights for both row types.

The compulsory lengths at 5 in thousandths and the individual lengths at 7 and 11 are

```math
L=208+240[z=0]+200[q=1]+40[q\equiv k\bmod 2]
  +200[z=1,\ q\equiv h\bmod 2]+200[z=0,\ j=1,\ \mathrm{suffix}=0],
```

```math
b=(z(1+j)+[q\equiv0\bmod2])/7,\qquad c=(1+z)/11.
```

The terms at 5 use 10, 250, 30, 150, 40, 100, 60 and possibly 270. At 7 use 42, 126 and 28, and at 11 use 22 and 66.

## Reducing the mixed prices on one quarter

On quarter 1 in region 0, 40 covers both 70 and 210. In region 1 it covers 70. Remove those requirements there. The individual conditions at 5 counted in $L$ do not include either removed label. In every retained row, the resulting binary support of each affected label occupies three quarters.

For the [mixed upper bound](../loss0100/README.md#a-sharper-comparison), the initial interval argument requires only the length of each support. This follows by telescoping the increasing supermodular upper bound, so the support can be a union of cylinders. In particular it need not be a single class. The affected labels are all present on the inner half, present together on one half of exact binary rank one and absent on the other half of that rank. Every other mixed label is constant in the binary direction on exact rank one after compression. Consequently one can **average two ordinary price vectors in the same order**, either retaining the original binary depths or raising the affected depths from one to two. The average is exact before rounding. The 210 entry in region 1 is unused.

For the rank-zero correction at 5, put $\gamma_p=1/(1-\delta_p)$ for the cap $\delta_p$ and write $v_p=\gamma_p/p$, $\alpha_p=1-v_p$. Use the discount $H_p(w)=\min(\alpha_p,\gamma_p(w-\delta_p)_+)$ with $p=5,w=L/1000$. The coefficient it subtracts multiplies only the cost on labels prime to 5. This cost is constant on the two halves of exact binary rank one, since 70 and 210 both involve 5. The [marked-row comparison](../chain270Z/README.md#counting-the-rows-of-270) therefore applies unchanged. The [calculation](bands.py) sorts the discounts increasingly within each row and takes minima of prefix sums over the orientations for the inner 27 rows and all $n$ rows. It may relabel the quarter of 40 to zero in this calculation because only the lengths at 5 enter. Use the smallest physical discount for unlisted labels prime to 5. The other unlisted charges are unchanged.

## Physical high and pure bounds

Use the [simultaneous pair bounds](../strong250/README.md#three-discounts-at-once) and [common-digit argument](../more198Z/README.md#the-common-digit-at-five). At 5 the available number of digits off $G$ is at most

$$
e=2+[z=1,\ q\not\equiv h\pmod2].
$$

In region 0 the digits of 10 and 30 are distinct and both differ from $G$. In region 1 use 10, and also 60 in its half. The private point at 60 forces it to differ from 10 modulo 5, and [the two private halves](../half70L/README.md) separate it from $G$.

Put

```math
U=1-H_5(L/1000),\quad V=1-H_7(b),\quad W=1-H_{11}(c),
\quad V'=1-H_7(b+(2-z)/7),\quad M=\min(U,e v_5).
```

Off the quarter of 40, the conditions on $G$ add two individual requirements at 7 in region 0 and one in region 1. At rank zero of 7 split the upper width into $V'-v_7$ everywhere and $V-V'$ off $G$. Apply the initial interval bound at 5 separately, with upper masses $U,M$ respectively and identical positive-depth bounds. The saving at joint rank zero of 5 and 7 is $B=(U-M)(V-V')$. **On the omitted quarter $B=0$**, since $L/1000\ge1-e/5$ there, giving $U\le e v_5$. Thus the same formula works on this quarter even with both extra requirements dropped.

The pure factor is $(UV-B)W$. For the high comparison take the product of the three relative factors, one for a positive rank and $(Y_p-v_p)/\alpha_p$ at rank zero, where $(Y_5,Y_7,Y_{11})=(U,V,W)$. When the ranks of 5 and 7 both vanish subtract $B/(\alpha_5\alpha_7)$ from their product before applying the factor for 11. A zero denominator occurs only at a zero reference weight after the cap adjustment. Use relative factor one there and omit the correction. The actual joint zero width is nonnegative since it equals

$$
(U-v_5)(V'-v_7)+(M-v_5)(V-V').
$$

## Bounding the high weights by prefix sums

Fix the three rank indicators at 5, 7 and 11. For an orientation $(h,k)$ sort the four high weights in each row decreasingly. The weight on a marked cell is at most that on the corresponding unmarked cell. In region 0 this follows from decreasing $U$, using the displayed nonnegative width formula. In region 1 it follows from decreasing $V,V'$, since the width may also be written $(U-M)(V'-v_7)+(M-v_5)(V-v_7)$. The same ordering holds on the pure factors. Thus in the [weighted compression](../rows180/README.md#from-physical-positions-to-prices) the inner 27 rows can all use the unmarked weights.

Take the first $m=1,2,4$ sorted quarters. For the unmarked row and the mean of all $n$ rows separately, let $P_m$ be the **maximum over orientations of the sum** of these $m$ entries. From each of the two sets of maxima form the vector

$$
((P_4-P_2)/2,\ P_2-P_1,\ P_1,\ P_1)
$$

in order of binary ranks $1,2,3,\ge4$. Denote the two vectors by $I,M_{\ast}$ respectively. Use $I$ at ternary ranks at least two and $(nM_{\ast}-27I)/(n-27)$ at ternary rank one. This rule controls the sum on each upper rectangle of ranks. A binary prefix either lies in the first quarter or comprises two or four quarters. A ternary prefix either lies in the inner 27 rows or comprises all $n$ rows. The weights on each strip are checked to lie in $[0,1]$.

To see why these rectangle bounds suffice, condition on the other ranks. The high cost on compressed binary and ternary ranks is increasing and supermodular by the [mixed difference argument](../trim162/README.md#improving-the-high-cost-on-partial-rows). It is therefore a nonnegative linear combination of indicators of upper rectangles. Applying the prefix bound to each term proves the inequality before the high charges are pooled. This preserves the common reference table and its error allowance.

For a pure label use the corresponding maximum mean $P_m/m$ with $m=4,2,1$ at binary depth $1,2,\ge3$ respectively, computed from the pure factors. Use the unmarked row if $9$ divides the modulus. Otherwise its binary cylinder has the same width on all retained rows, so use the all-row mean. Both small regions keep their original prices.

## Verification

The [integer calculation](replay.txt) uses the Note 25 price helper and directed rounding on the strips. The [signed calculation](confirm.txt) combines signed events before rounding each of the two price vectors. These different mixed kernels share the regional summation and high prices. The [audit](audit.txt) independently reconstructs the physical bounds, explicitly omitting the target conditions on quarter 1. It checks 27,648 high, 3,456 mixed and 3,456 pure prefix inequalities and accounts for all 8,192 nominal assignments of the six geometry coordinates and 270.

The 70 files contain 2,778 regional tests. Their minimum normalized floors are 525855479 and 525855480 units of $10^{-15}$, both in `335D-N`. These positive margins contradict the comparison required for a cover and prove the conditional theorem.

Use the [external inputs](../choice389/README.md#replay) and the [optional accelerators](../col88/README.md#reproduction). Omitting the last option of the price command selects the slower Python event kernel.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2 --fast
python3 -Bu check.py "$NOTE25" "$UPDATE" 2 --signed
python3 -B audit.py
~~~
