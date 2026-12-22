# Products of two earlier primes in shifted-prime covers

**Fahd Afwallah** · 22 December 2026 · Partial results for [Erdős–Graham #273](https://erdosproblemaday.com/problem/273) · [Code and AI disclosure](../../README.md)

Consider a finite system of congruences with distinct moduli $m=p-1$, where $p\ge5$ is prime. Put $q=P^+(m)$, the largest prime factor of the **modulus**, and let $k(m)$ count the distinct prime factors of $m$ that exceed 7. Call a modulus exceptional if $q\ge101$ and $k(m)\ge4$.

**Uniform estimate.** At every placement of the classes, use the [distortion measure](../../PROOF.md) formed from the nonexceptional classes, with the multipliers below. The probability of the union of **all nonexceptional classes with $q\ge101$** is at most
$$
0.0076895643845486 .
$$
This includes arbitrarily many different primes in the system and all powers. The estimate does not require the system to cover. It bounds a probability under the specified measure, which depends on the system.

**Conditional theorem.** Any such cover containing the [specified 28 classes](../mixed/README.md#1-placement-and-measure) has **at least 347742 exceptional moduli**. The hypothesis on the residues is needed here. There is no upper cutoff on $q$.

The two claims use deterministic arithmetic. The existence of a cover is still open. In particular the uniform estimate leaves the earlier stages and the exceptional moduli to be controlled. The previous [statistical experiment](../test/README.md) is not used.

## 1. Uniform estimate

Work on a common period of all moduli. Take uniform conditional distributions through 7. The density caps at $11,13,17,19,23,29,31,37$ are respectively $1.48,1.49,1.52,1.47,1.61,1.59,1.57,1.60$, then $20/13$. At each prime distort against exactly the nonexceptional classes with that largest prime. This preserves the past marginal. If the list is empty use the uniform distribution at the prime.

At $q\ge101$, write $m=2hvq^e$ with $h$ 7-smooth and $v$ supported on primes strictly between 7 and $q$. For nonexceptional moduli $v$ is 1, a prime power or a product of two powers of different primes. Both calculations below bound the same stage payment after enlarging its list to all such $m$ with $m+1$ prime. Every union bound is over the actual finite system before enlarging the sums.

* Through 149 use the [pair average](finite.md), which keeps the two individual terms and their interaction in a common application of Jensen. Its scalar column including omissions gives $37252151958133/10^{16}$ for 101 through 149.
* Above 149 use the [average over divisors](high.md), which uses stochastic domination after conditioning on divisibility, then a sieve with the same phase across smooth states. Its [output](high.txt) gives $39643491887353/10^{16}$, including all primes beyond the finite computation.

Adding gives the asserted bound. In particular, if a covering system has no exceptions, its 97-smooth classes must cover at least $0.9923104356154514$ of the probability under this measure. One may switch comparisons at a different prime for a different bound since neither comparison changes the measure.

## 2. A cover with the prescribed classes

Use the placement, period $B=1058400$, union $U$ and weights on residues modulo 6 of the [earlier conditional theorem](../mixed/README.md#1-placement-and-measure). Complete the list of missing admissible 7-smooth classes as there. This does not change the exceptional list. Use the measure of §1. The weighted mass outside all 7-smooth classes is at least
$$
R=2584390525807429963970871432601/28460490127321448448000000000000.
$$
This is the [forest estimate](../rows/README.md). Restrict all later charges to the complement of $U$. The stages from 11 to 97 have unrestricted lists. The [twelve-row](../twelve/README.md) and [six-row](../rows/README.md) calculations give at most
$$
(8622674315347804+2403302570162712)/2^{57}
$$
in total, using twelve rows through 37. For $101\le q\le173$ use the weighted column in the [finite calculation](finite.md). For $q>173$ discard the survival discount and use the [scalar bound](high.md). The sum for nonexceptional classes above 97 is at most
$$
(41742673742379+30199527717246)/10^{16}
=0.0071942201459625.
$$
This leaves more than $0.0071039511246345$ for the exceptional classes to cover.

## 3. Individual charges

Let $W$ be the original row weight times the indicator outside $U$ on the uncompressed period. For $d=\gcd(m,B)$ put
$$
V_d=\frac{d}{B}\max_{j\bmod d}\sum_{\substack{0\le i<B\\i\equiv j\bmod d}}W(i).
$$
A single exceptional class costs at most $V_d(\prod_{p\mid m}c_p)/m$ by CRT and the conditional density caps, as in [the earlier charge calculation](../mixed/README.md#3-exceptions-on-the-original-residues). This holds for unrestricted exponents.

For $m>2\cdot10^9$ and $k(m)\le6$ the bound is at most
$$
1.61\cdot1.60\cdot1.59\cdot1.57\cdot(20/13)^2/(2\cdot10^9),
$$
since only four caps exceed $20/13$. For $k(m)\ge7$ use
$$
1.61^7/(2\cdot11\cdot13\cdot17\cdot19\cdot23\cdot29\cdot101).
$$
Indeed $q\ge101$ and each further prime introduces a ratio below 1. Both estimates are strictly below $77778885/10^{16}$.

For $m\le2\cdot10^9$ [exceptions.cpp](exceptions.cpp) enumerates the even 7-smooth part $n$, then the remaining prime powers in increasing order of their primes. The largest possible prime is at most $2\cdot10^9/(2\cdot11\cdot13\cdot17)$. The search skips $n$ if even $n\cdot11\cdot13\cdot17\cdot101$ exceeds the cutoff. When trying prime $p$ with $k$ earlier primes above 7 already present, the product after adjoining $p$ must still fit if multiplied by $p^{\max(0,3-k)}$. These tests only prune impossible branches. Check $m+1$ by a sieve. Round up at scale $10^{16}$ for the initial $V_d$, each successive multiplication by a cap and the final division by $m$.

The sieve finds 4594771 candidates. The largest 347741 rounded bounds sum to $71039465779479/10^{16}$. The next is $77778885/10^{16}$, already above the exterior bound. Thus by distinctness, if there were at most 347741 exceptional moduli, their contribution would leave weighted mass greater than $4.54\cdot10^{-9}$ uncovered. This proves the conditional theorem. The [exact comparison](../../checks/pairs-combined.txt) uses fractions.

## 4. Verification

Regenerate the earlier input certificates following [the previous instructions](../mixed/README.md), for the 7-smooth, twelve-row and six-row steps only. Follow [finite.md](finite.md) and [high.md](high.md) to reproduce the two tables. Then, from the repository root, run

    python3 -B -m reduction.pairs.combine

For a separate check of the charges, [replay.cpp](replay.cpp) sieves consecutive blocks of $j=m/2$ for the number of large factors and the primality of $2j+1$. Any omitted prime above 411999 would require a product exceeding the cutoff in a qualifying modulus. Compare the sorted costs since ties may be ordered differently by largest prime.

    work=$(mktemp -d)
    python3 -B -c 'from reduction.mixed.extra import phase
    for g,x in phase().items(): print(g,x)' > "$work/weights"
    for src in exceptions replay
    do
        c++ -std=c++17 -O3 -ftrapv reduction/pairs/$src.cpp -o "$work/$src"
        "$work/$src" < "$work/weights" > "$work/$src.out"
        cut -d' ' -f2 "$work/$src.out" > "$work/$src.cost"
    done
    cmp "$work/exceptions.cost" "$work/replay.cost"

The [period check](cell.cpp) independently rebuilds the 180 initial weights and 135 compressed rows. Continue in the same shell.

    c++ -std=c++17 -O3 -ftrapv reduction/pairs/cell.cpp -o "$work/cell"
    "$work/cell" > "$work/actual" 2> "$work/rows"
    cmp "$work/weights" "$work/actual"
    cmp reduction/test/prices.txt "$work/rows"
