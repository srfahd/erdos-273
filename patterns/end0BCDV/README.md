# Two disjoint unions with a variable ternary discount

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates for even 112](../even112DV/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose 112 has even residue.

**270 lies in the progression of 30, and 88 lies on the half of 28.**

By [the eight placements](../even112DV/README.md), 270 lies in one of the two progressions. After [excluding quarter 1 of 88](../restore112DV/README.md) there are two quarters to consider up to symmetry. The case of 270 in $R_1$ with 88 in quarter 3 is [already excluded](../end3BCDV/README.md). Suppose 270 is in $R_1$ and 88 is in quarter 0. We exclude this last possibility. The conclusion about 88 then follows from [the result for the progression of 30](../gain112DV/README.md).

## The 112 comparisons

Use the S comparison of [the restoration argument](../restore112DV/README.md#three-comparisons), including its conclusion that 432, 576 and 1152 are on the small parity. Impose this parity in the price maxima. Also use [396 in the progression of 42](../loc396DV/README.md). In $R_1$ write $x=2t$ and $x\equiv1+3j\bmod27$. Put 126 on third 0, and 270 on ninth 0 in B or ninth 1 in C. The tags `0BL9yueh` and `0CL9yueh` give the following positions.

| Label | Position |
|---|---|
| 198 | Third $y$ |
| 378 | Ninth $u$ |
| 396 | Third $e$, half $h$ |

In B the possible ordered pairs $(e,y)$ reduce to 00, 01, 10, 11, 12 by interchanging thirds 1 and 2. Carry 378 and all finer classes through this interchange. In C use all nine pairs. Within the third of 378 permute the ninths while leaving the ninth of 270 fixed. This gives $u=0,3,1,2$ in B and $u=0,1,4,2$ in C. These permutations preserve the two fixed positions of 126 and 270 and all other imposed addresses. Keep both halves of 396, prescribing transformed address $4+6h$ modulo 12. The price maxima for 198 and 378 may use all their addresses in $R_1$.

On physical cells of $R_1$ use the [mixed intersection saving](../thirdX/README.md#counting-the-fifth-individual-condition-at-7) with 70, 210 and 330 and the [high and pure bounds with 462](../markRightFV/README.md#the-rectangle-of-462). Use the actual counts

```math
\begin{aligned}
b&=1+[t\equiv0\bmod2]+[j\equiv0\bmod3]+[j=u],\\[2pt]
c&=2+[t\equiv0\bmod4]+[j\equiv y\bmod3]+[j\equiv e\bmod3][t\equiv h\bmod2].
\end{aligned}
```

Here $b\le4$ and $c\le5$. The compulsory length at 5 is at most 648 thousandths even on the ninth of 270. Take the intersection saving once before compression. The calculation in $R_0$ retains the clipped quarter of 40 with residual width 112 thousandths. No other charges are deducted.

## Where the excess discount goes

Use the [two unions](../doubleX/README.md#simultaneous-compression) only in the mixed comparison. Within a test in $R_1$ the following replacements are possible.

1. If $y\ne e$ and the whole test is in half $h$, merge 198 and 396 at index 198. This gives one requirement at 11 on six ninths.
2. If $u\not\equiv0\bmod3$, merge 126 and 378 at index 126. This gives one requirement at 7 on four ninths.

Each constituent has full binary width on the test. The two constituents of either union have disjoint ternary supports. The requirement on an occupied fibre uses the original digit there. Initial interval compression thus applies to both new indicators together. Keep the assigned price on the first index and zero the absorbed index, moved to the end of the price order.

The only change to the [constant-discount proof](../doubleX/README.md#simultaneous-compression) is the treatment of the discount from the individual length at 5. At fixed binary rank, after sorting the columns on each row, let $L$ be the discount on any one of the eight ordinary ninths and $P$ that on the ninth of 270. The latter adds a nonnegative amount to the length on every column. Thus $P\ge L$. The [discount for labels prime to 5](../loss0100/README.md#constant-term-at-rank-zero) multiplies the constant term of the upper comparison. It is subtracted. This term is increasing with the active list, so after compression the largest discount comes last. Equivalently one can sort the complementary widths in decreasing order with the other indicators. The two original stored bands are

```math
L,\qquad A=(5L+P)/6.
```

After the first three ninths, every indicator other than the two enlarged ones is constant. A depth 2 at either of the first indices means its original three ninths and depth 1 means the full progression. With the same order let $P_{ab}$ be the price vector for these depths at 198 and 126 respectively. All prices use $L$ as the inner band. The weights on the outer six ninths are as follows.

| Active unions | $P_{22}$ | $P_{12}$ | $P_{21}$ | $P_{11}$ |
|---|---:|---:|---:|---:|
| At 11 | 3 | 3 | 0 | 0 |
| At 7 | 5 | 0 | 1 | 0 |
| Both | 3 | 2 | 0 | 1 |

Let $k$ be the first entry in the row. The last $k$ ninths have neither enlargement active. All the excess discount $P-L$ is in this block. Only for $P_{22}$ use the following outer band, component by component.

```math
L+\frac{P-L}{k}=L+\frac{6(A-L)}{k}.
```

For the other terms use $L$ throughout. This gives the correct integral for **every prefix** because the constant term of a prefix is constant across the last $k$ ninths. The inner three ninths agree in all the price vectors. The weighted mean with divisor six therefore also gives the successive differences. Round each vector upwards before rounding the mean upwards. With neither union keep the original two bands unchanged.

## Verification

The [verifier](check.py) uses [two lists](weights.gz), one per half of 396, in 112 comparisons and 13,384 regional tests per mode. The least margin at `0CL91010` is 3417612643 in units of $10^{-15}$ in [fast mode](fast.txt) and [signed mode](signed.txt), after separate downward rounding of the base and credit. Thus all possibilities are excluded.

The [audit](audit.py) checks [324 placements, 3,524,864 projected addresses and 236,880 physical cells](audit.txt), including the eight ordinary ninths and the exceptional ninth. A [second enumeration](transport.py) checks [144 and 72 permutations](transport.txt) preserving the fixed positions in B and C respectively. The [price review](review.py) integrates directly with distinct endpoints for both enlarged supports. It places the excess discount on the final ninth only. All [49,632 union prices and 3,619 clipped prices](review.txt) equal the direct ceiling or exceed it by one unit in the price scale $10^{16}$.

Use the [external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B transport.py | diff -u transport.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
