# The digit of 420 when it lies with 30

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `555T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42. Let $G$ denote the [common digit of 70 and 210 modulo 5](../unionR1L/README.md). **If 420 lies in $R_0$, it must have digit $G$ modulo 5 and differ from 70 modulo 7.** If it agrees with 28 modulo 4, it must differ from 28 modulo 7 as well.

Suppose 420 lies in $R_0$ with a different digit at 5. Use [the odd residue at 250](../finishA555T/README.md) and [the location of 126 in $R_1$](../need126L/README.md). This gives case F of [the comparison at 100](../caseB555T/README.md) with relative orientation `111`. There is no assumption on whether 100 uses $G$.

## Half containing 420

In the [transformed regions](../routes389/README.md#proof) let $q=\lfloor x/2\rfloor\bmod8$. Use the physical lengths, joint width and high, pure and unlisted bounds of [case F](../caseB555T/README.md#joint-width-at-5-and-7). Use only the outside digit count $d_*$ there, forgoing any further reduction from 100 outside $G$. No extra mixed credit from 100 is taken. In particular the internal switch for the joint width simply keeps the weaker bound for either choice at 100.

The digit following F in the filenames gives the parity of $q$ at 420. For parity 0, distinguish whether 198 is in region 1 (`Y`) or elsewhere (`N`), including absence in N. Use this extra restriction only for its address. No physical length from 198 is needed. Parity 1 leaves 198 unrestricted.

In a test contained in the designated half of region 0, 70 and 420 are both active throughout the binary and ternary coordinates. At 5 their two different digits contribute exactly one individual condition of length $1/7$ at 7 on the union of the digits. Use [the union comparison](../unionR1L/README.md#union-in-region-1) there with 420 in place of 210. Indeed, given singleton upper mass $U$ at 5 and single-digit upper mass $v$, put $T=\min(U,2v)$. At rank zero the mixed pair loss uses

$$
(U-T)C+(T-v)C^+,
$$

where $C$ uses the labels prime to 5 and $C^+$ adds one individual condition of length $1/7$. Positive ranks include this condition, with any spare capacity used only on the remaining targets. Both nonnegative coefficients at rank zero are nondecreasing in $U$, which in these tests varies only with the binary column. Charge the constant to 420. In every other test, including whole-region tests, use the ordinary mixed bound.

The [verifier](check.py) exchanges the names 210 and 420 in the order before invoking the union kernel and exchanges their prices back afterwards. This is valid on each refined test because all positive-mass compressed cells have binary rank at least two and ternary rank at least one, as checked explicitly. The eligible inputs for the two labels are therefore identical there. In particular the extra binary depth of 420 changes no such input. The actual region and half constraints remain in place when summing over physical addresses.

## Verification

The three files give 374 regional tests, 310 shape inequalities, 439 increment inequalities and 301 signed coefficients. The union is used in 44 tests. The [audit](audit.txt) enumerates the eight nominal choices for the half of 420 and region of 198, checks their projections and recovers the rank-zero widths from the physical singleton lengths. The minimum normalized floors in units of $10^{-15}$ are **6945198736** and **6945198738** in the [fast](fast.txt) and [signed](signed.txt) runs, both in `F0Y`. All margins are positive, contradicting the nonpositive comparison required for a cover.

The [private point of 420](../twins555T/README.md) now implies the stated restrictions modulo 7. Agreement there with 70 would give containment in 70, since the residues are odd and their digits at 5 agree. Agreement modulo 7 and 4 with 28 would give containment in 28.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
