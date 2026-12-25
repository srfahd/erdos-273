# NPAFCJ · Partial result submitted on 26 December 2026

**Fahd AfwAllah** · [Revision submitted](https://github.com/srfahd/erdos-273/tree/796b0187bd1bd4d75d382ad78fb12dea43da7a8e) · [Problem 273](https://erdosproblemaday.com/problem/273)

The form acknowledged receipt under identifier `npafcj` and placed this submission in the queue. The [prospective review page](https://erdosproblemaday.com/submission/npafcj) is subject to publication by the tracker. Receipt does not establish a verdict.

## Submitted text

Erdős #273 asks whether finitely many residue classes of distinct moduli m = p − 1, for primes p ≥ 5, can cover the integers. This is a new conditional partial result following 8C4DXR. The problem and even the full configuration 339 remain open. The linked revision is 796b0187bd1bd4d75d382ad78fb12dea43da7a8e.

For configuration 30 with odd 10 in Sergio Pérez's enumeration (ZPCDYK), there are 339 positions covered exactly once by the first six classes modulo 720. Translate by +1 so that 10 is even and the residues at 4, 6, 12, 16, 18 are 1, 1, 3, 2, 5 respectively. We assume the rank comparisons of Notes 7, 8 and 16 and the high bounds, assignment inequalities and remainder estimates in the Notes 1–25 archive as detailed in the linked proofs. We have not independently derived all those inputs.

The earlier reduction left 373 pairs of residues at 36 and 72 in eight signatures. We exclude six signatures containing 315 pairs, including the two most recent exclusions (11,2) and (0,11). The class at 36 must have parity opposite to 10. The classes at 36, 40 and 72 must each be disjoint from the class at 16. The 58 pairs left by these tests are exactly a36 in {11,35} and either a72 even with a72 not congruent to 2 mod 8, or a72 congruent to 46 − a36 mod 36. A relabeling on prime-power coordinates, permitted to depend on parity because every modulus is even, reduces these to (11,0), (11,6), (11,35). Whether any representative admits a covering remains open.

The weighted tests allow a different admissible vector of high charges in every branch. We first exclude the three even-even signatures and (2,11). In (11,2) the classes at 66 and 96 must be even and 108 odd. Intersections with 16 would leave three binary columns for 28 or 60. Pricing the two portions of binary rank two forces both residues to be 0 mod 4. We then split by halves while keeping the common high charges and the two monotone increments. This gives 38 terminal nodes. In (0,11) a narrow row changes the required fraction from one half to two thirds in one rank. We force 60 into half zero and exclude all four combinations of halves for 28 and 40 in 27 terminal nodes, leaving 66, 96 and 108 free.

Further results inside the two remaining signatures include the exclusion of the mode 0 family over 96 masks. In (11,0) two rational vectors have the same 549 integral low assignments. The second survives an additional comparison that refutes the first. A smaller domain with 50 wide and 27 narrow rows in one half excludes the family containing both examples for arbitrary admissible high charges, using 359 regional comparisons over the four possible useful regions of 66. Other low assignments remain open.

For review, start at patterns/residual339/README.md. Follow the extraction instructions linked there, then run `python3 -Bu patterns/residual339/check.py "$NOTE25" --fast` from the project root. The accelerated prices are optional. The point110 and domain110 directories have separate commands. Searches use floating point only to propose multipliers. The proofs use integer or rational replay. I especially request scrutiny of the narrow-row argument, simultaneous transport of whole and half profiles, and the use of common high charges in the reduced domain. No human verification or priority is claimed.

## Tools disclosed

OpenAI Codex (GPT-6) and its subagents developed the arguments, generated the certificates, ran the exact checks, and conducted adversarial reviews, including separate geometry counts and checks using the other binary increment. Fahd directed the research. No independent human verification is claimed. Pérez's stated inputs remain hypotheses.

## Links provided

- <https://github.com/srfahd/erdos-273/blob/796b0187bd1bd4d75d382ad78fb12dea43da7a8e/patterns/residual339/README.md>
- <https://github.com/srfahd/erdos-273/blob/796b0187bd1bd4d75d382ad78fb12dea43da7a8e/patterns/halves339/README.md>
- <https://github.com/srfahd/erdos-273/blob/796b0187bd1bd4d75d382ad78fb12dea43da7a8e/patterns/enclosed339/README.md>
- <https://github.com/srfahd/erdos-273/blob/796b0187bd1bd4d75d382ad78fb12dea43da7a8e/patterns/domain110/README.md>
- <https://github.com/srfahd/erdos-273/blob/796b0187bd1bd4d75d382ad78fb12dea43da7a8e/patterns/point110/README.md>
- <https://github.com/srfahd/erdos-273/blob/796b0187bd1bd4d75d382ad78fb12dea43da7a8e/patterns/mode0/README.md>
