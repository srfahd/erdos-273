# A private point of 70 in the progression of 42 in 0101100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and word `0101100`. In the original coordinates write $R_0,R_1$ for the progressions modulo 6 containing the classes at 30 and 42, respectively. **The class at 70 has a private point in $R_1$.** Its residue differs from that of 42 modulo 7.

## Proof

Use [the placement of 100](../odd100L/README.md) and its whole-region comparison with 60 and 66 both in region 1. Charge 10, 22, 28, 40, 88 and 100 on both large regions. As before, only 10, 30, 40 and 60 contribute compulsory lengths to the discount at 5. All other moduli outside the frame, word, geometry and the parity of 100 are left unrestricted.

Suppose 70 has no private point in $R_1$. The remaining classes cover this progression, so charge 70 only in region 0. Keep the whole order in each mixed comparison. By the [bound for a sublist](../rederive339/README.md#compression-and-one-hand-calculation), every remaining label's full-order increment still suffices when 70 is omitted from the active list. No compulsory length at 5 is lost because 70 also involves 7.

The [integer replay](replay.txt) removes the charge from each affected test. The [rational replay](confirm.txt) uses the combined charge from region 0 alone. The [audit](audit.txt) covers all 2,048 nominal assignments in 64 checks of 35 files with 1,701 tests and 530 omissions. The minimum normalized margins rounded down at scale $10^{15}$ are 21193574335 and 21193574336 in `330`. Both give positive margins in every geometry, a contradiction. Agreement of 70 and 42 modulo 7 would put the whole trace of 70 in $R_1$ inside the class at 42, contrary to the conclusion.

## Consequences at 210 and 420

**The class at 210 is necessary and has a private point.** If it were absent, insert a class at 210 on the trace of 70 in $R_1$. This is a single residue since $\operatorname{lcm}(70,6)=210$. The new cover would still have the same word but 70 would have no private point in $R_1$. Removing a redundant class at 210 is likewise impossible. In particular 210 cannot meet 70 since 70 divides 210.

**If 70 has no private point in $R_0$, then 210 occurs in $R_1$ with a private point.** Indeed the [odd gaps after deleting 70 and 210](../quarter70/README.md#conditional-theorem) must occupy at least two residues modulo 210. If 210 were absent or even, the only odd gaps would be private points of 70 in $R_1$, all in one such residue. The same applies if 210 is in the odd progression already covered by 6.

If 210 is in $R_0$, put 70 on its projection modulo 70 and put 210 on the intersection of the old 70 with $R_1$. This intersection is one class modulo 210. Every old point of 210 remains covered. Even if the old 210 were the whole trace of 70 in $R_0$, this transfer would cover that trace. All other points of the old 70 in $R_0$ were covered by unchanged classes by the assumption on private points. The third odd progression is covered by 6. The new classes therefore give a cover with the same word. But $R_1$ is now covered by the new 210 and unchanged classes alone, contradicting the theorem. Thus 210 is in $R_1$. Removal of a redundant 210 would preserve the assumed lack of private points of 70 in $R_0$, giving the excluded absence case.

**If 70 and 60 agree modulo 5 or 70 and 28 agree modulo 7 then 420 must occur and have a private point.** In $R_1$ the agreeing class at 60 or 28 covers the half of the trace of 70 with its residue modulo 4. All private points of 70 in $R_1$ lie in the other half, which is one residue modulo 420. If 420 were absent, inserting it on that residue would contradict the theorem. This insertion is admissible since 421 is prime. A redundant 420 could be removed without changing the assumed agreement. When both agreements hold, 28 and 60 must agree modulo 4, since otherwise together they cover this entire trace.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and run in this directory. The first two commands also accept a final `--fast` with the [optional accelerators](../col88/README.md#reproduction).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~
