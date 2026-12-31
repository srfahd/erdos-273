# The half of 88 if 112 is even and 270 lies with 30

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates in the restoration theorem](../restore112DV/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose 112 has even residue.

**If 270 lies in $R_0$, then 88 lies on the half of 28.**

The tags for this location are `0DL9`, `0FL9`, `3DL9` and `3FL9` after [excluding quarter 1 of 88](../restore112DV/README.md). The first two give the desired conclusion. By [the eighth test at 336](../slot336DV/README.md), `3FL9` is excluded. It remains to exclude `3DL9`.

## Physical counts for 3D

Use stage S of [the restoration comparison](../restore112DV/README.md#three-comparisons) and its conclusion that 432, 576 and 1152 are on the small parity. Impose this parity in the price maxima. Keep all other restrictions, orders, marks and credits except as indicated below. In particular keep the original comparison in $R_0$ including the clipped prefix, the deletion of 270 in quarter 1 and its singleton credit. Use [the required placements in the other progression](../even112DV/README.md#six-simultaneous-requirements).

On $R_1$ write $x=2t$ with $x\equiv1+3j\bmod27$. Normalize the eighth of 336 to 0 by exchanging the two even quarters if necessary and then exchanging their two sibling eighths in quarter 0 if necessary. Transport all descendants together. These exchanges fix quarters 1 and 3 of 40 and 88, preserve the two halves and do not act on the small parity. Restrict 336 to $x\equiv0\bmod16$ in $R_1$. Let $h$ be the third of 198 and let $u$ be the third of 378. Within third $u$ permute the ninths so that 378 occupies $j=u$. This preserves the thirds, including that of 126, and all placements in $R_0$. For 198 and 378 the prices may still use all their allowed addresses in $R_1$.

Append $h,u\in\lbrace0,1,2\rbrace$ to the tag. Mark 336, 378 and 198 in the individual counts at 7 and 11. Thus

```math
\begin{aligned}
b&=1+[t\equiv0\bmod2]+[j\equiv0\bmod3]+[t\equiv0\bmod8]+[j=u],\\[2pt]
c&=2+[t\equiv3\bmod4]+[j\equiv h\bmod3].
\end{aligned}
```

Keep the full mixed prices. Use [the five-condition comparison](../thirdX/README.md#counting-the-fifth-individual-condition-at-7) with these counts. In particular the grouped targets 70 and 210 have multiplicity two in the mixed comparison. Only for the high and pure terms use effective multiplicity $\min(2,6-b)$ on their enlarged event. Retain the rectangle of 462 and the event for 330 at 11.

## Increments for arbitrary powers

Here is a version of [the additional mixed saving](../extraDKX/README.md#additional-saving-before-compression) that also handles increments crossing a cap. Work on one physical cell in $R_1$ and use the same hypotheses as in that saving, with $a$ the compulsory individual length at 5. We only need $a\le4/5$. Let $\gamma_p=(1-\delta_p)^{-1}$ for caps $\delta_p$. Define

```math
\begin{aligned}
B(x)&=\gamma_7\big((b+x)/7-\delta_7\big)_+,&
C(x)&=\gamma_{11}\big((c+x)/11-\delta_{11}\big)_+,\\[2pt]
v&=\gamma_5/5,&
U&=\min(1,\gamma_5(1-a)),\\[2pt]
W&=\gamma_5\left(1/5-\min(4/25,(\delta_5-a)_+)\right).
\end{aligned}
```

Thus $v/5\le W\le v\le U$. Use the initial comparison intervals of [the mixed intersection argument](../six/events.md#mixed-intersection-term). The pre-existing deduction per cell is

```math
C(0)\left(UB(0)+W(B(2)-B(0))\right)+B(0)v(C(1)-C(0)).
```

For an extra active label of low part $5^d7^k$ or $5^d11^k$, with $d,k\ge1$, let $w$ be a guaranteed length of its initial comparison interval. Use $\gamma_5/5^d$ except for exact type $5\cdot7$, for which use $W$. Indeed only this last type is subject to [target suppression](../rederive339/README.md#singleton-loss-and-spare-capacity) and its length after suppression is at least $W$. These statements concern the intervals of upper bounds in the comparison. Coincidences between actual digits at 5 do not affect them.

Write $\Delta_r B(x)=B(x+r)-B(x)$, and likewise for $C$. At 7 put $r=7^{1-k}$ and $p=\min(w,W)$. The extra deduction is

```math
C(0)\left(p\Delta_r B(2)+(w-p)\Delta_r B(0)\right).
```

At 11 put $r=11^{1-k}$. The extra deduction is

```math
B(0)w\Delta_r C(1).
```

Indeed on $[0,W]$ both targets at 7 already contribute, and on $[0,v]$ the target at 11 already contributes. On each interval the increments are nonnegative and increasing with the starting count by convexity. Hence each increment computed against these original counts is a lower bound even after every preceding extra label has been added. All such deductions can be applied simultaneously. This uses the untruncated functions throughout the mixed comparison, even if a sum of individual lengths exceeds one. It leaves the high and pure bounds unchanged.

## Address charges

Use these increments for the following labels.

| Label | Low part | Length $w$ | Support within $R_1$ when compatible |
|---|---|---|---|
| 490 | $5\cdot7^2$ | $v$ | Whole progression |
| 990 | $5\cdot11$ | $v$ | One third |
| 1050 | $5^2\cdot7$ | $v/5$ | Whole progression |
| 1470 | $5\cdot7^2$ | $v$ | Whole progression |
| 4950 | $5^2\cdot11$ | $v/5$ | One third |

Use [the address correction](../extraDKX/README.md#correcting-each-price-at-its-actual-address) for each label $m$. Take zero deduction at any address $r$ with $r\not\equiv4\bmod\gcd(m,6)$. Else sum the deductions on the stated support intersected with each test, using its weight divided by 864 per sixteenth and ninth. For 990 and 4950 minimize over the three choices of third after summing over tests. Subtract the accumulated deduction at each address from its cumulative price before maximizing. Include zero in each maximum to allow absence. No hypothesis on the presence of these five classes is needed.

In all nine cases the sum of the base margin, the original mixed deduction and the five price improvements is positive. This excludes `3DL9` and proves the theorem.

## Verification

The [verifier](check.py) uses [one list](weights.gz) in all nine comparisons, with 1,179 regional tests per mode. Divide the base with the singleton credit, the mixed deduction and each price improvement separately by the total regional weight, round each down in units of $10^{-15}$ and sum. The smallest sum occurs at `3DL912` and `3DL921` and is 57569503 in [fast mode](fast.txt) and 57569504 in [signed mode](signed.txt).

The [audit](audit.py) checks [108 placements, 283,248 projected addresses and 30,456 physical cells](audit.txt) together with 2,304 direct integrations over all subsets of the extra labels. The [price review](review.py) checks [9,306 clipped prices](review.txt) with multiplicity.

Reproduce [the restoration calculation](../restore112DV/README.md#verification) and [the exclusion of 3F](../slot336DV/README.md#verification) first. Use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
