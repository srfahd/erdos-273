# Locating the half of 240 when 270 lies with 30

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements for a proper first witness set](../proper111/README.md#conditional-theorem). In particular we are in `0100100`, `555T`, orientation `111`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6.

**If 270 lies in $R_0$, then 240 agrees with 30 modulo 6 and with 28 modulo 4.**

## Proof

By [the regional comparison](../right240V/README.md), 240 lies in $R_0$. Suppose it is on the half of 60. Use the [two remaining domains](../quarter88V/README.md) `012-3` and `013-3`. Thus 88 is on quarter 3, and 180 is in $R_0$ on the half of 28. We allow 336 in both regions on that half.

Use the [positions and notation](../low88V/README.md#positions) for 270 on ninth zero in $R_0$, in digit case `D` or `F`, with 180 on third $h=0,1$. In $R_1$ put 126 on third 0 and write $r,s$ for the thirds of 198 and 396 respectively. Let $x$ be the binary eighth of 240. Inside a quarter its two eighths can be interchanged along with all their descendants. Where 112 also has a specified eighth $e$, its half is opposite to that of 240, so the two interchanges can be made independently. Take $x=1,3$ and $e=0,2$. At 240 impose transformed residue 0 modulo 6 and $2x$ modulo 16. Use the mixed addresses of [the quarter 2 comparison](../quarter2V/README.md), changing the transformed residue of 88 to 6 modulo 8.

The suffix after the digit case and $h$ specifies which physical information to use.

| $x$ | Suffixes | Half of 396 | Thirds in $R_1$ |
|---|---|---|---|
| 1 | `88A` | Unspecified | All, ignoring $s$ |
| 3 | `80C` | 0 | All of $0,r,s$ distinct |
| 3 | `80H` | 0 | At least two of $0,r,s$ equal |
| 3 | `81B` in `D`, `01B` and `21B` in `F` | 1 | $r=s$ |
| 3 | `01C` and `21C` | 1 | All of $0,r,s$ distinct |
| 3 | `01D` and `21D` | 1 | $r\ne s$ and one zero |

The first digit is $e$, with 8 meaning only the half is prescribed. As in [the earlier physical bounds](../low88V/README.md#physical-bounds), take the extrema over ternary positions after a simultaneous permutation of thirds and of ninths inside each third. These choices exhaust both possible halves of 396 and all its coincidences with 126 and 198. There are $2\cdot2\cdot(8+9)=68$ comparisons.

### The extra row

On binary eighth $t$ and ternary ninth $j$ in $R_0$, add $200[t=x]$ to the length in thousandths at 5, since $240=16\cdot3\cdot5$. Keep all the previous reductions on ninth zero. In `D` on quarter 1 remove the repeated row of 270. In `F` outside quarter 1 remove the lifts of 100 and 150 wherever counted. Write $a$ for the shortened length in thousandths and $u$ for the reduction. Use the ordinary capped discount, keep nominal mixed prefixes and add the credit
```math
\frac{(a+u-d)_+-(a-d)_+}{1000-d}
```
at cap $d/1000$. On even eighths the physical bounds are unchanged, including the ordinary pure coefficient above 800. On odd eighths there is no compulsory singleton at 7 and at most one mark at 7. As in [the selected mass bound](../left112T/README.md#a-smaller-pure-coefficient-and-a-zero-measure), for $800<a<1000$ multiply the ordinary pure bound by $(1000-a)/200$. For $a\ge1000$ the selected mass is zero. The [zero measure calculation](../rows180/README.md#the-physical-lengths) uses the sum of singleton lengths with multiplicity, even when original rows coincide. Set all pure and high coefficients to zero and include the ordinary singleton excess $(a-1000)/(1000-d)$ in addition to the credit above.

In particular, on eighth $x=3$ in the missing quarter of `012` the possible pairs $(a,u)$ are $(848,0)$ off ninth zero and $(1048,0)$ or $(1008,40)$ on it. In the latter two cases the five active rows 10, 30, 60, 240 and 270 can cover all digits locally. Keep 10, 30 and 60 on their distinct digits, assign 270 the digit of 40 in `D` or of 100 in `F`, and use the remaining digit for 240. This is a [local choice on the fibre](../cellGrid/README.md#local-replacement), possible regardless of the initial digit in `D`. In `F` the digit of 270 contains both lifts, but only 100 contributes a saving since the nominal list already omits 150 there. Keep the mark of 70 in this missing quarter. On the other eighths the [ordinary argument for the missing quarter](../place336V/README.md#a-second-deletion-in-the-missing-quarter) still applies.

Use [the correction at 462](../charge462V/README.md) in $R_1$ and [the weighted alternative](../fifth180V/weighted3.md) in region 3. In $R_0$ the extra row can separate the two deepest binary ranks. Keep [four ranks in each band](../spot240/README.md#comparison) before calculating mixed prices. All 68 margins are positive. Thus 240 cannot be on the half of 60.

## Verification

The [verifier](check.py) uses [25 lists of integer weights](weights.gz). Counting multiplicity, the 9,276 regional tests include 1,542 grouped tests. The smallest lower bounds in units of $10^{-15}$ are 435,639,305 in [fast](fast.txt) and 435,639,306 in [signed](signed.txt) arithmetic, both in `012-3-D081B`.

The [audit](audit.py) checks transport, physical counts, rank sorting, the credit for 462 and the mixed prefixes. See [the transcript](audit.txt). A [separate check](reviewHalf240.py) verifies [4,896 cells and 171 coefficient evaluations](reviewHalf240.txt) for the new row. Another [check of four ranks](reviewFour.py) compares [47,564 increments](reviewFour.txt) for the 92 distinct requests with unequal final strips. Every fast charge is at least its signed counterpart.

Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
python3 -B reviewHalf240.py | diff -u reviewHalf240.txt -
python3 -B reviewFour.py "$NOTE25" "$UPDATE" --signed | diff -u reviewFour.txt -
~~~
