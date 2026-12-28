# A restriction on 198 and 270 in the word 0101000

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional statement

Assume the [frame, twelve pairs and external estimates](../trim88/README.md#conditional-theorem). This calculation concerns only `0101000` in [geometry 555T](../columns1100/README.md#simultaneous-rows-and-columns) with 150 in region 0 and 100 and 250 on the large parity. In this word 30 and 66 are in $R_0$, while 42 and 60 are in $R_1$. The classes at 10, 22, 28, 40, 70 and 88 pay in both large regions. The additional hypotheses on the geometry and 100, 150 and 250 are essential to the scope of this result.

**The classes at 198 and 270 must occur in $R_0$ and have private points. The residues of 40 and 60 must agree modulo 4.** In particular 198 must differ from 66 modulo 66 and 270 must differ from 30 modulo 30.

The first two symbols after the hyphen are the regions of 198 and 270. A digit means that large region, `S` allows both small regions, `X` means outside region 0, and `J` imposes no restriction. The last symbol is `0` for coincident halves of 40 and 60, `1` for opposite halves or `J` for either. The [seven certificates](replay.txt) leave only `000` out of the 32 combinations. A missing class may always be given a nominal small destination. Applying the same argument after deletion rules out redundancy. The labels of 198 and 270 remain among the 517 mixed charges.

## One ternary row in nine

Use the [joint discount at five](../joint0003/README.md#the-binary-calculation), but account for 60 in region 1. Within each full large region number the four binary quarters by their low bits, placing 40 on quarter 0. Write $s,h$ for the halves of 60 and 100. In units of $1/1000$ the lower bound on the sum of singleton lengths in quarter $j$ is

```math
L_j = 200(2-z + [j=0] + [z=1][j\bmod2=s])
 +40([z=0]+[j\bmod2=h])+8.
```

When a branch fixes 270 in this region, one ninth of the ternary rows use $L'_j=L_j+200$, since $270=2\cdot3^3\cdot5$. Otherwise set $L'=L$. The largest possible values are 888 and 848 in regions 0 and 1. The excess over 1000 calculated in the code is therefore zero. Truncation at 800 still matters.

At cap $d/1000$ use $H(L)=(\min(800,L)-d)_+/(1000-d)$. For each allowed $s,h$ sort the values of $H(L_j)$ increasingly to obtain $u$, and those of $H(L'_j)$ to obtain $v$. Since $v\ge u$ entrywise, the [level set compression](../loss0100/README.md#sorting-the-discount) on the two axes puts $u$ on the inner eight ninths and $v$ on the outer ninth. The latter is contained in the strip of exact ternary rank 1, the outer two thirds. The mean discount vector over all rows is $w=(8u+v)/9$.

For either $u$ or $w$ let $P_k$ be the minimum sum of the first $k$ entries over allowed orientations, for $k=1,2,4$. In order of increasing binary ranks $1,2,3,\ge4$ form the vector

```math
((P_4-P_2)/2,\ P_2-P_1,\ P_1,\ P_1).
```

Call these vectors $B$ and $G$ respectively. Use $B$ on ternary ranks $b\ge2$ and $(3G-B)/2$ on $b=1$. The [calculation](sieve.py) checks that the discounts used lie in $[0,(800-d)/(1000-d)]$. For the saving comparison let $C_{ab}$ be the rank-zero term of the high or low cost at the two ranks. This is nonnegative, increasing and supermodular before telescoping. Thus it is a nonnegative sum of upper rectangle indicators $[a\ge i][b\ge j]$ by two successive finite differences. For any one of these rectangles the proposed integrated discount is at most the actual one. The rows use the prefix minima for $w$ when $j=1$ and those for $u$ otherwise. The binary prefix has two or four quarters or lies in the innermost quarter. This proves the saving for each $C$. Apply this to the actual mixed sublist before telescoping the resulting comparison with constant discounts in the rank cells.

For pure labels take $P_k/k$ from $w$ if $9\nmid m$ and from $u$ otherwise. Here $k=4,2,1$ for binary valuations $1,2,\ge3$. The binary cylinder covers a fixed fraction in each compatible row, and its mean discount is at least the mean of the corresponding lowest entries. When $9\nmid m$, every row in the region is compatible, so the two contributions have weights $8/9$ and $1/9$. Use $P_1$ from $u$ for unlisted labels prime to 5.

## Further restrictions in the remaining case

Use the [binary quarter comparison](../quarter66/README.md) with the placements above and 198 and 270 in region 0. This time ignore the extra length of 270. In the formula for $A_q$ use $200[z=1,\ q\equiv h\pmod2]$ for 60 and retain $240[z=0]$ for 30 and 150. The low and high comparisons, including the pointwise lower bound for pure labels of larger binary valuation, are unchanged otherwise.

Normalize 28 to 0 modulo 4 on the transformed large parity and 40 to $2s$ modulo 8, $s=0,1$. In the [second set of seven files](quarters/replay.txt) the first three digits give $s$, the half of 60 (already equal to $s$) and the half of 100. The fourth digit is 0 for 66. The fifth gives the quarter of 88, where `E` admits 0 and 2. The sixth gives the region of 180. A `J` leaves that choice unrestricted. The [enumeration](quarters.py) leaves only four of 64 assignments. These have $s=1$, the half of 100 equal to 1, the quarter of 88 equal to 0 or 2, and 180 in 0 or 1.

Consequently, **40, 60 and 100 agree modulo 4, while 28 and 88 agree in the opposite half. The class at 180 is in a large region and has a private point.** Agreement modulo 4 is preserved by undoing the normalization. An absent or redundant 180 could have been placed on the small parity. Both 88 and 100 also have private points, since a redundant one could be shifted to the opposite half without changing the branch assumptions. This result leaves the four assignments open and does not settle the word in other geometries.

## Reproduction

The first calculation uses the [ordinary rational kernel](confirm.txt) and the [Note 25 accelerator](replay.txt) for 250 orders. Their minimum normalized margins in units of $10^{-15}$ are 1948464124 and 1948464123. For the further restrictions the [integer](quarters/replay.txt) and [rational](quarters/confirm.txt) calculations give 972126512 and 972126513. Use the [same two external directories](../choice389/README.md#replay). In the last two commands `--fast` is optional. With `--confirm` it selects the [separate mixed accelerator](../loss0100/FAST.md).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 5
python3 -Bu check.py "$NOTE25" "$UPDATE" 1 --fast
python3 -Bu quarters.py "$NOTE25" "$UPDATE" --fast
python3 -Bu quarters.py "$NOTE25" "$UPDATE" --confirm --fast
~~~
