# The exclusion of 0101103 and private points at 60

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem) in Erdős problem 273. Write $a_m$ for the residue at modulus $m$ and $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. A private point belongs to only one class of the cover.

* **If $a_{60}\equiv a_{42}\pmod 6$, then 88 is present with an odd residue and a private point.** The private points of 22, 66 and 88 in $R_1$, taken together, occupy at least three distinct residues modulo 88.
* **If 88 is absent or even, the classes at 30 and 60 are in $R_0$ and those at 42 and 66 are in $R_1$.** The private points of 10, 30 and 60 in $R_0$ occupy at least three distinct residues modulo 10.

The [preceding theorem](../last378/README.md) left five [words](../trim88/README.md#sixteen-exclusions). Of these, only `0101103` permits 60 in $R_1$ with 88 absent or even. We exclude that word. In this calculation 60 and 66 are in $R_1$, and 88 pays on the small parity. No existence assumption on 88 enters the proof.

## Exhaustion

| Stage | Assignments tested | Assignments left |
|---|---:|---:|
| [Regions at 100, 150, 250 and 126](../regions1103/README.md) | 131,072 | 862 |
| [Regions at 198 and 270 and relative halves at 40 and 60](../rows1103/README.md) | 27,584 | 70 |
| Binary orientations after normalization | 280 | 0 |

All 70 assignments put 126 and 198 in region 1, 150 and 270 in region 0, and 100 and 250 on the large parity. The residues at 40 and 60 agree modulo 4. The grids `330` and `550` contribute 32 assignments each. The grids `333D`, `333T`, `335T`, `553T`, `555D` and `555T` contribute one each.

In the [transformed coordinates](../routes389/README.md#proof) let $q=\lfloor x/2\rfloor\bmod 4$. Interchange halves on the large parity to put 28 in the even half of $q$, then interchange quarters within the half of 40 to put 40 in quarter $s=0$ or $1$. These permutations preserve the binary prefix partitions and the fixed conditions in the other parity. A removed row in a large region is complete in the binary direction, so the same permutations work there. The half of 60 is $s$, and the half of 100 is $p=0$ or $1$. Thus each grid needs exactly the four codes `000`, `001`, `110` and `111` in the order 40, 60 and 100. The [audit](audit.py) also enumerates the 1,120 orientations before normalization.

## Quarter prices

Use the [calculation with 126 and 270](../lift270/README.md#prices). In each full large region the lower bound on singleton lengths at 5 in thousandths is

```math
208+240[z=0]+200[z=1,\ q\equiv s\bmod2]+40[q\equiv p\bmod2]
+200[q=s]+200[z=0,\ \text{row of }270].
```

In `330` and `550` retain the additional length from 270 on eight of the 80 rows left in region 0. In every grid use the classes at 28, 42 and 126 in the [loss at 7](../rows180/README.md#a-second-discount-from-the-pair-flow) in region 1. This region still has all 81 rows. The terms in these two lower bounds are unchanged when moving 66 and 198 to region 1 and 88 to the small parity. Their listed prices change. Use one address per modulus across tests, including both small regions for 88. In the D cases 256 pays on both large regions. In the T cases it is already removed. In `330` and `550` either parity is allowed.

The [first replay](replay.txt) and the [second replay](confirm.txt) give minimum normalized margins of 209951000 and 209951001 at scale $10^{15}$, both in `333T-111`. A cover requires a nonpositive margin. This proves the exclusion. The search explored [joint eighths for 180 and 240](octaves.md), but **the final comparisons allow all their positions**, including absence. Across the three stages the [audit](audit.txt) counts 315 certificates with 17,207 tests. The four remaining words are `0100000`, `0100100`, `0100103` and `0101100`. This does not eliminate a further row of the external list.

## Private residues

If 60 belongs to $R_1$, deleting a redundant 88 would give the excluded case. Also the [previous result](../last378/README.md) forces 66 into $R_1$ with a private point of 22 there. Apply the [exchange of 22, 66 and 88](../trim88/README.md#an-exchange-in-the-agreement-branch). Here its hypotheses are supplied by the location of 60. Throughout the exchange 60 and 42 stay fixed, so every replacement must retain 22 and 88 odd and 66 in $R_1$.

In detail, let $A,B,C$ be the residues of 22, 66 and 88 modulo 22. We have $A\ne B,C$ by necessity. Remove the three classes and call uncovered points gaps. There must be two distinct gap residues modulo 88 outside $A$ in $R_1$. Otherwise restore 22, put 66 over $C$ in $R_0$ and cover the single remaining residue in $R_1$ with 88, omitting it if possible. This would place 66 in the wrong region. If $B\ne C$ the three classes are disjoint, so the two residues together with the private point of 22 suffice. If $B=C$, at most one of those two residues lies in 88. There must also be two gap residues over $A$ in $R_1$, by the same replacement with the roles of $A$ and $B$ exchanged. Both are private for 22, proving the claim also in this case.

Regardless of 88, 10 has a private point in $R_0$. Otherwise [exchange 10 and 30](../columns1100/README.md#exchanging-the-classes-at-10-and-30), placing 30 over the old 10 in $R_1$. This would make 30 and 42 agree modulo 6, contrary to [the previous reduction](../force66/README.md). When 60 lies in $R_0$, the three classes at 10, 30 and 60 have distinct residues modulo 10. Equality with 10 would give containment, and equality of 30 and 60 modulo 10 together with agreement modulo 6 would put 60 inside 30. Both [30 and 60 are necessary](../routes389/README.md). This proves the second assertion since `0100103` is the only remaining word allowing 88 to be absent or even.

## A restriction on 180 and 240

Suppose 88 is absent or even, or 66 lies in $R_0$. Either condition forces 60 into $R_0$. Suppose also that one class modulo 60 outside $R_0$ contains all the present classes among 180 and 240. This includes the case when neither occurs. If both occur it requires their agreement modulo 60 outside $R_0$.

Write each private point of 60 as $a_{60}+60t$. Mark the pairs $(t\bmod3,t\bmod4)$ that occur. **No one row and one column cover the marked pairs.** Otherwise move 60 to the common exterior class and use 180 and 240 on the indicated row and column of the former class of 60. These moduli are admissible since 181 and 241 are prime. The old exterior classes were disjoint from the former class of 60. Its nonprivate points thus remain covered by unchanged classes. The replacement preserves the condition forcing 60 into $R_0$, a contradiction.

Consequently there are three private points pairwise distinct both modulo 180 and modulo 240, or at least four distinct private residues modulo 720 in two rows or two columns. Indeed, take the bipartite graph of the marked pairs. In the absence of a matching of size three, König's theorem gives a vertex cover of size at most two. It must consist of two rows or two columns, each with at least two neighbours, since otherwise one row and one column would suffice. The Chinese remainder theorem identifies the twelve cells with the lifts modulo 720. The [finite check](exchange.py) treats all 4,096 subsets and also repeats the exchange at 22, 66 and 88.

## Reproduction

Use the [two external directories](../choice389/README.md#replay). Build the [Note 25 helper](../case375/README.md#replay) and the [mixed helper](../loss0100/FAST.md) for the first command. It [recomputes](../last378/reproduce.py) both sets of prices and all three audits, comparing the outputs with the archived transcripts. The next commands check the finite exchanges and the separate calculation on eighths.

~~~sh
python3 -B ../last378/reproduce.py "$NOTE25" "$UPDATE" --word 0101103 --parallel 6
python3 -B exchange.py
python3 -B octaves.py
python3 -B check_octaves.py
~~~

For this last stage alone, use the commands below. Omitting `--fast` selects the slower Python calculation.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" --fast
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2 --fast
python3 -B audit.py
~~~
