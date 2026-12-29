# Two quarters with simultaneous private points

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem). The sole remaining word is `0100100`. Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42 respectively. Let $H$ be the residue class of 28 modulo 4. A quarter is a residue class modulo 8 on the odd parity.

**The private points of 70 occupy at least two quarters.** This holds in all [35 geometries](../loss0100/README.md#geometry) and for either location of 210. In particular it excludes [the hypothesis of concentration in the exchange with 280](../quarter280/README.md#concentration-and-exchange-at-280).

More precisely, use the [fibre and grid conventions](../cellGrid/README.md#conditional-theorem) with $M=2^a3^b$ divisible by 8 and by all binary and ternary parts of the moduli. **In at least two different quarters, one in $H$, there is a fibre in $R_0$ or $R_1$ in which all active eligible labels have private points.** The choice of progression can depend on the quarter. These witnesses also satisfy [the multiplicity bound](../cellGrid/README.md#without-a-pair).

A witness can also be required in $R_1$, possibly in a further quarter. Apply [local replacement](../cellGrid/README.md#local-replacement) to the [comparison without 70 in the progression of 42](../near0100/README.md#proof). It charges 70 only in $R_0$ and has no pair condition or prescribed low digits in $R_1$. If all the grids there admitted a covering after losing one cell position, that comparison would apply to the locally reassigned lists. Hence there is a witnessing fibre in $R_1$. When 210 is in $R_0$ the [half theorem](../share28/README.md) also gives such a fibre in $R_0$ on $H$.

## Local omission

On a fibre $B$ in either progression let $U(B)$ be the set of pairs of digits at 5 and 7 left by the ineligible classes. A pair belongs to $U(B)$ if at least one integer of the fibre with those digits has no such coverage. Write $r,t,k$ for the numbers of active eligible labels of types 5, 7 and 35. In particular $k\ge1$ because 70 is active. Consider the property

```math
U(B)\text{ cannot be covered by }r\text{ rows, }t\text{ columns and } k-1\text{ cells}.
```

The [half comparison and local replacement](../cellGrid/README.md#four-applications) give at least one such fibre in $H$. Suppose every such fibre were in the same quarter $Q$ inside $H$. Leave the covering on $Q$ unchanged. Outside $Q$, on each fibre of either progression separately, reassign the eligible digits to cover $U(B)$ without 70. This is possible by the supposition. Only the local choices of these digits change, with no pair condition. The remaining odd progression lies in 6 and the small regions are unchanged.

The resulting local lists still give coverage. The label at 70 is kept precisely on $Q$, with its original digits. Its support and type are those of a single lift to modulus 280, since $\gcd(70,8)=2$ and $\operatorname{lcm}(70,8)=280$. The **actual class at 280 is a separate label**. No modulus is duplicated in the original problem. The local argument allows a second label with these depths in the comparison. All high budgets belong to the initial cover. As in [local replacement](../cellGrid/README.md#local-replacement), digits assigned to the remaining low labels need not be constant as the fibre varies.

## One comparison for both choices of quarter

Use [the eight orientations](../halve70/README.md#eight-comparisons-per-geometry), with $s,h,p$ the positions of 40, 60 and 100 relative to 28. Write $q$ for the binary eighth in a large region $z$. Even $q$ corresponds to $H$. Use the following compulsory singleton lengths.

```math
\begin{aligned}
1000a &= 200+200[z=0]+40[q\bmod2=p]+200[q\bmod4=s]+200[z=0][q\bmod2=h],\\[1pt]
7b &=[q\text{ even}]+z,\qquad 11c=1+z .
\end{aligned}
```

These count 10, 30, 100, 40 and 60 at 5, 28 and 42 at 7, and 22 and 66 at 11. Keep [150](../odd150all/README.md) and [210](../even210/README.md) on their original projected addresses, maximizing each combined price over the two large regions. Leave 126, 198, 250, 270, 280, 330, 396 and 420 unrestricted. Neither the shortened 70 nor 210 is a marked target in the high or pure bounds. Use only the separate discounts there and the [mixed intersection term](../six/events.md#mixed-intersection-term) with no marked events. The physical lengths are independent of the ternary position, as in [the earlier half comparison](../halfGrid/README.md#proof).

For the ordinary mixed price of the label indexed by 70 change its binary depth from one to three. Apply [the sublist bound](../rederive339/README.md#compression-and-one-hand-calculation) in each test contained in the half opposite $H$ to omit that price. In all other tests keep the charge for a depth-three label. More explicitly, its relative length in a whole-region test is $1/4$. In a test on $H$ it is $1/2$. In a quarter or eighth inside $H$ we allow full local presence even in a test disjoint from $Q$. This last allowance is an upper bound because all the increments are nonnegative. It covers both possible quarters without maximizing separately in the two regions. The rank profiles, geometry fees, binary and ternary compression and maximization of all other charges are unchanged.

Each weighted comparison gives a strictly positive margin against the necessary nonpositive bound. This contradicts concentration in $Q$. Applying [the grid argument without a pair](../cellGrid/README.md#without-a-pair) to the two resulting fibres proves the assertion.

## Verification

The [verifier](check.py) uses 280 comparisons and 21,882 tests per mode. It omits the charge in 5,414 tests. The smallest normalized floors are 2,296,837,686 and 2,296,837,687 units of $10^{-15}$ in `1S-101` in the fast and signed modes respectively. The [audit](audit.txt) tests the two possible lifts on the half of 28, projected supports, active singleton lengths, rank bounds, omissions and transcripts.

Use the [external inputs](../choice389/README.md#replay) and [ordinary price evaluators](../more198Z/README.md#replay). Use separate processes because the verifier changes the binary depth of the auxiliary label. Appending `--minimum` replays only the smallest margin in that mode.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" 2 | diff -u "$mode.txt" -
done
~~~

## Combined index

The [index](index.txt) checks the case sets and test counts for these fifteen positive tables in both arithmetic modes. It also checks the two [unsuccessful comparisons](../tryR0/README.md) separately. It reads the transcripts. The proofs of the individual inequalities use the verifiers in the listed directories. To repeat the index check, use Python 3.10 or later in this directory.

~~~sh
python3 -B index.py | diff -u index.txt -
~~~
