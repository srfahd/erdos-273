# Two quarters with private lifts of 150

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem), word `0100100` and [geometry `555T`](../loss0100/README.md#geometry). Let $R_0,R_1$ be the original progressions modulo 6 containing the classes at 30 and 42 respectively. Suppose 150 lies in $R_0$ and 210 lies in $R_1$.

**In at least two different residue classes modulo 8 in $R_0$, some fibre passes the first test of [the grid modulo 25 and 7](../liftR1/README.md#two-tests-on-the-same-grid).** In particular 150 has private points in both quarters. In each witnessing fibre all active eligible labels of types 5 and 25 simultaneously have private points. The conclusion holds in all eight orientations.

## Local choices

Fix a fibre modulo $2^a3^b$ in $R_0$ where $a\ge3$, $b\ge1$ and the modulus contains every binary and ternary part of the finite cover. Allow active mixed labels with remaining factor 5, 7, 25 or 35 to choose rows, columns, lifts or cells on the grid, respectively. All other labels keep their coverage. The first test says that no such choices can cover all remaining points on this fibre with one fewer lift.

Suppose that every fibre passing this test lies in a single quarter $i$ modulo 8, chosen arbitrarily if none pass. Retain the actual labels in that quarter. In every other fibre of $R_0$ remove 150 and use the failing choices. The [local replacement argument](../cellGrid/README.md#local-replacement) applies. The comparison conditions on the binary and ternary coordinates before counting individual lengths with multiplicity. On each modified fibre only 70 is marked, with no constraint tying its digits to those of another label. No support or high budget changes except for the shortening of 150. In particular $R_1$ is unmodified.

The surviving part of 150 is a single auxiliary class modulo $\operatorname{lcm}(150,8)=600$. It retains its original lift modulo 25. This label is counted separately from the actual 600. The comparison applies to the resulting local choices without requiring that they define a new covering system with distinct moduli.

## Comparison

Use the [orientation bits](../even210/README.md#physical-lengths) $s,h,p$ of 40, 60 and 100 relative to 28. Take $i=s,s+2,1-s$, since exchanging the two quarters in the half opposite to 40 preserves the other data, carrying all finer addresses with them. On the two large regions $z=0,1$ use binary eighths $q$ and the following compulsory lengths before marking 70 and 210.

```math
\begin{aligned}
1000a &=200+200[z=0]+40[q\bmod2=p]+200[q\bmod4=s]\\[1pt]
&\qquad+200[z=0][q\bmod2=h]+40[z=0][q\bmod4=i],\\[1pt]
7b &=[q\text{ even}]+z,\qquad 11c=1+z .
\end{aligned}
```

Relative to [the unshortened calculation](../tryR0/README.md#calculation) this retains the contribution of 150 only on its quarter. Use [the two ordinary targets](../twoWeak/README.md#two-ordinary-targets) with

```math
J=(w_1(a)+z w_2(a))\big(H_7(b+1/7)-H_7(b)\big).
```

No overlap or mixed credit is added. In the mixed list change the binary depth of the auxiliary 150 from one to three. A test in region 0 at binary depth $l$ and address $u$ assigns zero price to 150 if $u\not\equiv i\pmod{\min(4,2^{l-1})}$. Otherwise the relative binary length is $1/4,1/2,1,1$ at depths one through four respectively. Use the same projected address in the weighted sum of tests. Both 280 and 420 remain free.

All comparisons give a contradiction. On each witnessing fibre all active lifts must have private points, since otherwise one could be dropped. A redundant row could also be moved to the row of 150 to allow removal of that lift. This proves the simultaneous assertion.

## Verification

The [verifier](check.py) uses 2,686 regional tests in 24 comparisons and omits the price of the auxiliary label in 241 tests. The [audit](audit.txt) checks 934 profiles, the projection masks, the two distinct labels and the choice of quarters. The minima in [fast](fast.txt) and [signed](signed.txt) arithmetic are 427565417 and 427565418 in units of $10^{-15}$ at `1111`.

Only integer weights from the search by linear programming enter the verification. Use the [external inputs](../choice389/README.md#replay) and [ordinary price evaluators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
