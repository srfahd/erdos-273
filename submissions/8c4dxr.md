# 8C4DXR · Partial result submitted on 25 December 2026

**Fahd AfwAllah** · [Version sent for review](https://github.com/srfahd/erdos-273/tree/fd9a6854873cfa2a9beb9519fddcd5ad1c230946) · [Tracker](https://erdosproblemaday.com/problem/273)

The form acknowledged receipt and placed the submission in the queue. The [prospective review page](https://erdosproblemaday.com/submission/8c4dxr) is subject to publication by the tracker. Receipt does not establish a verdict.

## Submitted text

Erdős #273 asks whether finitely many residue classes of distinct moduli m = p − 1, p ≥ 5 prime, can cover the integers. This is a partial result. The general question and the full 339 case remain open. The linked version is fd9a6854873cfa2a9beb9519fddcd5ad1c230946 on srfahd/erdos-273.

A local theorem can be checked without any outside certificate. Suppose the classes at 4,6,12,16,18 have residues 1,1,3,2,5 and those at 10,22,28,30,40,42,60 are even. Those twelve classes leave at least 15170 positions uncovered in 55440, sharply. Adding arbitrary classes at 36 and 72 gives the sharp minimum 12860. A covering containing the twelve classes must have reciprocal sum at least 64957/55440. The short proof in patterns/case339/overlap.md counts two sets of rows modulo 720 and lifts by 7 and 11. A matching example and a separate CRT check are included. The question about reciprocal excess in the original forum motivated this calculation.

Conditional general bounds. Using the 671 supplied assignment rows and the per-prime inputs in Sergio Pérez's Notes 7–8 (ZPCDYK), one active largest prime factor in the sense of Note 8 must lie in [173, 10^8]. With the divisor 55440 from Notes 8–9 the period is at least 5.191 × 10^65. The new step retains prime identities, including the joint first-power discount, and optimizes the log cost with indivisible prime choices. The first 34 primes from 13 through 167 together are insufficient even with the remote allowance. The least deficit is 2249517775402405365251138689 × 10^(−32). The all-row budget 207403 in units of 1/1024 bit fails. Please check patterns/support/README.md and check.py --global-only with the indicated table path. We use the external estimates as hypotheses. We have not independently derived the full chain of these results.

Further conditional results use the comparisons and inputs of Notes 7, 8, 16 and the Note 25 archive. For Pérez's configuration 30 with odd 10 (339 single hits in 720), translate by +1 so that 10 is even and the five specified residues above hold. Our two new support certificates require at least 57 active primes, one at least 311, and period at least 1.047 × 10^125 including the factor 11 from Note 9. Seven rational certificates force the presence of 28,30,36,40,42,60,72 and even residues at all of them except that 36 and 72 have no parity restriction. A separate 29-leaf calculation forces 22 with even residue. It varies the caps at 7 and 11 with earlier address conditions of 28 and 88, retaining the forced intersections among six pure moduli. This is the step that makes the local twelve-class result applicable. If 36 and 72 are both even, each must avoid the class at 16. Of 2592 pairs of residues for 36 and 72, only 373 remain after irredundancy and the seven new profile exclusions. The binary split also removes a family containing an earlier feasible example. A different fractional example passes 90270 comparisons, but fixing its high vector and requiring 28 to choose a single half rules it out. Other high vectors remain possible.

The first link gives the commands to extract Pérez's release. Run roots.py and pairs.py in patterns/case339, check.py in patterns/adaptive339, patterns/binary339 and patterns/support with that external note-25 path. All comparisons use integers or fractions. The search programs use floating point only to propose multipliers. The most useful checks would be the active-stage accounting and the adaptive change of caps. The separate reduction/grouped note gives a divisor calculation through 251. Its count of 1,036,560 exceptional moduli requires the specific 28 classes of placement 127-15 and does not apply to all configurations.

The same revision adds short explanations requested in the reviews of NVJXNW (patterns/case375, domain transfer lemma) and DSTHRB (cut/after/rectangles.md, use of true survivors). No claim of human review or priority.

## Tools disclosed

OpenAI Codex (GPT-6) and its subagents developed the arguments, wrote and ran the searches and rational checkers, and performed adversarial reviews, including separate counts and a dynamic-programming check. Fahd directed the research. No independent human verification is claimed. Pérez's supplied estimates remain external hypotheses.

## Links provided

* [Active primes and period](https://github.com/srfahd/erdos-273/blob/fd9a6854873cfa2a9beb9519fddcd5ad1c230946/patterns/support/README.md)
* [Local overlap theorem](https://github.com/srfahd/erdos-273/blob/fd9a6854873cfa2a9beb9519fddcd5ad1c230946/patterns/case339/overlap.md)
* [Compulsory classes and pairs](https://github.com/srfahd/erdos-273/blob/fd9a6854873cfa2a9beb9519fddcd5ad1c230946/patterns/case339/README.md)
* [Adaptive parameters](https://github.com/srfahd/erdos-273/blob/fd9a6854873cfa2a9beb9519fddcd5ad1c230946/patterns/adaptive339/README.md)
* [Binary split](https://github.com/srfahd/erdos-273/blob/fd9a6854873cfa2a9beb9519fddcd5ad1c230946/patterns/binary339/README.md)
* [Fractional point and integral obstruction](https://github.com/srfahd/erdos-273/blob/fd9a6854873cfa2a9beb9519fddcd5ad1c230946/patterns/obstruction339/README.md)
* [Grouped divisors](https://github.com/srfahd/erdos-273/blob/fd9a6854873cfa2a9beb9519fddcd5ad1c230946/reduction/grouped/README.md)
* [Pérez archive](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1)
