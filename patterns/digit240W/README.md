# The digit of 240 when 40 and 150 agree modulo 5

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the same hypotheses as for the placement of 240](../zone240W/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `101`, take 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. Suppose 40 and 150 agree modulo 5.

**The classes at 70, 210, 240 and 270 all agree modulo 5.**

## The five digits

Use the [seven candidate triples](../choices101W/README.md#proof). Write $d_m$ for the residue of the class at modulus $m$ reduced modulo 5. The four digits $d_{10},d_{30},W=d_{60},F=d_{150}$ are distinct. Denote the fifth by $U$. Since $d_{40}=F$, the only possible triple $(G,d_{40},d_{100})$, where $G=d_{70}=d_{210}$, is $(U,F,W)$. Indeed $G$ differs from $F$, and quarter 1 is missing from the first witness set because 40 covers 150 there. Thus [100 avoids the digit of 70](../end100W/README.md), as well as [the digit of 40](../cross40W/README.md) and [the digits of 10 and 30](../close111/README.md). Also [270 uses the common digit](../left150W/README.md).

By [the placement of 240](../zone240W/README.md), 240 has a private point in $R_0$. Its digit differs from those of 10 and 30. Suppose $d_{240}\ne G$. Use $x=2t$ in [transformed coordinates](../routes389/README.md#proof), with 28 on the even half of $t$ and 40 on quarter 1. On the eighth of 240 we can remove one additional lift modulo 25 in $R_0$.

* On the even half, 60 rules out $W$, so 240 uses $F$ and covers 150.
* In quarter 1, 40 rules out $F$, so 240 uses $W$ and covers 100.
* In quarter 3, 240 covers either 150 or 100 according as it uses $F$ or $W$. In either case one lift is covered.

This removal is in addition to the omission of 150 throughout quarter 1, and is disjoint from that omission.

## Representatives

Each tag starts with the quarter $q$ of 88 followed by the eighth $e$ of 240. Normalize $q$ to 0, 1 or 3 as before. In all cases take sibling odd eighths 1 and 5 to representative 1, and 3 and 7 to 3, transporting descendants.

* For $q=0$, the even eighths have representatives 0 and 2, using permutations within each quarter.
* For $q=1$, all even eighths have representative 0 since we can also exchange the two even quarters.
* For $q=3$, use [the position of 336](../ninth150W/README.md) and permute the two even quarters and their respective pairs of eighths to take 336 to eighth 0 in $R_1$. The even eighths of 240 now have representatives 0, 4 and 2, interchanging 2 and 6 if needed. The third character of the tag is the ninth of 378. As in [the comparison at 396](../more150W/README.md), representatives 0 and 1 suffice.

## Coefficients and prices

Retain the prices and restrictions used to [locate 240](../zone240W/README.md#coefficients-and-prices), with 240 now in $R_0$ at the indicated eighth. In $R_1$ keep the same marks of 70, 210 and 330 and the joint credit. Use 336 and 378 in the counts at 7 only for $q=3$, retaining at most four individual columns for these bounds and their credit. No count for 198 is needed. In $R_0$ retain [the ninth cut of 70](../ninth150W/README.md) with its mixed interpolation. Put 270 on ninth 0. For the nominal length $a$ and total reduction $s$ at 5 in thousandths, use

```math
\begin{aligned}
a &=448+40[t\text{ odd}]+200[t\bmod4=1]+200[t\text{ even}]
   +200[j=0]+200[t\bmod8=e],\\[2pt]
s &=40[t\bmod4=1]+40[t\bmod8=e].
\end{aligned}
```

Write $a'=a-s$. Keep the full nominal singleton inputs for mixed prices and use the credit

```math
\frac{(a-d)_+-(\min(a',1000)-d)_+}{1000-d}
```

at cap $d/1000$. This is the [singleton saving](../left60W/README.md#physical-counts-and-prices) when $a'\le1000$. At $a'=1008$ the numerator is just the [nominal excess over 1000](../roofFV/README.md#application-to-trial-f), either 48 or 88. This pays for zero selected measure, so take zero high and pure coefficients there. Use $\min(a',800)$ in the compressed discount at 5.

At $a'=808$ or $848$ use the high and pure bounds first at 800, then multiply only the pure coefficient by $(1000-a')/200$. The [mass bound](../left112T/README.md#a-smaller-pure-coefficient-and-a-zero-measure) changes from $v=200/(1000-d)$ to $M=(1000-a')/(1000-d)$. At 848 no mark remains. At 808 the only mark is 70 and its enlarged event fills the selected measure since $d<800$ and the event has capacity $v$. Hence the indicated scaling holds.

All 17 margins are positive. This excludes every digit of 240 other than $G$.

## Verification

The [verifier](check.py) uses [twelve lists](weights.gz) on 2,503 regional tests per mode, 660 grouped. The least margin at scale $10^{-15}$ occurs at `331` and equals 6825435926 in [fast mode](fast.txt) and 6825435927 in [signed mode](signed.txt). The [audit](audit.py) checks [31,104 nominal positions, 535,024 address projections and 55,242 physical cells](audit.txt) with multiplicity. The [price review](review.py) independently integrates the mixed prices of both large regions. Use [the same external files and evaluators](../same60W/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
