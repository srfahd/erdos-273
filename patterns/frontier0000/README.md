# Necessary conditions and remaining placements in 0100000

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

**Later result.** The [exclusion of `0100000`](../more198Z/README.md#exclusion-of-0100000) leaves just `0100100` and `0101100` in this family. Counts below describe the intermediate stage.

## Conditional theorem

Consider a finite covering of the integers by single residue classes at distinct moduli $m=p-1$, with $p\ge5$ prime. A private point belongs to just one class of the cover. Assume the [numerical and high-stage hypotheses of Sergio Pérez](../high389/README.md) and the [case 389 frame and twelve pairs represented by (10,6)](../trim88/README.md#conditional-theorem).

Let $R_0$ and $R_1$ be the progressions modulo 6 containing the classes at 30 and 42, respectively. They are 3 and 5 in some order. Assume word `0100000` in the [seven-symbol convention](../trim88/README.md#sixteen-exclusions). Thus 60 and 66 are in $R_0$, and the classes at 22, 70 and 88 are odd.

**Every modulus in the table must occur.** The conclusions refer to the original coordinates.

| Moduli | Necessary location of private points |
|---|---|
| 88 | [At least one in each progression](../meet750/README.md) |
| 150 | [In the progression of 30](../loc150Z/README.md) |
| 70, 126, 210 | [At least one for each in the progression of 42](../exchange0000/README.md#the-digits-at-7) |
| 100, 250 | [At least one odd private point for 100](../odd100Z/README.md) and [one for 250](../odd250Z/README.md) |
| 198, 270, 330 | Each class lies in one of the two progressions and has a private point there, by the results for [198](../odd198Z/README.md) and [270 and 330](../placeFZ/README.md) |

In particular the residues of 22, 66 and 88 are pairwise distinct modulo 22. The residue of 42 differs modulo 7 from each of 70, 126 and 210. The [exchange arguments](../exchange0000/README.md) give further restrictions when some other digits agree.

## Two proof chains

1. **Locations.** The proof for [100](../odd100Z/README.md) leaves 126 unrestricted. The extra length from 100 on its binary half forces [150 to be odd](../odd150Z/README.md). Separating 250 by parity then [puts 150 in region 0](../loc150Z/README.md). With this placement, distinguishing the destinations of 198 forces [250 to be odd](../odd250Z/README.md). This gives [branch F](../joint0003/README.md#joint-placements). The [four further restrictions](../placeFZ/README.md) allow all four destinations for 198. Finally [splitting the locations of 396](../odd198Z/README.md) when necessary excludes both small destinations of 198. This chain charges 88 in both large regions.
2. **Private points at 88.** A progression with no private point of 88 remains covered after ignoring 88 there. For $R_0$, [whole regions](../col88/README.md) and [quarters](../quarter0000/README.md) exhaust the cases. For $R_1$, [four geometries remain](../second88/README.md) after the first comparisons. The [twelve location tests](../expand88/README.md) leave two possibilities for 180 in each. The [length at 750](../meet750/README.md) excludes every one. The intermediate restrictions in this argument use the hypothesis on the missing private point and are confined to this chain.

## What remains open

On the six coordinates $108,162,486,96,192,256$ there are 2,048 nominal choices. Adding the five region coordinates $198,210,270,330,126$ gives $2048\cdot4^5=2097152$ assignments before the location tests. The last five coordinates must now have the form

$$
(i,1,j,k,1),\qquad i,j,k\in\lbrace0,1\rbrace .
$$

This leaves **16,384 nominal assignments** on these eleven coordinates. The count does not impose all other congruence restrictions. It does not show that any of these choices extends to a cover. The words `0100100` and `0101100` are also open. These results do not settle Erdős problem 273.

## Signed trials

The [earlier weights](../transfer0000/README.md) failed to transfer directly to this word. Also, [restoring the charge of 88](../meet750/README.md#scope-of-the-comparison) makes the last twelve comparisons negative.

As a further test, take `333D`, `333T`, `555D` and `555T` with the new locations. For each geometry and each of the two regions for 198, we fitted one vector of whole-region weights with 270 and 330 free to use either large region. The eight files in this directory are the resulting trials. The four columns of [the integer calculation](signed.txt) then fix the regions of 270 and 330 in that order. The [rational calculation](confirm.txt) recomputes all 32 margins. Both give strictly negative floors, differing by one to three units at scale $10^{15}$. The [integer routine](compare.py) evaluates the signed comparison before the positivity requirement used in proofs.

This failure concerns these eight vectors only. It proves neither feasibility nor optimality for the underlying comparison. A concrete next test is to fix the two possible regions of 198 on `555T` and keep the binary position of 396 jointly with the ternary position of 198. Since 198 divides 396, a class at 396 with a private point cannot be contained in 198. Any argument using this observation must also cover the possibility that 396 is absent or redundant.

## Reproduction

The [inventory](audit.txt) counts 871 distinct proof files, 903 applications after reuse across geometries, and 49,089 regional tests. It excludes the signed trials. Each proof directory describes its own replay. The combined command uses the [two external input directories](../choice389/README.md#replay) and the [two optional accelerators](../col88/README.md#reproduction). From this directory run

~~~sh
python3 -B ../last378/reproduce.py "$NOTE25" "$UPDATE" --word 0100000 --parallel 4
~~~

For the signed trials alone, compare the first two outputs below to `signed.txt` and `confirm.txt`. The last command checks the archived placement counts, source inventory and margin lists. It is not a substitute for the price replays.

~~~sh
python3 -Bu compare.py "$NOTE25" "$UPDATE"
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~
