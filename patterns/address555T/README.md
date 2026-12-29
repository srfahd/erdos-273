# Excluding two binary configurations of 555T

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and [geometry `555T`](../loss0100/README.md#geometry). Let $a_m$ be the original residue at modulus $m$. Let $R_0,R_1$ be the progressions of 30 and 42 modulo 6 respectively. Assume 150 and 270 lie in $R_0$ and 126, 198, 210 and 330 in $R_1$. Assume 250 is odd. The residues at 40, 60 and 100 agree modulo 4 and differ from 28 modulo 4.

Suppose further that $a_{112}\equiv a_{40}+4\pmod8$. **Neither row of this table is possible.**

| Word | Additional conditions |
|---|---|
| `0100100` | 88 agrees with 112 modulo 8, and both 336 and 448 agree with 40 modulo 8. |
| `0101100` | 88 agrees with 28 modulo 4, and 352 agrees with 40 modulo 8. |

In particular both sets of binary positions in the [two previous partial realizations](../lift555T/README.md) are excluded, **even allowing the digits at 5, 7 and 11 to change**. The first row permits 336 in either large progression. Except for the placements in the hypotheses, the frame, word and geometry, all destinations are free. The argument retains the original periods of 100, 150 and 270. The [single](../clip555T/README.md), [intersection](../pair555T/README.md) and [double](../double555T/README.md) thinning results allow other addresses and give complementary restrictions.

## Comparison

Use the [previous coordinates](../clip555T/README.md#thinning-a-class). Put 28 on even $q$, 40 in quarter 1, 60 and 100 on odd $q$, 112 in eighth 3, 126 in third zero of region 1 and 270 in ninth zero of region 0. For the first row 88 is in quarter 3. For the second it is in an even quarter which can be normalized to 0. The order of the eighths within a quarter and the order of the even quarters are free. Write $s=0,1$ for the location of 60 and $t=3,0$ for the quarter of 88 in the two rows.

Take the [intersection comparison](../pair555T/README.md#prices), with physical widths

```math
\begin{aligned}
1000L={}&208+240[z=0]+40[q\text{ odd}]+200[q\equiv1\bmod4]\\[1pt]
 &+200[z=s,\ q\text{ odd}]+200[z=0,\ j=0],\\[1pt]
7b_0={}&[q\text{ even}]+[z=1]\big(1+[j\equiv0\bmod3]\big)+[q=3],\\[1pt]
11c_0={}&1+[z=1]+[q\equiv t\bmod4].
\end{aligned}
```

These count 10, 250, 30, 150, 100, 40, 60, 270 at 5, then 28, 42, 126, 112 at 7 and 22, 66, 88 at 11. For the [mixed saving](../pair555T/product.md) only, include 198 in its third of region 1. Minimize the integrated saving over its two possible relative positions, coinciding with 126 or in another third. Take $1+z$ targets from 70 and 210 and $z$ restrictions from 330 on the 11 side.

For the first row add the [excess correction](../clip555T/README.md#comparison) with 88 in place of 48, since $1000L=1088$ in region 0 on quarter 1 of ninth zero. The [intersection saving](../pair555T/product.md) leaves a nonnegative pair comparison, so the reduction of the singleton loss to its trivial upper bound of one remains available independently. For the second row include the [additional terms of 336, 396 and 448](../double555T/README.md#adding-several-credits), without 378 and without the further increment in $C$. Here $b_0\le 3/7$ because 112 is in the half opposite 28. Include the small regions at their ordinary prices.

The [checker](check.py) floors the original margin, the excess, the intersection term and each additional credit separately after normalization, in units of $10^{-15}$. Both the [Note 25](fast.txt) and [signed](signed.txt) mixed kernels give positive sums.

| Word | Tests | Note 25 | Signed kernel |
|---|---:|---:|---:|
| `0100100` | 122 | 8410111855 | 8410111855 |
| `0101100` | 82 | 2608001652 | 2608001653 |

The [direct check](direct.py) [reproduces the credits](direct.txt) by enumerating the physical period of 1,728 points. The [address audit](audit.py) checks the original hypotheses against both old assignments.

## Moving 112 to the other half

Keep the quarter of 88 fixed and move 112 to eighth zero in the half of 28. Repeat the two weighted comparisons with the new widths, physical intersection terms and common address of 112. Both sums become negative in [one kernel](transfer-fast.txt) and [the other](transfer-signed.txt). This only shows that these multipliers fail to give a contradiction there.

For each word there is a partial assignment with that change in the tested positions. The [first](0100100.json) and [second](0101100.json) assignments keep all 544 individual destinations and the thirteen original frame and deletion classes. Further residues may change. The [audit](audit.txt) checks all 557 distinct moduli, primality of their successors and a private point for every class against the entire list. In each assignment the private points of 100 meet both quarters of its half in both progressions. In the first assignment 150 and 270 each have private points in both halves. Thus neither the specified binary exclusion nor those deletions by lack of private points dispose of these configurations.

**Neither list covers the integers.** Their first nonnegative gaps are 9 and 11, respectively. They do not specify feasible high tables. Indeed the [27-row comparison](../wide555T/README.md) shows that the old high tables cannot be reused with these destinations.

The [quarter comparison](../grid555T/README.md) now excludes both new lists even with variable high tables and free digits at 5, 7 and 11.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay) and run here. The optional generator checks its deterministic construction against both saved lists.

~~~sh
python3 -B build.py
python3 -B audit.py | diff -u audit.txt -
python3 -B direct.py --signed | diff -u direct.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" --transfer | diff -u "transfer-$mode.txt" -
done
~~~
