# A dual lower bound on the six-row program

For the specific 28-class placement and row weights in the row calculation, the finite linear programs satisfy
$$
\sum_{101\le q\le 997}D_q \ \ge\ 549324980908840/10^{17}
=0.00549324980908840.
$$
This bounds the optimum of the chosen sufficient test from below. It imposes no necessary condition on actual covers. It leaves space below the target 0.011835 for the full range from 101 through 200000.

## A choice of addresses

At each $q$ choose a row $j$. For every type A cofactor use the parity of $j$, and for every type B cofactor use $j$. The sum of maxima in the program dominates the cost at these fixed addresses for every feasible payment. In row $j$ the total payment equals $g(Z)$, with $g(z)=(20z-7)_+/13$ and $Z$ the sum of all weights. In each of the other two rows of the same parity the total paid by A is at least $g(Z_A)$, where $Z_A$ is the sum of A weights. Indeed, payments to B cannot exceed $(20/13)(Z-Z_A)$. Thus
$$
D_q\ \ge\ \max_{0\le j<6}\mathbb E\big[
 v_{T,j}g(Z)+(v_{T,j+2}+v_{T,j+4})g(Z_A)
\big],
$$
with row indices reduced modulo 6. The maximum stays **outside** the expectation. Here $Z,Z_A$ use only powers $q^e\le10^{14}$ and both are defined to be zero for $T>10^{60}$.

## Conditioning by multiplicity

Write $T=SR$ with $S$ 7-smooth and $R$ supported on primes from 11 up to but excluding $q$. Put $k=\Omega(R)$, counting prime factors with multiplicity. Retain only $S\le10^{12}$ and $k\le14$. These are states in the program since $10^{12}\cdot2000^{14}<10^{60}$. Their smooth components have probability $8/(35S)$. The row factors $v_{T,j}$ are constant given $S$, because the prices depend only on $\gcd(S,1058400/6)$.

Keep only moduli of the form $2iq$ with $i\le N=10^8$ and $2iq+1$ prime. Such a modulus is of type A if $3\nmid i$ and of type B otherwise, in which case its cofactor is $6(i/3)$. Deleting terms is safe by monotonicity. Let $X$ count retained active A moduli and $Y$ count **all** retained active moduli at $S,R$. Put
$$
P_k=\Pr(\Omega(R)=k),\quad
A_{S,k}=\mathbb E_R[X\,1_{\Omega(R)=k}],\quad
F_{S,k}=\mathbb E_R[Y\,1_{\Omega(R)=k}].
$$
By conditional Jensen, the expectation of the first hinge given $S$, restricted to multiplicities at most 14, is at least
$$
\frac1{13q}\sum_{k\le14}(20F_{S,k}-7qP_k)_+ .
$$
Use $A_{S,k}$ in the second hinge. Equality is unnecessary.

## Computing these coefficients

For a fixed $q$ and an integer $r$ supported on primes $11\le p<q$, use
$$
G_r(z)=\sum_{k=0}^{14}\Pr(r\mid R,\ \Omega(R)=k)z^k
\pmod{z^{15}}.
$$
If the multiplier at $p$ is $c_p=a/b$, the unrestricted probability generating function at this prime is
$$
\frac{bp-a+(a-b)z}{b(p-z)}.
$$
Their product $G_1$ has coefficients $P_k$. When $p\nmid r$, imposing $p^e\mid R$ replaces the factor at $p$ by its tail. The resulting recurrence is
$$
(bp-a+(a-b)z)G_{rp^e}(z)
=\frac{a(p-1)z^e}{p^e}G_r(z).
$$
The program tracks upper and lower bounds on each coefficient, rounding outward on the scale $10^{16}$. The term involving $a-b\ge0$ is subtracted when solving this last recurrence, so the two bounds on the preceding coefficient switch roles there. The accumulation uses lower bounds on the positive terms and upper bounds on $P_k$ in the negative term.

Loop through each possible $r\le N$ in increasing prime-factor order, then through 7-smooth $h$ with $hr\le N$. Add the coefficients of $G_r$ to both tables at $h$ when $3\nmid h$ and $2hrq+1$ is prime. Add the coefficients to the second table alone when $3hr\le N$ and $6hrq+1$ is prime. The two tables become $A_{S,k}$ and $F_{S,k}$ after prefix sums in the four smooth prime directions. Primality is checked by sieving the progression $2iq+1$, preserving a prime equal to the sieving divisor itself.

Finally multiply by the actual row weights and $8/(35S)$ and round down in units of $10^{-17}$ separately for each $S,j$. The test sums over $S$ before maximizing in $j$, and over primes after maximizing. All calculations determining the bound use integers.


## Reproduction

Generate `prices` with `table.py` in the row calculation and verify the resulting file with `verify.py`. The same prices are included in [the test directory](../test/prices.txt). From this directory use a temporary directory to keep the executable separate.

```sh
work=$(mktemp -d)
cp ../test/prices.txt "$work/prices"
cp toy.py "$work/"
clang++ -O3 -std=c++17 -ftrapv lower.cpp -o "$work/lower"
cd "$work"
./lower 100000000 997
python3 -B toy.py
```

The C++ columns are prime, number of large parts $r$, number of pairs $(h,r)$ with a contribution, maximizing row, lower numerator for that prime, cumulative lower numerator and cumulative decimal. The Python cross-check for the three primes 101, 103 and 107 uses $N=100000$, a sieve of all integers through the required range, and direct convolution of discrete probability mass functions with a shared exact denominator. It checks that the directed lower estimates are below the exact values by less than $10^{-11}$.
