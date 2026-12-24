# A limit on trial division for 127-15

For this placement, the recorded early estimate and the reference weights
$b=(1,0,1,0.94,1,1)$ leave $0.012364431626$ (rounded up) for primes from 101
through 200000 after the two fixed charges. Consider the [six-row payment
program](../rows/README.md) with the following relaxation. At stage $q$,
keep all candidate moduli $m$ such that $m+1$ has no **proper** prime divisor
through 997. Some composites survive. This increases the demand that must
be met by the payments.

Even the stages $101\le q\le541$ of this relaxation require at least
```math
1242433291378781/10^{17}=0.01242433291378781.
```
This exceeds the budget even if the truncation charge of $0.000026$ is
waived while keeping the $0.000481$ tail. Improving the allocation of
payments alone cannot close this gap. The comparison concerns this
particular screen, reference law, placement and budget. It gives no
obstruction for a more selective primality test and no conclusion about
the existence of a covering system.

Apply the [dual lower bound](../dual/README.md) with the prices for this
placement and the weights $b$. The same proof works with any candidate
list. Keep first powers only, $m=2iq$ with $i\le10^8$. Use the same
multiplicity cutoff 14 and smooth cutoff $10^{12}$. For each $q$ use one
fixed row and its parity for all addresses before taking expectations.
The checker maximizes the resulting lower bound over these six choices
after summing over the smooth states. The arithmetic and outward rounding
are unchanged from the dual calculation.

From the repository root, run

    python3 -B reduction/robust/screen.py

The [replay](screen.txt) reports the cumulative lower numerators at four
upper limits on $q$. The checker compiles a temporary copy of the dual
calculation with the changed weights and sieve limit, and compares the
result with the recorded [early fraction](runlog).
