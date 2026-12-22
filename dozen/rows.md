## First-digit tariffs on six and twelve rows

The first-digit estimates for primes from 11 through 37 use the same list and multipliers as the scalar calculation. All other terms retain their earlier bounds. For each prime the estimate can choose between six and twelve rows independently of the choices for other primes.

Fix the row modulus $m=6$ or $12$. Keep the residue modulo $m$ when compressing each indicator layer of the weight. The order within each row is the six-row order with the digit at place value 2 omitted for $m=12$. For a residue $x$ use the index
$$
g=\gcd(\lfloor x/(m/3)\rfloor,48/m)\gcd(\lfloor x/3\rfloor,3)\gcd(x,35).
$$
There are $D_g$ residues at this index across all rows and $D_g/m$ per row. Write $c_{g,r}$ for the combined count of compressed indicators in hundredths, so the price is $c_{g,r}/(100D_g)$. The layer budget on each row modulo 6 also applies to every row modulo 12. In particular every price is at most $1/m$.

For an eligible modulus $fq$ let $d=\gcd(f,m)$ and $i=f/d$. Then $\gcd(i,m/d)=1$. In state $T=t$ the term is active precisely when $i\mid t$, and reaches the rows with a single common address modulo $d$. Here $T$ uses the digits remaining after the row is fixed. It has the original scalar law, since the early prime coordinates are uniform. The term's address is shared by all states and all layers.

### Scalar credit

Let $a=100a_q$, $D=100q$, and $L(z)=(az-(a-100)q)_+$. In state $t$, write $u,v,w,x$ for the active counts of types $2,4,6,12$, respectively. In six rows $v=x=0$. Define
$$
B(t)=\frac{L(u+v+w+x)+L(u+w)+2L(u+v)+2L(u)}{12D}.
$$
With every price replaced by $1/m$, the mean loss over the rows is at most $B(t)$. Indeed, move each address to zero one row digit at a time. At each step fix the other digits. A summand either ignores the digit, vanishes, or uses one value. The sum of a convex hinge over the digit is largest when all single-value contributions are together. With all addresses at zero, the counts in the rows give the displayed expression. For six rows it reduces to $(L(u+w)+2L(u))/(6D)$.

The expectation of $B(T)$ is exactly the original scalar first-digit expectation before any survivor discount. To see this, attach the digits of a uniform independent row to the front of the zero runs of $T$ at 2 and 3. The extended runs still have the ordinary geometric laws. Divisibility by $f$ in the extended product is equivalent to a zero address modulo $d$ and $i\mid T$. This uses the same eligibility list on both sides. Consequently we may subtract the expectation of $B(T)$ restricted to $T\le M$ and replace only those states by new payments. States above $M$ require no additional approximation.

### Payments

For each retained state and each row, choose nonnegative payments totaling $L(u+v+w+x)$ in units of $1/D$, with capacity $a$ per active term. Removing any $z$ terms with incompatible addresses or absent moduli removes at most $az$ units. The remaining payment dominates the hinge of the remaining count. Multiply by the state probability and row price. For each label, sum over all states and all rows at each address before maximizing over the address. The sum of these maxima bounds the retained loss.

Labels with $i\le K$ are tracked individually. For $t\le J$ use a separate pooled label per state and type for the remaining active terms. Such a label has their combined capacity, and its payment in every row can be divided equally among its terms. The cost for arbitrary addresses is bounded by the maximum of the pooled column, by averaging. For $J<t\le M$ use a row-independent order of types, either $12,6,4,2$ or $12,4,6,2$, skipping absent types. Within each type pay the tracked indices in increasing order first. The remaining payments can be pooled by index $g$ and type, since their row vectors are proportional to a common price vector there.

The tariffs use arbitrary reference counts to propose payments by projected gradient. A fixed proposal, after integer verification, applies to any new counts. Any subset of the tariffs may be tested. For either row modulus one may permute the three residues modulo 6 within each parity. In twelve rows one may independently permute the two residues modulo 4 within each parity. By CRT these operations permute the rows and induce bijections on the addresses of every type. The verifier may therefore reorder a count matrix this way when seeking a nearby reference. The distance function only selects candidates.

### Integer bounds

Take $U=10^{18}$, $F=10^6$ and the usual scale $H$. Each recursion path for $t\le M\le4\cdot10^{11}/12$ has at most $11+\lfloor\log_2 M\rfloor<64$ downward probability roundings, all at factors at most one. For the resulting integer $s_t$,
$$
s_t/U\le \Pr(T=t)\le(s_t+64)/U.
$$
The credit rounds $s_t B(t)$ down per state and rounds the sum down after multiplication by $H/U$. For small states each proposed payment is converted to an integer $k$ in units of $1/(DF)$. Unpaid units are assigned to available capacities. The program checks the exact total and all capacity intervals in every row. Each contribution to the table rounds $(s_t+64)k/(DF)$ up. Large states use the corresponding formula for integral payments in units of $1/D$. After summation by label, index and row, round each coefficient up after multiplying by $H/(UD_g)$. Multiplication by $c_{g,r}$ now gives an upper bound in units of $1/(100H)$. The verifier subtracts 100 times the rounded credit and minimizes this difference separately for each prime. Neither convergence nor numerical accuracy of the real iteration is required.
