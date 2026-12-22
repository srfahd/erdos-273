# A limit of the scalar comparison after 113

Fix the [18 phases](../weights/fit.cpp) ending at 63 modulo 180 and
23 modulo 210. Compress their 1,002 surviving residues modulo 5040 in the
[usual digit order](../PROOF.md#3-compressing-the-loss-on-surviving-points).
Let $u_d$ be the surviving fraction in the shell $\gcd(x,5040)=d$ after
compression. Let $T$ be the product of the independent prime powers
through 113 with the [split valuation law](../SMOOTH.md#1-splitting-a-prime-power-coordinate)
and the multipliers of the prefix.

For each prime $q>113$ let $T_q$ extend $T$ by prime powers on
$113<p<q$, with any joint distribution preserving the law of $T$.
Consider the unrestricted scalar first-digit charge
$$
L_q(c)=\mathbb E\left[u_{\gcd(T,5040)}
  \left(1+c\left(\frac{X_q(T_q)}q-1\right)\right)_+\right],
\qquad
X_q(n)=\#\{f\mid n:2\mid f,\ qf+1\text{ prime}\}.
$$
The lower bound holds even if each $c_q\ge1$ is chosen separately. The following inequality uses only six primes.
$$
\sum_{127\le q\le151} L_q(c_q)
\ \ge\ \frac{1110852717995498}{10^{18}}
\ >\ 0.000391614828398307.
$$
It applies also if one includes higher powers in the hinge or adds
nonnegative payments for them.

Indeed, $T\mid T_q$ pointwise. Ignore all extra prime factors and
retain only $T\le4\cdot10^{11}$ and $f\le10^8$. This projects out the
extra coordinates with total probability one. It does not charge only
the event on which all their valuations vanish. Every change decreases
the charge weakly, since the hinge is nonnegative and increasing in its
argument.

[The verifier](scalar.cpp) enumerates the even 113-smooth states as
nondecreasing prime lists beginning with 2. At prime $p$ the probabilities
of taking successive factors, given the earlier factors at that prime,
are $a_p/p,b_p/p,1/p,\ldots$. Multiply by the complementary probability
to stop. Start with mass $1/2$ at 2, round down after each multiplication
in units of $10^{-18}$ and multiply by the exact shell fraction, again
rounding down. Sieve $2kq+1$ for $1\le k\le50000000$ by every prime
through its maximum possible square root, preserving a prime when it is
itself the sieving divisor.

To obtain divisor counts, for each prime $p$ add the entry at $n$ to
the entry at $np$ in increasing order of the exponent of $p$ (starting
at one for 2). The recursive implementation interleaves these passes.
At a node it visits children in increasing prime order. For child $p$
it adds the parent and copies each later sibling subtree into the
matching subtree below $p$, thus including all suffixes with factors
strictly above $p$. Recursing into that child treats repetitions of $p$
before larger factors. This is the ordinary divisor sum over even divisors.

If the resulting count is $x$, the hinge at $c=q/(q-t)$ equals
$(x-t)_+/(q-t)$. The weighted sum is piecewise linear in $c$, has
nonnegative slope beyond $q$, and all breakpoints in $[1,q]$ are on
this grid for integers $0\le t<q$. The verifier compares every grid
value by integer cross multiplication and floors only the minimum for
each prime. The output lists $q$, a minimizing $t$ for the truncated
calculation and its floored charge in units of $10^{-18}$.

Even if the individual scalar charges were capped at one before multiplying by the shell fraction, each term with $x\ge q$ would contribute its full shell-weighted mass. The [last two columns](../checks/cut-scalar.txt) show those contributions and their running sum. Their total $0.000393247639634793$ still exceeds the budget. This is a sum over primes. The events can overlap. Capping after alignment is itself [unsafe for upper bounds](../SMOOTH.md#why-capping-the-hinge-directly-fails).

The uniform margin $1+0.184600-R+\Delta$ is below
$0.000391614828398307$. With the uncapped scalar tail, a placement-specific
test would therefore need more than $0.000719237889597190$ in additional
prefix margin. This comparison bounds the estimator only. It places no
upper bound on the true escape probability or on what a sharper prefix
test could certify. Changing the surviving weight, the prefix law or
the tail inequality can change the comparison.

Compile from this directory with assertions enabled and signed overflow trapping.

    c++ -std=c++17 -O3 -ftrapv scalar.cpp -o /tmp/scalar
    /tmp/scalar
