# An odd class modulo 100 in 0100100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and word `0100100`. **The class at modulus 100 occurs with an odd residue and has a private point.** In particular its digit at 5 differs from that of 10.

## Reduction to quarter tests

Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42 respectively. Suppose 100 is absent or even. Use the normalization in which 4 covers the multiples of 4. We can put 100 in residue 2 modulo 4 if absent or contained in 4, preserving coverage and the word. At all the remaining even points the binary condition of 100 then holds.

By [the first placement comparison](../even100A/README.md), 150 lies in $R_0$ and 250 has odd residue. By [the simultaneous placement comparison](../even100B/README.md), 126, 198, 210, 330 and 396 lie in $R_1$. Also [70 has private points in both progressions](../trace100/README.md). Hence its digit $G$ at 5 differs from those of both 10 and 30. The latter two differ by the [private point of 30](../routes389/README.md). Keep the charges of all these labels. In particular there is no restriction on 270 or on the digit of 210 at 5.

Use the [transformed regions and 35 geometries](../loss0100/README.md#geometry), so $R_0,R_1$ correspond to the two large regions $z=0,1$. Use whole regions and on the large parity also [binary halves and quarters](../quarters0100/README.md). With $q=\lfloor x/2\rfloor\bmod8$ on that parity, normalize 28 to even $q$ and 40 to $q\equiv s\bmod 4$, where $s\in\lbrace 0,1\rbrace$. This is a translation of the binary coordinates on the large parity. Let $h$ denote the parity of $q$ for 60. The two digits of each filename are $sh$. Number the three thirds modulo 9 within region 1 so that 126 occupies third $y=0$. Let 198 occupy third $y=j$, allowing all three choices.

## Discounts before compression

In each small region use the [constant discount at 5](../loss0100/README.md#constant-term-at-rank-zero) with mandatory length $1/25$ from 100 at every physical point, including 100 itself in the mixed list. In each large region use [three simultaneous discounts](../strong250/README.md#three-discounts-at-once) with lengths

```math
\begin{aligned}
1000 w_5&=208+240[z=0]+200[q\equiv s\bmod4]+200[z=0,\ q\equiv h\bmod2],\\[1pt]
7w_7&=[q\equiv0\bmod2]+[z=1]\big(1+[y=0]\big),\\[1pt]
11w_{11}&=1+[z=1]\big(1+[y=j]\big).
\end{aligned}
```

At 5 the terms come from 10 and 250, 30 and 150, 40, and 60. At 7 use 28, 42 and 126. At 11 use 22, 66 and 198. Mixed prices use only the rank-zero discount at 5. An unlisted group prime to 5 uses the minimum such discount within the test.

For each cap $\delta_p$ put $\gamma_p=(1-\delta_p)^{-1}$, $v_p=\gamma_p/p$, $\alpha_p=1-v_p$ and $H_p(w)=\min(\alpha_p,\gamma_p(w-\delta_p)_+)$. For the high and pure bounds only, apply the [digit argument](../more198Z/README.md#the-common-digit-at-five) with 70 alone. Outside $G$ at most $e=2+z$ digits remain after deleting 10 and, in region 0, also 30. On $G$ the class at 70 contributes a further $1/7$ at 7. Put

```math
 U=1-H_5(w_5),\quad V=1-H_7(w_7),\quad W=1-H_{11}(w_{11}),\quad
 V'=1-H_7(w_7+1/7),\qquad M=\min(U,ev_5).
```

The mass at 5 is bounded by $U$ in total and by $M$ off $G$. Split the available zero-rank width at 7 into $V'-v_7$ everywhere and $V-V'$ off $G$. The positive ranks at 5 keep their ordinary bounds in both terms. The joint zero-rank width at 5 and 7 becomes

```math
 (U-v_5)(V'-v_7)+(M-v_5)(V-V')
 =(U-v_5)(V-v_7)-B,\qquad B=(U-M)(V-V').
```

Both terms on the left are nonnegative. Before sorting, subtract $B/(\alpha_5\alpha_7)$ from the product of the relative factors at 5 and 7 when both indicators vanish, then multiply by the relative factor at 11. The ordinary relative factor is $1-H_p(w_p)/\alpha_p$ on indicator zero and 1 on indicator one. If $\alpha_p=0$ the ordinary zero-rank term vanishes and we can use relative factor 1 there. If $\alpha_5\alpha_7=0$ also $B=0$ and there is no correction. The pure factor becomes $(UV-B)W$.

## Sorting and prices

Apply [binary compression followed by row compression](../more198Z/README.md#row-deletions-and-compression). In each selected row sort the high weights decreasingly, and the mixed discounts increasingly. They are constant on physical eighths. For binary ranks 1, 2 and 3 use the mean on the corresponding strip, the outer half of the first $2^{4-a}$ eighths at rank $a$. Rank 4 and higher use the innermost eighth. A test at depth $\ell=1,2,3$ includes only ranks at least $\ell$. For pure labels of binary valuation $a$ average the largest $2^{4-\max(\ell,\min(4,a))}$ weights in the row.

In the large regions the selected rows have full binary width within the test. Before deletions each third accounts for 27 of the 81 rows modulo 243. For each binary strip order the three high values $v_1\ge v_2\ge v_3$. With $n$ rows retained, use $v_1$ in the innermost 27 rows and bound the outer average by

```math
\frac{27v_2+(n-54)v_3}{n-27}.
```

Indeed the ordered surviving list is bounded termwise by the first $n$ entries of the undeleted list. Mixed discounts are independent of the third. For a pure label order the three binary means the same way, using $v_1$ if $9\mid m$ and $(27v_1+27v_2+(n-54)v_3)/n$ otherwise. Take maxima over $j$ separately for each upper bound. The cases $j=1,2$ give the same lists up to permutation.

Keep the [binary assignment and increment bounds](../quarters0100/README.md), without any overlap correction. Every listed low label pays at a common eligible address over all its tests. The [first calculation](replay.txt) uses addresses modulo $\gcd(144,m)$ and relative factors. The [second](confirm.txt) uses addresses modulo $\gcd(24,m)$ and integer lengths before normalization. The tests see only the binary quarter and the region modulo 3, so both address choices give the same eligibility.

The [audit](audit.txt) covers all 32,768 assignments before binary normalization. The 140 files contain 8,332 tests, 15,358 shape records, 25,168 increment inequalities and 14,184 slope records. The minimum normalized floors are 4263663151 and 4263663153 units of $10^{-15}$, both in `555T-11`. Every margin is positive, contradicting the nonpositive comparison required for a cover.

If 100 had no private point, deleting it would preserve the word, contradicting the exclusion of absence. Agreement with 10 modulo 5 would put the entire odd class at 100 in 10, which is impossible by that private point.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and run in this directory with assertions enabled. Both main calculations accept a final `--fast` after building the [optional accelerators](../col88/README.md#reproduction).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~
