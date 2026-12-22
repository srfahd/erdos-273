# Why projection bounds alone fall short at 181

Take the [two-level profile](README.md) with $k=124$ and the [18 prescribed classes](../weights/fit.cpp). Let $V$ mean actual avoidance of just those 18 classes. There exists a probability law on earlier coordinates satisfying the upper conditional density bounds of the profile, and one fixed assignment of distinct eligible moduli with largest prime 181, for which
$$
\mathbb E[1_V g_{c_{181}}(\alpha)]\ge0.000688239307393189.
$$
Here $\alpha$ is the fraction of digits at 181 covered on the earlier fibre. This exceeds the certified lower bound on prefix escape. The law need not arise from distortions against preceding classes. No restriction $\alpha\le\theta_{181}$ is imposed. The example limits this relaxation and gives no lower bound for the actual cost of a candidate cover.

## An earlier law

Center all coordinates at $-1$. Use independent prime coordinates. Through 7 use uniform digits. At each prime 11 through 113 give the matching first digit probability $a_p/p$, the matching next digit probability $b_p/p$ given a matching first digit, and distribute the remaining mass uniformly among other choices. All other digits are uniform.

For $127\le p<181$ use the same rule with $a_p=\min(p,c_p)$ and $b_p=c_p/a_p$. Its joint density is at most $c_p$, and the matching probabilities through $j$ digits are $\min(1,c_p/p^j)$. Infinite sequences of digits can be projected to all powers needed for the finite congruences. Here
$$
c_p=\frac{100p^2}{(100-x_p)\min((p-124)^2,(p-126)(p-120))},
$$
with $x_p$ equal to 57 at 127, 35 at 131, 25 through 139 and 14 thereafter in this interval. The first digits at 127, 131 and 137 always match.

## A single assignment

Let $T$ be the valuation product of $y+1$ through 113. Retain even states $T\le30\,000\,000$. For every even 113-smooth $u\le20\,000$ take
$$
m=181uv,\qquad v\mid127^2\cdot131\cdot137\cdot139\cdot149\cdot151\cdot157\cdot163\cdot167\cdot173\cdot179
$$
with $m\le9\cdot10^{18}$ for which the sufficient primality test in [the verifier](rigidity.cpp) succeeds. Each has $m+1$ prime. Indeed the test finds a unit modulo $m+1$ of exact order $m$ by testing all prime divisors of $m$, which forces primality by Euler's theorem.

Use the address $-1\bmod uv$ and independently choose one uniform digit at 181 per modulus. With $n$ active moduli the mean uncovered fraction over these choices is $(180/181)^n$. Jensen's inequality and $c_{181}<12$ give
$$
\mathbb E_{\rm digits}[g_{c_{181}}(\alpha)]\ge (1-12(180/181)^n)_+ .
$$
Averaging over earlier points proves existence of one fixed assignment with at least the integrated lower bound.

The verifier uses the nine independent indicators for primes 139 through 179 and for $127^2$. For each mask it computes $n$ by adding terms with that mask or a submask and summing over divisors $u$ of $T$ by prime-power prefix sums. Conditional on $T$, the residue of $y$ modulo 5040 is uniform in the shell $\gcd(y+1,5040)=\gcd(T,5040)$ by the uniform small coordinates. Use the exact surviving fraction there.

State and mask probabilities round down in units of $10^{-18}$. Powers $(180/181)^n$ round up in units of $10^{-15}$. All other probability products round down. The [output](../checks/cut-rigidity.txt) uses 458,672 retained states. Run from this directory.

    c++ -std=c++17 -O3 -ftrapv rigidity.cpp -o /tmp/rigidity
    /tmp/rigidity
