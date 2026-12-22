# Charging the excess from higher powers

Let $P$ be the last prime of a split prefix and $s$ the next prime. Fix an interval $s\le q\le X$, a modulus cutoff $L=10^l$, a depth $d\in\{1,2\}$ and an integer level $k$. We use the prefix measure and the notation of [the localization argument](middle.md). All conclusions below require a prefix escape probability strictly above the corresponding cost.

## One threshold for the conclusion and another for the measure

For $s\le q\le X$, define
$$
\theta_q=
\begin{cases}
\max\{k/q,1/5\}&d=1,\\
\max\{(s-1)/q,\ 1-(1-k/q)^2,\ 21/100\}&d=2.
\end{cases}
$$
The basic profiles use $B=1000$. Through $B$ choose $\delta_q=(1-\theta_q)/2$ for $d=1$ and $\delta_q=\min\{(1-\theta_q)/2,1/(2q)\}$ for $d=2$. Take $c_q=1/(1-\theta_q-\delta_q)$. Above $B$ take $c_q=13/10$ and $\delta_q=1-1/c_q-\theta_q$.

For the stronger two-level profile $(P,d,k)=(109,2,112)$ take $B=1100$. At $113$ override the formula by
$$
\theta_{113}=1-\frac7{113^2},\qquad \delta_{113}=\frac{11}{20}(1-\theta_{113}).
$$
At the other primes up to $B$ use the same gap rule for $d=2$, changing $1/(2q)$ to $1/q$ when $q>139$. From $B+1$ to $X$ take $c_q=127/100$ and $\delta_q=1-1/c_q-\theta_q$. In every profile $\theta_q$ attains its constant floor above $B$, as checked at $B+1$ by monotonicity.

At each intermediate prime distort once against **all** classes of modulus $m<L$ with largest prime factor $q$. Above $X$ distort against all classes with multiplier 2. Some intermediate multipliers may exceed $q$. The conditional mass assigned to the covered part of a fibre of covered fraction $\alpha$ is still $g_c(\alpha)=(1-c+c\alpha)_+$. The conditional density on either part is at most $c$ times uniform. Hence in the nested-event comparison a requirement of $i$ low digits has probability at most $\min(1,c_q/q^i)$. The code checks $c_q\le q^2$. The tails therefore agree exactly with those of the split profile
$$
a_q=\min(q,c_q),\qquad b_q=c_q/a_q.
$$
This profile describes the comparison variables. The distortion itself has only one stage at $q$.

On a fibre escaping every earlier prime write $\alpha_{\le d}$ for the fraction covered by the retained classes with $e=\nu_q(m)\le d$. Write $\beta$ for the sum of $q^{-e}$ over the active retained classes with $e>d$. If $\alpha_{\le d}\le\theta_q$ then
$$
g_{c_q}(\alpha)\le c_q(\beta-\delta_q)_+.
$$
We can drop the earlier escape indicator when charging this nonnegative upper bound. Count the intermediate omissions $m\ge L$ by the Rankin bound of [the localization argument](middle.md), and count all classes above $X$ by the same unrestricted stage calculation. If these charges plus the new higher-power bound are strictly below the prefix escape probability, some intermediate prime has $\alpha_{\le d}>\theta_q$ on a fibre escaping every earlier class. Otherwise, assigning each point escaping the prefix to its first hit would contradict the upper bounds.

## Calculation

Apply the convex comparison to $c_q(\beta-\delta_q)_+$, then the wheel modulo $15015$ from [the previous calculation](middle.md). For the Jensen average take a uniform divisor of each larger component and choose $i>d$ independently with probabilities $q^d(q-1)/q^i$. These probabilities sum to one. With $S$ supported through 13, $M$ on primes 17 through $B$ and $H$ on larger primes below $q$, put $D=\tau(M)2^{\Omega(H)}$. The bound for this stage is
$$
\frac{c_q}{q^d(q-1)}
\mathbb E\big[(D B_r(S)-q^d(q-1)\delta_q)_+\big].
$$
The phase $r$ depends on $q^i$ and the selected divisors of $M,H$, independently of $S$. Integrate over $S$ before maximizing in $r$. The piecewise linear majorant from the earlier calculation therefore applies unchanged, including the treatment of $S>10^{12}$.

For $q\le B$ take the charge before adjoining $q$. Above $B$ the block, including all its primes, is adjoined before computing any charge in it. The least index in the block decreases both the denominator and the subtracted threshold. The multiplier and the gap are constant on this part of the intermediate interval. For a first-moment bin with upward representative $x$ and $j$ large prime factors counted with multiplicity, the retained fraction is $(1-h/(2^jx))_+$ with $h=q^d(q-1)\delta_q$. The suffix sums round the reciprocal contribution down. Both overflows use the full first moment. The code uses the same block endpoints as the old calculation, trimming the block containing $B$ if necessary. The first $B$ integers are treated directly.

Run the verifier from the repository root with Python 3.10+ and a C++17 compiler.

    python3 -B -m dozen.hinge --direct

The six optional integer arguments are $P,X,l,j,d,k$. The four costs printed are the charges for $X<q\le10^{12}$, $q>10^{12}$, the intermediate omissions $m\ge L$, and the excess from $e>d$. Each total is rounded up in units of $10^{-15}$. Each row requires its own test of the prefix escape probability.

| $P$ | $X$ | $l$ | $j$ | $d$ | $k$ | Total charge at most |
|---:|---:|---:|---:|---:|---:|---:|
| 107 | $5\cdot10^9$ | 120 | 6 | 2 | 104 | 0.000042468341669 |
| 109 | $5\cdot10^9$ | 120 | 6 | 2 | 109 | 0.000056891448330 |
| 109 | $4\cdot10^8$ | 100 | 6 | 1 | 92 | 0.000065082147189 |
| 109 | $2.5\cdot10^9$ | 101 | 6 | 2 | 112 | 0.000380929113257 |
| 109 | $4\cdot10^8$ | 100 | 6 | 1 | 105 | 0.000379743356762 |

The last two rows use the [strengthened prefix](../weights/README.md). Each is compared separately with its escape bound. The two depth-two rows at $P=109$ have different thresholds at $113$.

## Disjoint groups on one fibre

At depth one, the conclusion gives more than $\max(k,q/5)$ classes of valuation one in distinct first digits. After division of all their moduli by $q$, they contain the same point escaping the earlier primes.

At depth two, set aside the special case $q=113,k=112$ for the moment. For any of these profiles take one class for each active first digit of valuation one. Let $t$ be their number. For each of the $q-t$ remaining first digits take one representative for every covered second digit of valuation two. Write $u_i$ for the sizes of these groups, including the empty ones. All the classes selected this way are pairwise disjoint. They agree on the earlier coordinates, and their number of uncovered leaves satisfies
$$
\sum_{i=1}^{q-t}(q-u_i)
=q^2(1-\alpha_{\le2})<\min\{q(q-s+1),(q-k)^2,79q^2/100\}.
$$
If $t=q$, define $u=0$ and $G_r=0$. The first digits already suffice. Otherwise put $u=\max_i u_i$. The $t$ first-digit classes and a group of size $u$ have a common solution after division by $q$, by choosing that group's first digit. They satisfy
$$
(q-t)(q-u)<\min\{q(q-s+1),(q-k)^2,79q^2/100\}.
$$
In particular $t+u\ge s$, $t+u>21q/100$ and $\max(t,u)\ge k+1$. If $G_r$ counts groups of size at least $r$, then
$$
(q-t-G_r)(q-r+1)<(q-k)^2\qquad(1\le r\le q).
$$
Thus $t+G_{k+1}\ge k+1$. All these groups are simultaneously available on the same fibre.

For $P=109$ and $k=109$ this gives $t+G_{110}\ge110$ and $t+G_{113}\ge98$, the latter improving to $106$ for $q\ge127$ by $(q-109)^2/(q-112)=q-106+9/(q-112)$. Either one valuation has at least 113 representatives in the common-solution family, or both valuations have at least 98 and the family has size at least 210. To see the second case put $a=113-t$, $b=113-u$ and $v=q-113$. Both $a,b$ are positive integers and $(v+a)(v+b)<(v+4)^2$. If $a+b\ge17$ then $ab\ge a+b-1\ge16$, a contradiction. Hence $a+b\le16$, as claimed.

For the stronger two-level profile at $q\ge127$, the same argument gives $t+G_{113}\ge113$ and $\max(t,u)\ge113$. At $q=113$ use the same tree with the special threshold. The total number of uncovered leaves is at most six. In particular
$$
(113-t)(113-u)\le6,\qquad
t+G_r\ge113-\left\lfloor6/(114-r)\right\rfloor.
$$
If neither $t$ nor $u$ reaches 113, both deficits $113-t,113-u$ are positive integers. Their product is at most six, so their sum is at most seven and their minimum is at most two. Thus both groups have size at least 107, the larger has size at least 111 and the total is at least 219. In every case the chosen family has at least 113 members and more than $21q/100$ members.
