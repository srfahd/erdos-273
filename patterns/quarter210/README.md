# Two private points at 70 and exactly three gaps modulo 210

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [preceding regional bounds](../point1/README.md), the [quarter comparison](../quarter70/README.md) and their external estimates of Sergio Pérez. Consider a finite cover by single residue classes at distinct moduli $m=p-1$, with $p\ge5$ prime. Take case 389 with

```math
(a_4,a_6,a_{12},a_{16},a_{18})=(0,1,2,2,0),\qquad a_{10}\equiv1\pmod2.
```

Assume $(a_{36},a_{72})$ is one of the [twelve pairs represented by (10,6)](../quarter70/README.md#conditional-theorem). The classes at 30 and 42 are necessary in this setting. Suppose $a_{30}\equiv a_{42}\pmod6$.

**The class at 70 has a private point at 3 modulo 6 and another at 5 modulo 6.** A private point belongs only to this class in the full cover. In particular removing 70 and 210 simultaneously leaves uncovered integers in **exactly three distinct residues modulo 210**. This counts residues containing gaps. A residue need not be entirely uncovered.

## Reduction to two words

Let region 0 be the common progression of 30 and 42 modulo 6 and let region 1 be the other one among 3 and 5 modulo 6. Use the [transformed grid](../routes389/README.md#proof) for which both are full regions on the even parity. By [the first-region argument](../point70/README.md), 70 has a private point in region 0 and 210 must occur with a private point.

Suppose that 70 has no private point in region 1. Then 210 must be in region 0 by [the exchange of the two classes](../point70/README.md#consequences-at-210). By [the second-region comparisons](../point1/README.md), the only remaining words in the order 30, 42, 22, 60, 66, 70, 88 are `0000100` and `0001100`. Write $d=0,1$ for the respective region of 60. The other restrictions are as follows.

| Transformed destination | Moduli |
|---|---|
| Even parity | 10, 22, 28, 40, 70, 88 |
| Region 0 | 30, 42, 210 |
| Region 1 | 66 |

Keep the full domain. Every region 1 test remains covered without 70 since the entire region does. Thus charge 70 only in region 0. Its prices in the order of the 517 mixed labels are those of 70. This use of a sublist is the same as in the [first-region comparison](../point70/README.md#proof), now omitting 70 in the opposite region.

## Binary partitions

Normalize 28 to 0 modulo 4 and 40 to $2s$ modulo 8, $s=0,1$, by simultaneous binary digit permutations on the transformed even parity. Write $2h$ for 60 modulo 4 and $2c$ for 88 modulo 4. Each filename gives $s,h,c$ in order. A dash accepts both values of $c$.

* For $d=0$ use six leaves `00-`, `010`, `011`, `10-`, `110`, `111`.
* For $d=1$ use all eight triples. In [one of them](next/110.gz), `110`, 88 is 0 or 4 modulo 8 while 40 is 2. Interchange the third binary digit **only within 0 modulo 4** if needed, placing 88 at 0 modulo 8. This preserves the placement of 40 and all specified residues modulo 4. Both full regions are preserved. Apply the same permutation to every remaining label. It respects congruence partitions at every depth since the digit change depends only on preceding digits.

For each word the [audit](audit.txt) covers 128 original assignments, with 16 triples $(s,h,b)$ before the last normalization, where $b$ is the transformed residue of 88 modulo 8 before reducing it to the bit $c$. The additional interchange is used in eight original assignments. For every comparison 70 and 210 each pay for every region 0 test, including all quarters, since both have binary valuation one. No restrictions are needed on 96, 100, 108, 112, 162, 192, 256 or larger labels.

Use the [same weighted inequality](../quarter70/README.md#weighted-comparisons) throughout, including the combined high bounds and the four quarter groups at both binary depths 3 and 4. For every listed modulus maximize the sum of its compatible prices using one address. The only change for 70 is the omission above. In particular, 210 keeps its original cost and its own place in the order.

| Word | Leaves | Tests | Shape records | Increment records | Signed bounds | Least scaled margin |
|---|---:|---:|---:|---:|---:|---:|
| `0000100` | 6 | 712 | 789 | 1,327 | 662 | 4,766,201,324 |
| `0001100` | 8 | 951 | 1,079 | 1,768 | 877 | 14,989,560,016 |

The [first replay](replay.txt) and [independent calculation](confirm.txt) agree on the six margins. The [next replay](next/replay.txt) and [second calculation](next/confirm.txt) agree on the other eight. Margins are normalized by the total test weight and rounded down at scale $10^{15}$. Each is positive. Both words therefore contradict the assumed absence of a private point in region 1. Both words remain open when the required private points exist.

## Consequences

The three lifts of the class at 70 modulo 210 have distinct residues modulo 6. The lift at 1 modulo 6 is covered by 6. The other two contain private points of 70 by the theorem. A private point of 210 occupies another residue modulo 210, distinct even modulo 70 from the first two, since otherwise the entire class at 210 would be contained in 70. Every gap exposed by the double removal lies in one of these three residues. Exactly two are odd if 210 is even and all three are odd otherwise.

If 70 meets 28 or 60, **420 must occur with a private point**. For 28, either live lift of 70 agrees with 28 modulo 14. For 60, choose the live lift in its region. It agrees with 60 modulo 10 and modulo 6, hence modulo 30. The respective greatest common divisors with 210 are 14 and 30 and both least common multiples are 420. Thus one half of the chosen lift is already covered. If 420 were redundant, first remove it. If it is absent, insert a class at 420 on the remaining half, allowed since 421 is prime. This contradicts the private point required in that region. When both intersections occur, the halves covered by 28 and 60 in the region of 60 must coincide, so $a_{28}\equiv a_{60}\pmod4$.

## A projection lemma

The argument gives a general test for sets of removable classes. The three progressions just identified have modulus 210. Each must contain a private point of its own class, 70 or 210, **in every cover satisfying the hypotheses**.

Let $M_0=210$ and $M_j=d_jM_{j-1}$ with integers $d_j\ge2$ for $1\le j\le k$. At step $j$ select $d_j-1$ distinct admissible moduli dividing $M_j$. Use distinct moduli across all steps. Exclude the frame moduli $4,6,10,12,16,18,36,72$ and $30,42,70,210$ from the selection. Suppose removing all the selected classes, counting an absent class as empty, still leaves a cover.

**After also removing 70 and 210 the uncovered integers occupy exactly $3M_k/210$ residues modulo $M_k$.** In particular every descendant of the three progressions contains a gap.

To see this, work in the reduced cover with 70 and 210 still present. Suppose one descendant modulo $M_k$ of a required progression contains no private point of its class. Follow this descendant down the successive refinements. At step $j$ each parent splits into $d_j$ children. For each of the other children choose one of the selected moduli for this step and insert the class containing that child. This is possible since the modulus divides $M_j$. Together these insertions cover the original progression outside the chosen descendant. They do not uncover any integer, and the frame has not changed. The chosen progression now has no private point of its required class, a contradiction. Removing 70 and 210 from the reduced cover therefore exposes at least one gap in each descendant. The three-residue result rules out gaps elsewhere.

Some consequences are particularly small.

* If 420 can be removed, there are six residues modulo 420 after the three removals. All are odd, since 4 would cover one half of any even class at 210. The same argument forces 420 to be present with a private point if 210 meets 28 or 60.
* If 420 and 280 can be removed together, take $M_1=420$, $M_2=840$, using 420 and 280 respectively. There are twelve odd gap residues modulo 840. In particular 40 must be disjoint from both 70 and 210. An intersection with 210 would consume one descendant since $\operatorname{lcm}(210,40)=840$. An intersection with 70 would meet both of its required lifts since $\gcd(70,40)=\gcd(210,40)=10$.
* If 126 and 630 can be removed together, take one step with $d_1=3$. The nine gap residues modulo 630 must again be odd. Indeed if the residue at 210 were 0 modulo 6, 18 would cover one complete child. If it were 2 modulo 6, 4 and 12 would cover the whole class. If it were 4 modulo 6, choose the child agreeing with $a_{36}$ modulo 9. This child exists since $a_{36}\equiv10\pmod{12}$. Its points at 0 modulo 4 are covered by 4 and its points at 2 modulo 4 by 36. Thus **an even 210 forces 420 with a private point and prevents simultaneous removal of 126 and 630**.

The [finite checks](lifts.py) verify the examples, including all 315 choices of even residue at 210 and allowed residue at 36. They also check the construction for nine successive doublings with moduli $420,280,240,96,192,640,256,7680,15360$. That example gives 1,536 gap residues modulo 107,520 **if those nine classes are jointly removable**. The lemma makes no general assumption of removability.

## Replay

Set `NOTE25` and `UPDATE` following [the earlier setup](../choice389/README.md#replay). In this directory run

~~~sh
python3 -B audit.py
python3 -B lifts.py
python3 -Bu check.py "$NOTE25" "$UPDATE" --fast
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 4
python3 -Bu check.py "$NOTE25" "$UPDATE" --fast --next
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 4 --next
~~~

The accelerator in the first calculation is optional. The integer argument of the second calculation is the worker count. Only the exact comparisons and their coverage enter the proof.

For the numerical proposals use [the search dependencies](../priorities/README.md#replay). In addition to older orders and caps, the first script uses whole and half trials from [prelude.py](prelude.py). The second uses the first six certificates in this directory as a source of further trial orders. Each stage recomputes prices under its own hypotheses. Run

~~~sh
out=$(mktemp -d)
python3 -Bu search.py "$NOTE25" "$UPDATE" "$out/first"
python3 -Bu search_next.py "$NOTE25" "$UPDATE" "$out/second"
python3 -B - "$out" <<'PYTHON'
import gzip, sys
from pathlib import Path
for folder, run in ((".", "first"), ("next", "second")):
    for name in Path(folder).glob("*.gz"):
        other = Path(sys.argv[1]) / run / name.name
        assert gzip.open(name).read() == gzip.open(other).read()
PYTHON
~~~

Both searches regenerated the same decompressed data on the original installation. Other solver versions may select different bases.
