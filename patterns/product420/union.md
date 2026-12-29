# An intersection credit in tests with a compulsory union

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Scope

Use the [union of 70 and 420](../join420R1/README.md#proof) in a test entirely within the half of 420 in region 1. In the applications here 70 and 210 have the same digit at 5. The digit of 420 differs. The union gives one compulsory individual condition at 7, and 210 remains a separate ordinary target. This note bounds the reduction in the **mixed** loss relative to that union calculation. The high and pure bounds are separate.

Work at one physical point of the binary and ternary coordinates before sorting. Let $a,b,c$ be lower bounds on the respective sums of individual lengths at 5, 7 and 11. The inputs counted in $b,c$ are present independently of the point at 5. Require $0\le b\le6/7$ and $0\le c\le10/11$. Use the functions

```math
\gamma_p=(1-\delta_p)^{-1},\qquad \alpha_p=1-\gamma_p/p,\qquad
h_p(x)=\gamma_p(x-\delta_p)_+.
```

Write

```math
\begin{aligned}
M&=1-\min(\alpha_5,h_5(a)),\qquad
v=\gamma_5/5,\qquad T=\min(M,2v),\\[1pt]
U&=h_7(b),\qquad V=h_{11}(c),\qquad
w=v-\gamma_5\min(4/25,(\delta_5-a)_+).
\end{aligned}
```

Here $M$ is the upper mass used in the original comparison at this physical point, including when a weaker lower bound $a$ was chosen for that comparison. Thus $M\ge T\ge v\ge w\ge v/5$. Let $m=1$ if 330 is included as a known active label, and $m=0$ otherwise. Its low-prime part is $5\cdot11$. Put $\Delta_i=h_7(b+i/7)-h_7(b+(i-1)/7)$.

## Credit

From the [union mixed bound](../unionR1L/README.md#union-in-region-1) one can subtract at least

```math
\boxed{MUV+V(T\Delta_1+w\Delta_2)+Uv\big(h_{11}(c+m/11)-V\big).}
```

The increments here use $h_p$ without upper truncation. No ordinary intersection credit is added to this expression.

**Proof.** Denote the ordinary pair loss by $B$. For actual pair inputs with individual lengths $x,y$ and any counts of mixed conditions at 7 and 11 use the [local product bound](../pair555T/product.md#local-bound)

```math
B^*=B-Vh_7(x)-Uh_{11}(y)+UV.
```

This is valid at every value of the coordinate at 5, since $x\ge b$ and $y\ge c$. Keep $U,V$ fixed at the chosen physical point. The product lemma gives a nonnegative increasing supermodular upper bound, convex in each individual input, including in the count of targets at 7. Its slope for adding one such target is at most that of $B$, hence at most $\gamma_7/7$.

Carry out the [singleton procedure](../rederive339/README.md#singleton-loss-and-spare-capacity) with exactly the same capacity allocation and comparison intervals as for the union. Suppress only ordinary targets. The mass of the union is bounded by $T$ whether or not suppression of 210 reduced the actual mass on the digit of 70. All other events of positive depth at 5 have upper mass at most $v$. The initial interval comparison therefore applies also to $B^*$ with the union first. In particular its rank-zero term uses the same nonnegative coefficients $M-T,T-v$ as for $B$, multiplying the pair terms without and with the compulsory condition, respectively. All positive ranks include the condition. At exact rank one the usual interpolation uses the surviving count of ordinary targets shifted by one.

Compare the two resulting upper bounds on these same intervals $[0,M]$. This is a comparison of upper bounds and requires no lower bound on the actual mass. The singleton loss is unchanged. For the ordinary target 210, the length removed from its comparison interval is at most $`\gamma_5\min(4/25,(\delta_5-a)_+)`$. Indeed no single target loses more than the rank-one length, and the total suppression budget is bounded by $`\gamma_5(\delta_5-a)_+`$. Thus its comparison interval contains $[0,w]$. Any included 330 has full comparison length $v$ since it is not a target for suppression. On this interval calculation the individual inputs therefore satisfy, almost everywhere,

```math
x(t)\ge b+\frac{[t<T]+[t<w]}7,\qquad
y(t)\ge c+\frac{m[t<v]}{11}.
```

The first bound counts the union once and 210 once. In particular it never counts 70 and 420 as simultaneous targets. For the pair reduction $B-B^*$ integrate $Vh_7(x(t))+Uh_{11}(y(t))-UV$. Monotonicity and the displayed bounds give exactly the claimed credit.

Only the original union upper bound is subsequently sorted and telescoped. The credit is computed on the full physical list before compression. No supermodularity of the difference of the two bounds is required. The construction of $B^*$ permits the same individual deletions on the two axes as the original pair flow. Consequently the [simultaneous high and pure comparison](../strong250/README.md#three-discounts-at-once) and its joint correction using the digit of 70 remain valid.

## Tests without the union

For a test using the ordinary list, including any test straddling both halves, use the [ordinary intersection credit](../pair555T/product.md#the-saving-before-compression) instead. In region 0 one may count 70. In region 1 one may count 70 and 210 and, at the physical points where 420 is active, also 420. Omitting any of these targets from the lower estimate of the credit is allowed. The ordinary comparison before sorting uses their individual intervals, even when two of the true events are disjoint.

## Optional additional labels

At this physical point let

```math
\begin{aligned}
F(x)&=(M-T)h_7(x)+(T-w)h_7(x+1/7)+w h_7(x+2/7),\\[1pt]
K(y)&=(M-v)h_{11}(y)+v h_{11}(y+m/11).
\end{aligned}
```

For an extra active label of individual length $r$ at 7, independent of 5 and not yet counted in $b$, a further credit of $V(F(b+r)-F(b))$ is valid. For an analogous label at 11 it is $U(K(c+r)-K(c))$. These credits add over different extra labels because $F,K$ are increasing and convex, with $U,V$ held fixed. This is obtained by increasing the input lengths inside the integral in the proof. Neither $U$ nor $V$ needs to be increased. This observation does not require the augmented length to stay below a truncation threshold. If an address is unknown the saving must be charged only on its actual support, for instance by the [address comparison at 352](../pair555T/README.md#a-further-term-at-352).

## Two successive corrections to the high and pure terms

The following refinement can be used at every physical point of the half of 420 in region 1, including in tests straddling its boundary. Let $G$ be the digit of 70 and 210 at 5, and $D$ that of 420. The class at 10 excludes a third digit, distinct from $G$ and $D$ by the private points of 70 and 420 since 10 divides their moduli. For the same singleton measure the mass outside $G$ is at most $M_G=\min(M,3v)$, and outside $G\cup D$ it is at most $M_{GD}=\min(M,2v)$. For $i=0,1,2$ let

```math
W_i=1-\min(\alpha_7,h_7(b+i/7)).
```

Here the upper truncation keeps the width $v_7=\gamma_7/7$ available at positive ranks. At rank zero of 7 take width $W_2-v_7$ everywhere, additional width $W_1-W_2$ outside $G$ and a further $W_0-W_1$ outside $G\cup D$. This uses the two extra individual conditions on $G$, one on $D$ and none elsewhere. The three widths are nonnegative. For each of these contributions the [comparison at 5](../digit210/README.md#using-the-digits-in-the-high-and-pure-bounds) keeps the same positive-rank bounds, and the respective whole-axis bounds $M,M_G,M_{GD}$ are all at least $v$. The joint rank-zero width is therefore

```math
\begin{aligned}
&(M-v)(W_2-v_7)+(M_G-v)(W_1-W_2)+(M_{GD}-v)(W_0-W_1)\\[1pt]
&\qquad=(M-v)(W_0-v_7)-J,\\[1pt]
J&=(M-M_G)(W_1-W_2)+(M-M_{GD})(W_0-W_1).
\end{aligned}
```

The pure width before the factor at 11 is $M W_0-J$. The correction $J$ replaces the former single joint correction in this half. Its use is independent of the preceding mixed credit.
