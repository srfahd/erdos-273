# DSTHRB · Partial result submitted on 24 December 2026

**Fahd AfwAllah** · [Version sent for review](https://github.com/srfahd/erdos-273/tree/cfd1e0e137f2d4f04e35755805dd1e03588aad1f) · [Tracker](https://erdosproblemaday.com/problem/273)

## Submitted text

Please treat this partial result on Erdős–Graham #273 as a strengthening of the smoothness and bounded-family parts of my submission H6GZ2R. The counting result on period 5040 in H6GZ2R remains separate. These deductions do not use the reductions of Sergio Perez or the hypotheses in NVJXNW. The unrestricted existence problem remains open.

Version cfd1e0e137f2d4f04e35755805dd1e03588aad1f on feat/certificado-global-273. Assume finitely many residue classes cover the integers with pairwise distinct moduli m = p − 1 for primes p ≥ 5.

1. Some modulus has a prime divisor at least 137. There is NO size restriction on m. More precisely, for the specified split distortion measure the mass avoiding every class whose largest prime factor is at most 131 exceeds 0.000161060055. By the private-point argument at least q moduli have the same largest prime factor q ≥ 137 and the same exact valuation, for some q with no upper cutoff.

2. A separate bounded conclusion gives at least 137 pairwise disjoint classes with the same largest prime factor 137 ≤ q < 5 × 10^11, each modulus below 10^148. The valuations are 1 or 2, at least 134 equal. Either 137 share a valuation or there are at least 122 of each and at least 258 in total. The reductions modulo m/q share a common point avoiding every original class at smaller largest primes. The prime need not be the same as in part 1.

The new step for the exhaustive prefix is a rectangular bound on the remaining digits above 5040. On each fibre enlarge the union of assigned one-coordinate restrictions to the capped sum of their widths. The complement is a product. For an additional class charge the product of the smaller of the remaining width and the class width on each coordinate. On assigning a pure class this increment is exactly the change in the enlarged union mass. On mixed classes it gives the required upper bound. This estimate is separate from the projected tariff savings, which still use the original classes.

The enumeration gives 19,458 roots. The second pass retries 630 and the third retries 163 with all their continuations. All 81,573 visits after 210 in the last pass close. At t = 0.186183 the escape bound already exceeds 0.000000281242. An additional first-moment deduction of 0.000160778813235128 comes from composite candidates beyond the first crossing of 4 × 10^11, grouped by residues modulo 255255. They have no effect on earlier minimum payments by divisor closure. This step raises the margin for the bounded-family theorem, whose exterior costs total at most 0.000160461316557.

Run from the root with Python 3.10+ and a C++17 compiler supporting signed 128-bit integers and signed overflow trapping.

    python3 -B -m cut.after.check --jobs 5 --rebuild
    c++ -std=c++17 -O3 -ftrapv cut/after/extra.cpp -o /tmp/ep273-extra
    /tmp/ep273-extra 131
    python3 -B -m cut.after.family

The first command can reuse the recorded stage and crossing inputs by omitting --rebuild. Please check the mathematical inequalities as well as the replay, particularly the combination of the projected survivor comparison, the rectangular bound and the first moment correction. No independent human verification is claimed.

## Tools disclosed

OpenAI Codex (GPT-6) and its subagents derived the new bounds, wrote the proofs and code, ran the checks on the Mac and performed internal adversarial reviews, including separate calculations for cofactors and exterior costs. Submitted at Fahd AfwAllah's direction. No claim of personal hand verification by Fahd.

## Links supplied

- <https://github.com/srfahd/erdos-273/blob/cfd1e0e137f2d4f04e35755805dd1e03588aad1f/cut/after/README.md>
- <https://github.com/srfahd/erdos-273/blob/cfd1e0e137f2d4f04e35755805dd1e03588aad1f/cut/after/rectangles.md>
- <https://github.com/srfahd/erdos-273/blob/cfd1e0e137f2d4f04e35755805dd1e03588aad1f/cut/after/extra.md>
- <https://github.com/srfahd/erdos-273/blob/cfd1e0e137f2d4f04e35755805dd1e03588aad1f/cut/after/family.md>
