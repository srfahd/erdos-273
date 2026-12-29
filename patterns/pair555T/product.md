# An intersection term for the two-prime loss

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Local bound

In the [pair loss formula](../rederive339/README.md#pair-loss), take $q=7,r=11$. Write $b,c$ for the sums of individual lengths on the two axes and $N_{ij}$ for the counts involving both. Set

```math
h_p(x)=\gamma_p(x-\delta_p)_+,\qquad
\gamma_p=1/(1-\delta_p),\qquad \alpha_p=1-\gamma_p/p .
```

At a fixed physical point of the binary and ternary coordinates suppose we know lower bounds $b_0,c_0$ valid at every value of the digit at 5. Choose $0\le U\le\min(\alpha_7,h_7(b_0))$ and $0\le V\le\min(\alpha_{11},h_{11}(c_0))$. Write $B$ for the former pair loss upper bound. The following smaller bound is valid for $b\ge b_0,c\ge c_0$.

```math
B^*=B-Vh_7(b)-Uh_{11}(c)+UV .
```

**Proof.** Put $x=h_7(b)$ and $y=h_{11}(c)$. The saving is $UV+V(x-U)+U(y-V)\ge0$. If either $x$ or $y$ vanishes then the saving is zero. Otherwise the two caps have been exceeded. For $b,c\le1$, enlarge the individual forbidden sets on each axis to have measures $b,c$ respectively. On the rectangle that remains, use density $\gamma_7\gamma_{11}$ and remove the forbidden mixed rectangles. Before the mixed deletions the mass is $(1-x)(1-y)$, and each marginal is bounded by the appropriate cap because $1-x,1-y\le1$. Thus the loss is at most

```math
x+y-xy+\sum_{i,j}N_{ij}\frac{\gamma_7}{7^i}\frac{\gamma_{11}}{11^j}.
```

Taking $s=t=1$ in the old maximum and using $(x-U)(y-V)\ge0$ proves the assertion. If $b>1$, then $x>1$ and already $B^*\ge x(1-V)+y(1-U)+UV\ge1$ by $y\ge V$. The case $c>1$ is symmetric.

**Increasing differences.** In the old maximum restrict $s$ to $[0,\gamma_7/7]$ and $t$ to $[0,\gamma_{11}/11]$, obtaining $B_0$. Beyond each of these endpoints none of the mixed products changes with that coordinate. A positive linear coefficient forces the corresponding endpoint in the restricted maximum, and a nonpositive one gives no gain outside the restriction. Consequently

```math
 B^*=B_0+(\alpha_{11}-V)h_7(b)+(\alpha_7-U)h_{11}(c)+UV.
```

Every coefficient is nonnegative. The original maximum and minimum proof applies on the smaller rectangle. Thus $B^*$ is nonnegative, increasing and supermodular as a function of the input labels, including repeated increments of a single type. In particular this holds on the lists varying with 5 with the unconditional labels fixed.

## The saving before compression

At the same physical point let $L$ be a lower bound for the sum of singleton lengths at 5. Let $H=\min(\alpha_5,h_5(L))$ and use the [ordinary singleton procedure](../loss0100/README.md#constant-term-at-rank-zero). Take $U=h_7(b_0)$ and $V=h_{11}(c_0)$ here, with $b_0\le6/7$ and $c_0\le10/11$. The constant in the telescope at 5 drops by at least $UV$. Since the constant term is charged at mass $1-H$, this saves at least $(1-H)UV$ in the physical upper bound. This uses the upper bound on the mass for both constant terms. It requires no lower bound on the actual mass.

In addition suppose $n$ specified targets of type $5\cdot7$ and $m$ specified restrictions of type $5\cdot11$ are physically active. These products indicate the part on the three low primes. The target for suppression is 7. We may subtract in total at least

```math
 (1-H)UV+V A+U C ,
```

where, writing $\lambda=4/25$ and $T=(\delta_5-L)_+/\lambda$,

```math
\begin{aligned}
A&=\gamma_5\sum_{i=1}^{n}
\left(\frac15-\lambda\min(1,(T-n+i)_+)\right)
\left(h_7(b_0+i/7)-h_7(b_0+(i-1)/7)\right),\\[1pt]
C&=\frac{\gamma_5}{5}\left(h_{11}(c_0+m/11)-h_{11}(c_0)\right).
\end{aligned}
```

Indeed the two last terms are the savings on the positive ranks of the telescope when its charge changes from $B$ to $B^*$. For the term at 7 use the initial intervals of the [singleton procedure](../rederive339/README.md#singleton-loss-and-spare-capacity). The ordinary length of each target in this comparison is $\gamma_5/5$. The sum of the reductions of the specified lengths is at most $\gamma_5\lambda T$, and each reduction is at most $\gamma_5\lambda$. Sort the lengths in decreasing order. Since the slopes of $h_7$ increase, the smallest lower bound results from shortening the last lengths first, which gives $A$. At 11 the specified lengths have no shortening, giving $C$. Other labels can only increase these two increments by convexity and monotonicity. These are computations with the comparison intervals, with no assumption that the actual digits in 5 coincide. Further compression and the choice of order are applied only to the old upper bound after subtracting this fixed physical saving.

The measure used for the high and pure terms may still be required to have the [two mandatory deletions](../strong250/README.md#three-discounts-at-once). In the rectangle construction both axes were enlarged to the sums of their individual lengths. If the saving vanishes use the usual pair flow with the same enlargement. In the case $B^*\ge1$ one may take zero mass.
