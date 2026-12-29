# Two local private point tests in 555T

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and [geometry `555T`](../loss0100/README.md#geometry). Use either word `0100100` or `0101100`. Write $a_m$ for the original residue at modulus $m$ and $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. Assume the following placements.

* 150 and 270 lie in $R_0$. The classes at 126, 198, 210 and 330 lie in $R_1$.
* 100, 112 and 250 have odd residues.
* 40, 60, 100 and 112 agree modulo 4 and differ from 28 modulo 4.

Then the following assertions hold, according to the position of 60.

| Word | Necessary private point | Consequence |
|---|---|---|
| `0100100` | 150 has a private point congruent to $a_{60}$ modulo 4. | $a_{150}\ne a_{60}\pmod 5$ |
| `0101100` | 100 has a private point congruent to $a_{40}$ modulo 8. | $a_{100}\ne a_{40}\pmod 5$ |

In particular neither of the [two previous partial realizations](../lift555T/README.md) can occur in a cover under these hypotheses. There is no restriction here on the high variables beyond the external estimates. No special address of 88 within the odd parity is assumed.

## Thinning a class

In the [binary and ternary coordinates](../more198Z/README.md#coordinates-and-physical-lengths) write $q=\lfloor x/2\rfloor\bmod8$ and $j=\lfloor x/3\rfloor\bmod9$. Normalize 28 to even $q$ and 40 to $q\equiv1\bmod4$. Thus 60, 100 and 112 have odd $q$. Split according to $q$ modulo 4 of 112. Normalize 270 to $j=0$ in region 0 and 126 to $j\equiv0\bmod3$ in region 1. Both regions have all 81 rows.

Suppose the specified private point is absent. Delete just the indicated part of a single class. Each deleted point is still covered by an unchanged class. The surviving half is a single cylinder.

* If 60 is in region 0, replace 150 by the residue modulo 300 agreeing with it and having even $q$.
* If 60 is in region 1, replace 100 by the residue modulo 200 agreeing with it and having $q\equiv3\bmod4$.

Here 300 and 200 are temporary names for subsets. The comparison only uses their prime exponents. The replaced label has one more binary digit, the same other digits and one common position in all tests. Neither name is in the original price list. The set of high labels, the groups of unlisted labels and their estimates are unchanged. This argument uses only the necessary covering inequality on the modified list, so no assertion about primality of the new successors is required.

## Comparison

Put $s=0$ for the first word and $s=1$ for the second. Use the [simultaneous discounts](../strong250/README.md#three-discounts-at-once) and [binary comparisons](../quarters0100/README.md) in both large regions. The widths before compression are

```math
\begin{aligned}
1000w_5={}&208+200[z=0]+40[z=0][s=1\ \text{or}\ q\text{ even}]\\[1pt]
&+40[q\text{ odd}][s=0\ \text{or}\ q\equiv3\bmod4]+200[q\equiv1\bmod4]\\[1pt]
&+200[z=s][q\text{ odd}]+200[z=0][j=0],\\[1pt]
7w_7={}&[q\text{ even}]+[z=1]\big(1+[j\equiv0\bmod3]\big),\\[1pt]
11w_{11}={}&1+[z=1].
\end{aligned}
```

At 5 these are the contributions from 10 and 250, 30, the surviving part of 150, the surviving part of 100, 40, 60 and 270 in that order. At 7 use 28, 42 and 126, and at 11 use 22 and 66. Both small regions retain the original `555T` widths and no compulsory discount. Use no common-digit bonus or rank-one refinement.

For $s=0$ the displayed length in thousandths in region 0 is 1048 on the intersection $q\equiv1\bmod4,\ j=0$. It has mass $1/(6\cdot4\cdot9)=1/216$. At least 48 thousandths of the length is repeated there. By the [truncated correction](../quarters1103/octaves.md#how-much-can-enter-a-certificate) this much can be subtracted from the ordinary loss, since $48\le1048-800$. Thus each test in region 0 containing this quarter gains $48/(216(1000-d))$ in absolute units, where $d$ is the cap at 5 in thousandths. When $s=1$ we take no correction.

The [checker](check.py) uses the [existing exact elimination](../more198Z/check.py) with these widths, address sets and the altered list for every order. It floors the basic margin and the correction separately, normalized by total test weight in units of $10^{-15}$. Each sum is positive, which contradicts the necessary inequality.

| Word | Quarter of 112 | Tests | Note 25 | Signed kernel |
|---|---:|---:|---:|---:|
| `0100100` | 1 | 109 | 46946981732 | 46946981733 |
| `0100100` | 3 | 63 | 8963431376 | 8963431377 |
| `0101100` | 1 | 73 | 168926759169 | 168926759170 |
| `0101100` | 3 | 53 | 99710864187 | 99710864188 |

Finally, 150 and 60 in the first case agree modulo 6, so agreement modulo 5 would put the entire specified half inside 60. In the second case agreement modulo 5 would put the specified half of 100 inside 40. The [audit](audit.py) checks these containments directly on the two assignments. The first has $a_{150}=131,\ a_{60}=41$, and the second has $a_{100}=a_{40}=21$. Both have 112 in quarter 3. Other assignments in the same geometry may differ at 5.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and the [accelerators](../more198Z/README.md#replay). Run from this directory. Omitting both flags uses the slower Python calculation. Run each word in its own process to keep the cached activity lists separate.

~~~sh
python3 -B audit.py
for word in 0100100 0101100
do
    for mode in fast signed
    do
        python3 -Bu check.py "$NOTE25" "$UPDATE" "$word" "--$mode" | diff -u "$word-$mode.txt" -
    done
done
~~~
