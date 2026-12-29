# Enlarging the event at 5 after choosing the singleton measure

Fix a physical binary and ternary cell. Suppose a test has $g=1$ or $g=2$ compulsory targets of exact low type $5\cdot7$, on a common digit $G$ at 5, present throughout its binary and ternary domain. For $g=2$ use [the grouped mixed prices](../group420/README.md#grouping-the-targets), with $2\gamma_7/7\le1$. For $g=1$ the ordinary mixed prices suffice. Use no other mixed intersection credit.

Let $a,b,c$ be compulsory sums of individual lengths for 5, 7 and 11. The $g$ targets are additional to these sums. Write $`H_i(x)=\min(1-\gamma_i/i,\gamma_i(x-\delta_i)_+)`$ and

```math
U=1-H_5(a),\quad v=\gamma_5/5,\quad V=1-H_7(b),\quad V'=1-H_7(b+g/7),
\qquad W=1-H_{11}(c).
```

Set $\lambda=4/25$ and

```math
w(x)=v-\gamma_5\min\{\lambda,(\delta_5-x)_+\}.
```

In the [joint high and pure correction](../digit210/README.md#using-the-digits-in-the-high-and-pure-bounds), **one may use**

```math
J=\min(U-v,w(a))(V-V').
```

In particular, if $a\ge2/5$, the coefficient $\min(U-v,w(a))$ is at least $`(U-2v)_+`$. For $a\ge\delta_5$ this follows from $w(a)=v$ and $U\le 3v$. For $a<\delta_5$, use $U=1$ and $w(a)\ge\gamma_5(3/5-\delta_5)$.

## The physical construction

Use the full physical list of active labels in this cell. Write $A\ge a$ for the actual sum of the singleton lengths at 5. Construct the singleton measure $\mu$ as in [the suppression argument](../join210/README.md#suppressing-two-targets-with-a-common-digit). Apply the first suppression to the target digit $G$, so $\mu(G)\le w(A)$. Apply any remaining suppressions to the other targets. The same choice works for $g=1$, since the ordinary rank-one interpolation uses only the number of full suppressions and the fractional remainder. Choose the total mass $`m=\mu(\Omega)=\min(1,\gamma_5(1-A)_+)\le U`$. Before suppression the available capacity is at least this much by the union bound. Suppression occurs only when $A<\delta_5$ and spends at most $\gamma_5(\delta_5-A)$, so this choice is still possible.

Enlarge the event $G$ to an event $E$ with

```math
\mu(E)=\min(m,w(A)).
```

This is possible since $\mu(G)$ is at most both bounds. If the coordinate is discrete, attach a uniform auxiliary variable and split one atom at the desired fraction. All actual residue conditions ignore the auxiliary variable. This does not move mass between residues. In particular every other upper bound on a cylinder is unchanged.

At every point of $E$ impose the $g$ individual requirements at 7 from the compulsory targets. On $G$ they were already present. On $E\setminus G$ they are auxiliary deletions in the conditional pair calculation only. Charging an additional forbidden set there is valid because the residual measure must avoid the actual forbidden sets, and avoiding these extra points only strengthens that requirement. The cost of the auxiliary deletions is accounted for below. The construction modifies neither the proposed cover nor any physical address of a label. It can be made separately for each test and physical cell.

## Why the same mixed price pays for the enlarged event

Condition on the point at 5, including its auxiliary coordinate when used. The pair loss sees $g$ extra individual inputs of length $1/7$ precisely on $E$. Write $B_E$ for the [pair cut bound](../rederive339/README.md#pair-loss) with those inputs. The modified subprobability loses at most

```math
1-m+\int B_E\,d\mu .
```

Indeed each conditional flow loses at most its own cut bound. Projecting away the auxiliary variable preserves every marginal and joint density upper bound on the real cylinders, since those bounds hold pointwise before averaging. The actual high labels ignore the auxiliary variable, so the reference law and high functional are unchanged.

Integrate by [the initial interval comparison](../rederive339/README.md#singleton-loss-and-spare-capacity) on the augmented 5-space. That comparison of a nonnegative increasing supermodular function requires only upper masses of events. It does not require the events to be cylinders. The event $E$ has upper mass $w(A)$, exactly the upper mass already used for $G$. No interval bound for any other event has changed. Hence the ordinary single-target or grouped mixed price, including the first suppression, bounds the loss of this modified conditional pair construction. The mixed constant at rank zero of 5 still uses the total mass bound $U$.

Only the full list at the physical cell is needed in this construction. The function on optional sublists used later in sorting and telescoping is **unchanged**. Its increasing differences, including at the suppression thresholds, follow from the original argument. No single auxiliary event has to work simultaneously for all prefixes.

## Joint high and pure factors

Use [the conditional pair flow and three discounts](../strong250/README.md#three-discounts-at-once) on the modified list. Enlarge the two individual deleted sets at 7 and 11 separately up to the sums of individual lengths capped at one, even for overlapping restrictions. At rank zero of 7 take width $`V'-\gamma_7/7`$ throughout and additional width $`V-V'`$ off $E$. The latter part now has total available mass at 5 bounded by

```math
\mu(E^c)=(m-w(A))_+\le (U-w(a))_+\le M,\qquad
M=\max(v,U-w(a)).
```

Both $U,M$ are at least $v$. The positive-depth cylinders at 5 have unchanged upper bounds on each part. In particular $\mu(E^c\cap C)\le\mu(C)\le\gamma_5/5^k$ for every cylinder $C$ of depth $k>0$, even if $E$ splits it. The separate initial interval comparisons therefore give at joint rank zero of 5 and 7 the width

```math
(U-v)(V'-\gamma_7/7)+(M-v)(V-V')=(U-v)(V-\gamma_7/7)-J.
```

All coefficients are nonnegative. The pure factor $(UV-J)W$ is valid since $v\le U$ and $`J\le w(a)(V-V')`$. For the high comparison take the same joint correction before multiplying by the factor for 11. The original unlisted bounds continue to hold by the marginal and joint density bounds. All post-compression coefficients depend only on the compulsory lengths and caps.

If another valid bound $M_0\ge v$ on the mass outside $G$ is available, take $\min(M,M_0)$ since $G\subseteq E$. For a test with $g=2$ outside the grouped cap range, the verifiers here retain the previous correction unchanged.
