# Independent replay of the third pilot branch at (11,6)

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

This calculation tests a particular assignment from [the third pilot](../residual339/README.md#a-diagnostic-on-the-remaining-representatives) under [the binary half hypotheses](../halves339/README.md#combining-the-tests), including the external estimates in [Pérez, Notes 1–25](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1). It does not derive all those inputs. [Pérez's new update](https://github.com/sergiopereez/erdos-273/tree/ed6ea538330d6f13715472b260fc74db45e1bc7d/updates/2026-12-27) reports a broader conditional exclusion of case 339. This branch is a separate calculation with a specific intersection adjustment.

In translated coordinates assume even 10 and residues 1, 1, 3, 2, 5, 11, 6, 35 at 4, 6, 12, 16, 18, 36, 72, 108. Assume the following conditions on classes that occur, inserting any missing listed class with a compatible address. A region is the residue modulo 3 on even numbers. Half 0 or 1 denotes residue 0 or 2 modulo 4 respectively.

| Restriction | Moduli |
|---|---|
| Even | 22 |
| Half 0 | 28, 88, 112, 196 |
| Half 1 | 40, 100 |
| Region 0 in half 1 | 96, 240 |
| Region 0 in half 0 | 180 |
| Region 1 | 30, 150 |
| Region 1 in half 0 | 60 |
| Region 2 | 42, 66, 126, 198, 210, 330 |

The [earlier result at 40](../meet339/README.md) implies that its residue is 6 modulo 8, since 40 is in half 1 and avoids 16. The branch in the table cannot extend to a cover, even after changing all the high charges subject to the given inequalities.

## A marker absent on narrow rows

Remove 4, 6, 12, 16, 18, 36, 72, 108 and 96. Work on 32 binary columns and 27 ternary rows. In even region 0, half 0 has eight columns per row. In half 1 the class at 16 leaves six. On the two row groups 0 and 3 modulo 9, retain five of these columns outside 96. On the third row group, 6 modulo 9, the class at 72 removes the four columns congruent to 6 modulo 8. At least one of the two remaining columns also avoids 96. Retain one. The representative 42 modulo 96 realizes the selected widths. Use the actual larger region before removing 96 to price all remaining pure labels. The other regions are unchanged. Apply the [domain transfer lemma](../case375/README.md#domain-transfer-lemma).

On the narrow rows, 72 already covers every point of the class at 40. In this region we may therefore restrict 40 to the product of its four binary columns, the first two row groups and its base-5 condition. The usual increasing-differences compression works for a ternary address set of any size as in [the binary address argument](../cut339/README.md#a-class-with-three-available-columns). It puts this condition on the first two thirds of the rows of this region. The label keeps one shared assignment. The constant caps and high profiles are unaffected.

For the whole of region 0 and for half 1, [split.py](split.py) counts the wide and narrow portions of each compressed rank pair. The wide portion uses the original prices. On the narrow portion the ternary rank is exactly 1, so changing only the ternary depth of 40 from 0 to 2 suppresses it there. Both calculations use the same order and the two marginal bounds round up separately. In half 0 the label 40 is absent by assignment, so the ordinary sublist bound suffices. The [audit](audit.py) computes the strip widths directly from counts, deleting label 40 on the narrow portion rather than using the depth change.

The [same rational weighted estimate](../halves339/README.md#combining-the-tests) now yields a normalized margin greater than $12762596963/10^{15}$ after 51 region tests. No assignment masks are needed.

## Replay

Set NOTE25 and prepare the optional accelerators as for [domain110](../domain110/README.md#replay). In this directory run

~~~sh
python3 -Bu check.py "$NOTE25" --fast
python3 -Bu audit.py "$NOTE25" --fast
~~~

Compare [replay.txt](replay.txt) and [audit.txt](audit.txt). Omit `--fast` for pure Python. The [optional floating-point search](search.py) takes the same dependencies as domain110. To find candidates use

~~~sh
python3 -Bu search.py "$NOTE25" /tmp/probe.json.gz z30=1 z42=2 z60=1 z66=2 b60=0 b28=0 z88=0 b88=0 z100=0 b100=1 z150=1 z112=0 b112=0 z180=0 b180=0 z196=0 b196=0 z126=2 z198=2 z210=2 z240=0 b240=1 z330=2
~~~
