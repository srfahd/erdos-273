# H6GZ2R · Partial result submitted on 24 December 2026

**Fahd AfwAllah** · [Version sent for review](https://github.com/srfahd/erdos-273/tree/9f52bad6182fe1ee00014d75ca40900c39e1da7b) · [Tracker](https://erdosproblemaday.com/problem/273)

## Submitted text

Partial update to my MZK6SK submission on Erdős–Graham #273. Please review version 9f52bad6182fe1ee00014d75ca40900c39e1da7b on branch feat/certificado-global-273. The unrestricted existence question remains open. This submission is independent of the prescribed placement in SJ444F and of the conditional reductions in Sergio Perez's ZPCDYK.

Can finitely many residue classes cover the integers with pairwise distinct moduli m = p − 1 for primes p ≥ 5? I claim the following necessary conditions for any such cover.

1. No 127-smooth cover exists, with no bound on the sizes of the moduli. The prior cutoff was 113. The new ingredient is a projected survivor bound. For a small modulus m whose quotient by gcd(m,5040) is a prime power, compress the extra digits first. In a layer, on the specified projection, the missing tuple becomes the last tuple. Conditioning on an earlier run ending within the grid gives an explicit reduction of the upper price. Monotonicity with a common order of sorts permits the cellwise minimum of seven such upper bounds. The projected test and exhaustive search give escape mass above 0.000054556525 under the specified measure. Of 8443 roots, 136 and then 23 passed to retries. The last pass has no open branch. The private-point argument forces at least q moduli with the same largest prime factor q ≥ 131 and the same exact valuation, without an upper bound on q.

2. A separate bounded conclusion. At least 131 pairwise disjoint classes have the same largest prime factor q with 131 ≤ q < 5 × 10^11, all moduli below 10^160, valuations at q one or two, at least 127 of one valuation. Their reductions modulo m/q share a point avoiding all classes at smaller largest primes. Unless 131 share a valuation, there are at least 239 members, at least 109 of each valuation. The prime need not be the same as in the private-point argument. The four exterior charges total at most 0.000054389703254.

3. An independent finite result extending the six-modulus counts in ZPCDYK. The 25 admissible divisors of 5040 leave at least 871 gaps in 5040. Fewer than 900 require all six initial classes and one of three labelled graphs. The maximum number of singletons is 3577 with all 25, or 3783 allowing omissions. For Perez's eight prescribed residues ending with 17 at 36 and 9 at 72, at least 1042 gaps remain. Matching witnesses are included.

From the repository root at this commit, with Python 3.10+ and Clang supporting signed 128-bit integers, run

    python3 -B -m cut.next.check --jobs 5
    python3 -B -m cut.next.family
    c++ -std=c++17 -O3 -ftrapv patterns/verify.cpp -o /tmp/patterns273
    /tmp/patterns273
    python3 -B patterns/examples.py

Add --rebuild to the first command for the slower regeneration of all stage, payment and first-crossing data. The separate direct test in cut/next/projected.md compares shell counts on expanded periods. That test is only a diagnostic. In particular I would welcome a check of the conditional sorted-survivor comparison, of its use with both row tariffs and of the earlier distortion estimates, as the MZK6SK review mainly reproduced the programs. No independent human verification is claimed.

## Tools disclosed

OpenAI Codex (GPT-6) and its subagents developed the new arguments, wrote the proofs and code, ran the checks locally and performed internal adversarial reviews, including separate counts and recomputation of the exterior charges. Submitted at Fahd AfwAllah's direction. No claim of personal hand verification by Fahd.

## Links supplied

- <https://github.com/srfahd/erdos-273/blob/9f52bad6182fe1ee00014d75ca40900c39e1da7b/cut/next/projected.md>
- <https://github.com/srfahd/erdos-273/blob/9f52bad6182fe1ee00014d75ca40900c39e1da7b/cut/next/family.md>
- <https://github.com/srfahd/erdos-273/blob/9f52bad6182fe1ee00014d75ca40900c39e1da7b/patterns/README.md>
