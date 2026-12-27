# Independent transfer check for the even placements of 72 in case 339

**Fahd AfwAllah** · 28 December 2026

This audits a step in [Sergio Pérez's 27 December update](https://github.com/sergiopereez/erdos-273/blob/ed6ea538330d6f13715472b260fc74db45e1bc7d/updates/2026-12-27/README.md). His [case 339 proof](https://github.com/sergiopereez/erdos-273/blob/ed6ea538330d6f13715472b260fc74db45e1bc7d/updates/2026-12-27/case-339/TRANSITIONS.md) uses [our reduction](../residual339/README.md) to 58 pairs. We checked the geometric transfer for 54 of these and reproduced the arithmetic of his two comparisons eliminating even 72. We did not independently verify every earlier exclusion, the numerical high inputs, the payment schedules or the infinite remainder.

## Different geometries give two different direct prices

For the translated frame take residues 1, 1, 3, 2, 5 at 4, 6, 12, 16, 18 and assume even 10. Let $a$ be 11 or 35 at 36 and let $b$ be even at 72, excluding $2$ modulo 8. On odd integers swap residues 2 and 8 modulo 9 when $a=35$. On even integers subtract $b$ from the ternary coordinate modulo 9. On integers congruent to 0 modulo 4 toggle the bit of weight 4 if $b=4$ modulo 8. The images of the pair are $(11,0)$ and $(11,54)$, with multiplicities 36 and 18.

These maps preserve the first five classes. Each map extends to arbitrary moduli of the cover by retaining higher prime-power digits. The ternary permutation can depend on parity since every allowed modulus specifies parity. For each exponent within the changed digits the map respects congruence at that depth. At a greater depth the unchanged digits preserve congruence as well. In a common multiple of the period and 720, the bijection carries each class to a class of the same size and same modulus. In particular $(11,6)$ maps to $(11,54)$ while preserving the names of all three even regions.

Use the free domain modulo 144 after removing the five prescribed classes and the pair. In region $z$ (three times parity plus residue modulo 3), write $H(z,d)$ for the largest number of remaining positions having a common residue modulo $d$. Our [independent enumeration](audit_339_transfer.py) checks every divisor of 144. The sorted row widths agree between the two representatives. The $H$ tables agree except in region 0 at divisors 4 and 12, where the maxima are 10 for $(11,0)$ and 12 for $(11,54)$. Regions 1 and 2 have identical records within each geometry.

For a mixed label $m$, the direct bound before the change of law is $H(z,\gcd(144,m))/\operatorname{lcm}(144,m)$. Each compatible position modulo 144 gives exactly one lift modulo the least common multiple by the Chinese remainder theorem. The bound also applies on any selected subset. Thus both geometries can use 12 in the two differing entries. Using 10 for both would be unjustified. The two Pérez replays use $(11,54)$ for this direct bound and preserve all active cap markers when clipping the other mixed prices. Ordinary pure prices and compressed widths agree between representatives. Indeed a pure modulus with greatest common divisor 4 or 12 with 144 would itself have to be 4 or 12, since its powers of 2 and 3 would both be below the exponents in 144. Both have already been removed.

## Reproduction and limits

Use Python 3.10+ with assertions enabled. The transfer check requires only the standard library.

~~~sh
python3 -B audit_339_transfer.py
~~~

Compare [transfer.txt](transfer.txt). For the weighted comparisons follow the [update instructions](https://github.com/sergiopereez/erdos-273/blob/ed6ea538330d6f13715472b260fc74db45e1bc7d/updates/2026-12-27/README.md#reproducing-the-update) and verify the input hashes before executing the release code. Use absolute environment paths BASE_DIR and UPDATE to the extracted base and update directories, PAT to the [pinned patterns](https://github.com/srfahd/erdos-273/tree/0b9ad547cadf0eeb1c2d89a1397353e89d33f663/patterns) and NOTE25 to the prepared Note 25 directory. Install the optional integer accelerator for the fast run.

~~~sh
sh replay.sh --fast
~~~

This [wrapper](replay.sh) runs the released programs, compares their complete outputs with their expected files and our copies, and prints [these totals](replay.txt). Omit the fast option for slower Python integer arithmetic. The first comparison logically needed is [even 108](even-108-twelve-recheck.txt), which assumes the prior deductions under odd 108 and uses 12 certificates and 645 weighted tests. The next is [odd 72](odd-72-recheck.txt), which assumes even 108 and uses 7 certificates and 361 tests. Their least normalized margins, multiplied by $10^{15}$ and rounded down, are 10183362979 and 1503869451 respectively. This is a replay of the released arithmetic. Only the transfer check above is a separate implementation. The four remaining placements with odd 72 need the additional steps in Pérez's proof.

## Replay of the odd branch and of the complete update for 339

We also verified the SHA-256 digests of the [two release archives](https://github.com/sergiopereez/erdos-273/releases/tag/partial-2026-12-27) against the [pinned manifest](https://github.com/sergiopereez/erdos-273/blob/ed6ea538330d6f13715472b260fc74db45e1bc7d/updates/2026-12-27/SHA256SUMS). We ran the author's comparison replay against the original patterns at `0b9ad54`. The [full transcript](case339.txt) ends in a successful comparison with the expected output for the final 236 leaves. To reproduce it, use the paths above and point `BASE` at the original 26 December base ZIP.

~~~sh
python3 -Bu "$UPDATE/replay.py" "$BASE" "$NOTE25" "$PAT" --run case339 --fast
~~~

| Stage of Pérez's update | Comparisons or leaves | Weighted tests | Lowest margin rounded down at scale $10^{15}$ |
|---|---:|---:|---:|
| Even 108 | 12 | 645 | 10183362979 |
| Odd 72 | 7 | 361 | 1503869451 |
| Three restrictions | 3 | 179 | 76117459533 |
| Half 0 for 28 | 105 | 5754 | 1202028426 |
| Final exclusion | 236 | 12802 | 206327556 |

The first two steps dispose of the even choices of 72 given the [earlier deductions](https://github.com/sergiopereez/erdos-273/blob/ed6ea538330d6f13715472b260fc74db45e1bc7d/updates/2026-12-27/case-339/TRANSITIONS.md). For odd 72 the [four pairs reduce to one](../residual339/README.md#reduction-to-three-representatives). The next three comparisons force distinct ternary digits at 30 and 42, residue 0 modulo 4 at 60 and even 88. After the restriction at 28, the last tree handles the digit at 112 and the alternatives at 108. These last steps are Pérez's work. The runner compares their complete outputs to the references inside the packages.

Thus **Pérez's conditional exclusion covers all three of the representatives left by our NPAFCJ submission**. The update replay checks archive identities and executes the new inequalities. It does not derive all the hypotheses in the [dependency list](https://github.com/sergiopereez/erdos-273/blob/ed6ea538330d6f13715472b260fc74db45e1bc7d/updates/2026-12-27/case-339/INPUTS.md). In particular we make no claim to a new exclusion of 339. Our [reconstruction of an earlier step](../rederive339/README.md) reduces dependencies inside the tree for (11,2).

