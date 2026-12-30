# Six placements with the first witness set on the half of 28

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem), the word `0100100`, [geometry `555T`](../loss0100/README.md#geometry) and orientation `101`. Let 150 be in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42 modulo 6. Use the [two grid tests](../liftR1/README.md#two-tests-on-the-same-grid) and the [quarter numbering](../oneFull/README.md#conditional-theorem) with 40 in quarter 1. Suppose the sets of witnessing quarters are $A=\lbrace 0,2\rbrace$ and $B=\lbrace 0,1,2,3\rbrace$.

**The classes at 250 and 270 occur and are odd. The classes at 198, 330, 378 and 396 occur in $R_1$.** Moreover 270 lies in $R_0$ or $R_1$. The [two further comparisons](../left270/README.md) determine which of the two.

## Proof

Use [the placement of 126](../force126T/README.md) in $R_1$. Since $A$ misses a quarter, [the distinct-digit theorem](../allLeft/README.md) gives agreement of 70 and 210 modulo 5. Their digits at 7 differ since 210 has a private point on a second-test fibre. Use the [local replacement](../liftR1/README.md#two-tests-on-the-same-grid) on each fibre of $R_0$ outside $A$, removing 150. The other active low positions retain their types and binary and ternary supports. The region $R_1$ is unchanged. The pair 70 and 210 therefore shares its digit at 5 throughout that region.

In [transformed coordinates](../routes389/README.md#proof) let $z=0,1$ denote the images of $R_0,R_1$, with residues 0 and 4 modulo 6. Normalize the third of 126 to zero in region 1. The tag `omit-m` tests absence **or** the indicated displacement of $m$. Assign a nominal small address to an absent class.

1. Test 250 and 270 separately for absence or even parity in the original coordinates. Require odd transformed parity for the label under test. Test 378 and 330 separately for absence or placement outside region 1, forbidding transformed residue 4 modulo 6 to that label. These four comparisons use none of the six placements being proved. A class at 270 on the progression covered by 6 could be deleted without changing either witness set, so it too is excluded by the first step.
2. Now keep 250 on the large parity, 270 in either large region and 330 in region 1. Test 198 and 396 separately for absence or placement outside region 1. Leave 378 free. Neither test assumes the result of the other.

No address of 280, 420 or 600 is required. Write $q$ for a binary eighth, $j$ for a ternary ninth and $s$ for 0 in the first step or 1 in the second. Before marking targets, count the following compulsory individual lengths, including multiplicities on fibres where the low digits were reassigned.

```math
\begin{aligned}
1000a &=200+8s+200[z=0]+40[q\text{ odd}]+200[q\bmod4=1]
             +240[z=0][q\text{ even}],\\[1pt]
7b&=[q\text{ even}]+z(1+[3\mid j]),\qquad 11c=1+z .
\end{aligned}
```

Here the 240 in the first line counts 60 and the shortened 150. The marks at 7 are 70 everywhere and 210 throughout region 1. Mark 330 at 11 in region 1 only in the second step. It has residual type 55, which is fixed in the two grid tests.

Apply the [enlarged event bounds](../six/events.md) and [grouped prices](../group420/README.md#grouping-the-targets) for the two marks in region 1 if $2\gamma_7/7\le1$. Otherwise use ordinary prices and treat 210 as the second mark with its own suppression interval. These are precisely the choices of [the full-region diagnostic](../fourTwo/README.md#retaining-the-common-digit-in-the-full-region), here with the projected restrictions above and with the additional length and mark in the second step. No test straddles the boundary of the grouped support. For 150 the retained binary length in a whole-region test is $1/4$ on the full axis. In each smaller test its trace is full or empty. Use [the same compression](../sixQuarters/README.md#three-quarters-in-a-mixed-test) with that length. The mixed intersection credit is evaluated before compression. All six final margins are positive, contradicting coverage in the tested cases.

## Verification

The [verifier](check.py) reads one gzip file of integer weights per comparison. The first step uses [250](omit-250.gz), [270](omit-270.gz), [378](omit-378.gz) and [330](omit-330.gz). The second uses [198](omit-198.gz) and [396](omit-396.gz). In 823 regional tests, 270 use grouped prices. The minimum floor, in units of $10^{-15}$, is 11842068928 in [fast](fast.txt) and 11842068929 in [signed](signed.txt) arithmetic for `omit-198`. All recorded mixed credit floors are zero.

The [audit](audit.txt) tests 188,832 projected residues, reconstructs the physical counts from congruences, checks 288 rank profiles and compares 147 physical profiles by the complementary event formula and direct integration. At each of the four observed binary depths it also integrates one grouped request directly, checking 2,068 individual prices in all.

Use [the inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with the [Note 25 helper](../case375/README.md#replay). In this directory run each command in its own Python process with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
