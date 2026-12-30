# Locating 600 when 270 lies with 42 and 70 agrees with 60 modulo 5

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements for a proper first witness set](../batch111/README.md#conditional-theorem) in `0100100`, `555T`, orientation `111`. Suppose 270 is in the region $R_1$ of 42 and the common digit $G$ of 70 and 210 at 5 is that of 60.

**600 lies in the region of 30 or that of 42.**

## Proof

Suppose 600 is absent or exterior. Use [the same mixed restrictions as for the exterior test](../pair600V/README.md#proof) with two changes. Put 270 in region 1 by hypothesis and 330 in region 1 by [that result](../pair600V/README.md) or by [the stronger placement](../place330V/README.md). Their transformed residues modulo 6 are both 4. In particular 420 still ranges over both halves in both regions.

Write each tag as the first witness set $A$, the quarter $r$ of 88 and a field `60xp`. Use the [seven choices](../batch111/README.md#seven-domains) of $A,r$.

* For $r=0,1$ use `6089`. Neither 112 nor 198 is restricted further.
* Otherwise use `6083` when 198 is absent or outside region 1. Its transformed residue is anything other than 4 modulo 6.
* In the remaining case use `60x1`, with 198 at 4 modulo 6. For 112 even or absent use $x=9$ and an odd transformed residue. For odd 112 use $x=0,1,2,3$ and transformed residue $2x$ modulo 16. The exchange of the two eighths inside the same quarter transports all finer addresses. For `012` with $r=3$ also identify $x=2$ with 0 by exchanging the two even quarters.

Take [the comparison with 70 removed on the retained odd eighths](../proper270T/README.md#when-the-common-digit-is-the-digit-of-60). Apply the same mixed support rule for 70, including depth three on the odd half in region 0 for `012`. Keep the same marks of 210 and 330 in region 1. In region 0 on quarter 1 the length 888 in thousandths gives the same factor $112/200$ for the pure term. For the other lengths use the ordinary bounds. Do not mark 280 or 420.

In region 1, with 126 on third 0, write $y$ for the ninth of 270, $h$ for the third of 198 when `p=1` and $v$ for the ninth of 378. For each binary eighth $t$ and ternary ninth $j$ make the following changes to the physical counts.

* Add 200 thousandths to the length at 5 in region 1 when $j=y$.
* Add one compulsory singleton at 11 in region 1 for `p=1` when $j\bmod3=h$.
* Count 112 on $t=x$ in both regions only for $x=0,2$. As before use at most four compulsory singletons at 7. The contribution from 378 in region 1 is on $j=v$.

Normalize $y$ to 0 or 1 using permutations of thirds preserving 0 and of ninths within thirds. When $h$ is used take all three possibilities, identifying 2 with 1 if $y=0$. Given these choices, the distinct possibilities for $v$ are represented by $0,1,2,y+3$. The last is a different ninth of the same third as 270. No third or ninth of these three labels is fixed in the mixed prices.

The sorted discounts at 5 are independent of these choices since only the ninth of 270 distinguishes the nine rows at 5. Take the upper bounds for each high and pure term and the lower bound for credit over the joint choices. All 21 margins are positive. This excludes every exterior address and absence.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 1,797 regional tests, 465 grouped. The minimum floor in units of $10^{-15}$ occurs at `013-3-6021` and is 996,987,367 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.py) checks the orbits of all raw ternary positions, recomputes the sorted bounds with all nine positions of 378 and all applicable thirds of 198, and verifies the 660,912 projected addresses, physical profiles and grouped prices. See [the audit transcript](audit.txt).

Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
