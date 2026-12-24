# NVJXNW · Conditional reduction and local theorem submitted on 24 December 2026

**Fahd AfwAllah** · [Version sent for review](https://github.com/srfahd/erdos-273/tree/72e40b47e5859b6fa856e5881fa90ada03a44ea0) · [Tracker](https://erdosproblemaday.com/problem/273)

## Submitted text

Erdős #273. Separate partial result building on Sergio Perez's ZPCDYK, submitted for critical review. This concerns the 375 case. It does not settle the unrestricted problem. It is distinct from H6GZ2R's 127-smooth cutoff and the bounds on divisors of 5040.

Fix residues 0,1,3,3,5,17,9 for 4,6,12,16,18,36,72 respectively and assume the residue for 10 is even. For all remaining distinct moduli m = p − 1 with p ≥ 5 prime and no size restriction, we obtain an exclusion of this representative CONDITIONAL on the rank comparisons, 96-cell bounds, support inequalities and low-price estimates in Perez's released Notes 1–25. The inputs have been used as published. We have not independently derived all of them. With the further reductions of Note 25 and the preceding notes, this would remove the 375 entry of Perez’s list of 19. The other 18 entries are not resolved here.

The new certificates use three assignment trees originally designed by Perez for 17 and 71. We check the completeness of the splits and the permitted permutations again for 17 and 9. We use new weighted inequalities, exact joint prices for 96, 108 and 192 and, in fifteen leaves, a further split by optimality and re-compression of the actual free positions modulo 1728. Fine profiles are bounded on old cells by taking their maximum. There are 1,172 original leaves and 1,191 integer certificates with 70,064 region terms. The least margin rounded down at scale 10^15 is 122621309. A clean replay and a second check of the changes of period are included. Please check the transfer of the earlier inequalities to the new domains in particular.

The linked pack.md is an independent theorem about this representative. It gives sharp local coverage for any finite selection of remaining admissible 3-smooth moduli above 72, without any upper limit. It includes a sharp simultaneous formula in the even-residue setting. In particular with 10 even, the minimum fraction left by these eight fixed classes plus the 33 further admissible 3-smooth moduli up to 10^6 is 22788449393/77396705280. The packing theorem uses only CRT and geometric sums.

Reproduction at commit 72e40b47e5859b6fa856e5881fa90ada03a44ea0 in srfahd/erdos-273, branch feat/certificado-global-273. For the independent theorem see patterns/pack.md, and run python3 -B patterns/pack.py and python3 -B patterns/odd.py. For the conditional computation see patterns/case375/README.md. This gives the hash and commands to prepare Perez's public release, then to run check.py with the external note-25 directory and --fast, followed by audit.py. The main verifier also has a slower Python path. The files with the same names in the two projects must stay in separate directories. No claim of independent human verification.

## Tools disclosed

OpenAI Codex (GPT-6) and its subagents derived the local formula, produced the new certificates, ran the verifiers and performed internal adversarial checks. The external numerical input and earlier methods are from Sergio Perez, credited in the text. Submitted at Fahd AfwAllah's direction. No claim of personal hand verification by Fahd.

## Links supplied

- <https://github.com/srfahd/erdos-273/blob/72e40b47e5859b6fa856e5881fa90ada03a44ea0/patterns/case375/README.md>
- <https://github.com/srfahd/erdos-273/blob/72e40b47e5859b6fa856e5881fa90ada03a44ea0/patterns/pack.md>
- <https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1>
- <https://erdosproblemaday.com/submission/zpcdyk>
