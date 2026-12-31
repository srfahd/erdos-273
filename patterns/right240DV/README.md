# Locating 240 when 198 lies outside the progression of 42

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the four-placement theorem](../fourOddDV/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose 198 is absent or outside $R_1$.

**The class at 240 lies in $R_0$.**

## Position reductions

Use [the four placements](../fourOddDV/README.md), [the locations of 198 and 396](../zone198DV/README.md), [the restrictions on 352 and 400](../quarter55DV/README.md) and [the height and union comparisons](../height55DV/README.md). Then 88 and 352 have transformed quarter 0, the eighth $i$ of 112 is 0 or 2 and the third of 378 agrees with the third of 126. The classes at 198 and 396 lie in transformed region 5. We only need the parity restriction on 400.

Suppose 240 lies in $R_1$. Retain the eight prefixes `0dLi` for $d$ in B, C, D, F. On the large parity use the transformed coordinate $x=2t$ and on $R_1$ take $x\equiv1+3j\bmod27$. Put 126 on third 0. For the final four characters `esiu` use, in order, the eighth of 240, the sixteenth of 352, the eighth of 336 and the ninth of 378. A 9 means the corresponding position is left free within its prior restrictions and the class is unmarked.

* Exchange sibling eighths in a quarter not containing 112 whenever necessary. If $i=0$ the representatives for 240 are $0,1,2,3,4$. If $i=2$ they are $0,1,2,3,6$. For an eighth different from 1 append `999` after the eighth.
* For eighth 1, use sixteenth 0 or 4 for 352 when $i=0$, by exchanging sibling sixteenths. There is then no mark at 336. When $i=2$, exchange the eighths within quarter 0 and then the sibling sixteenths if needed to place 352 on sixteenth 0. Keep all four even eighths for 336 in this case.
* Still in eighth 1, for B put 378 on ninth 0 or 3, preserving ninth 0 of 270. For C, D and F put 378 on ninth 0. This only uses sibling ninths in third 0, whereas 270 in C lies in a different third and 270 in D and F lies in $R_0$.

Each exchange transports all finer descendants. None changes quarter 1 of 40, the locations of 88 and 112, or the prescribed halves and progressions. The count is $8\cdot4+(2+4)(2+1+1+1)=62$ comparisons.

## Physical counts and prices

Retain the [comparison with 330, 378 and 462](../zone198DV/README.md#the-ninth-of-378), with the prior price restrictions. In particular 280 is on the half of 28 and 336 is in $R_1$ on that half. Restrict prices at 240 to $R_1$ and the specified eighth, at 400 to even transformed parity and at 198 and 396 to region 5. At 352 use $x\equiv0\bmod8$ if unmarked. For marked 352 and 336 require the position projected modulo $\gcd(144,m)$, which retains the eighth in both cases. Continue using all price addresses in $R_1$ at 378.

Mark 352, when specified, as one individual condition at 11 in the given sixteenth of both progressions. Leave all other counts and credits in $R_0$ unchanged. In $R_1$ use the following modifications.

* Increase the individual length at 5 by 200 thousandths in the specified eighth of 240 if the result is at most 648. The only omitted increase would give 848 in eighth 1 on the ninth of 270 in B or C.
* Add the indicated individual conditions at 7 for 336 and 378, ignoring any unmarked label. When the total reaches six, omit the sixth condition from this physical count. Apply [the five-condition rule](../thirdX/README.md#counting-the-fifth-individual-condition-at-7) to the resulting count $b$. Thus only the high and pure bounds reduce the grouped multiplicity to $\min(2,6-b)$. Keep multiplicity two for 70 and 210 in the mixed saving with 330.

All omissions weaken the marked bounds and leave the full mixed charges in place. The [rectangle of 462](../markRightFV/README.md#the-rectangle-of-462) and the [clipped prices in quarter 1 of region 0](../small280V/README.md#clipping-on-quarter-1-of-region-0) are unchanged. All margins are positive. By [the odd residue and private point at 240](../right240X/README.md), the progression covered by 6 is impossible. The other large progression $R_0$ is therefore forced.

## Verification

The [verifier](check.py) uses [28 integer lists](weights.gz) on 5,443 regional tests per mode. It uses each B list also for C and each D list also for F, disregarding the last character in the list index. Recompute the physical counts and prices for each tag. Divide the base and credit separately by total regional weight, round each down in units of $10^{-15}$ and sum. The smallest final floor is 669656161 at `0DL01490` in both [fast](fast.txt) and [signed](signed.txt) arithmetic.

The [audit](audit.py) checks [3,072 raw positions, 1,951,264 projected addresses and 99,324 physical cells](audit.txt) with multiplicity. The [direct integration](review.py) checks [86,856 mixed prices for 168 distinct clipped tests](review.txt).

Reproduce [the previous comparison](../height55DV/README.md#verification) first. Use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
