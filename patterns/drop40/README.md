# A private point at 40 for 1240 pairs in case 389

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

Consider finite coverings by congruence classes with distinct moduli $m=p-1$ where $p\ge5$ is prime. Use the same external hypotheses as in [the odd gap result](../odd389/README.md). These include the comparison for arbitrary moduli, the early cell bounds in [Notes 1–25](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1) and the ordinary ridge-four bounds in [Sergio Pérez's 27 December release](https://github.com/sergiopereez/erdos-273/releases/tag/partial-2026-12-27). No exclusion of a pair by that release is assumed here.

In the frame

```math
(a_4,a_6,a_{12},a_{16},a_{18})=(0,1,2,2,0),\qquad a_{10}\equiv1\pmod2,
```

suppose $a=a_{36}$ is even and $b=a_{72}$ is arbitrary, in the standard ranges. Then **40 occurs and has a private point in the full covering**, except possibly when both of the following hold.

* $`a\in\{6,30\}`$.
* $b\equiv3,5\pmod6$ or $b\equiv22\pmod{24}$ or $a+b=36$.

In the conclusion, if 40 has an even residue it must be 2 modulo 4 and 28 must have an odd residue. If 40 has an odd residue its class must miss the class at 10. Indeed, 4 and 10 divide 40, so any intersection with either would contradict the private point. The condition on 28 follows from the [choice between 28 and 40](../choice389/README.md#extension-to-all-1296-pairs-with-even-36).

If either 36 or 72 is absent, insert a missing one with residue zero, retaining the hypothesis that 36 is even if present. This gives a pair outside the exception. A private point in the enlarged cover is also private in the original one.

## Proof

It suffices to rule out a cover missing 40. If the class occurs and has no private point, its removal leaves a cover with the same initial classes. By the choice between 28 and 40, any such cover must contain 28 with odd residue.

Use the translation, relabeling of ternary digits and split on 30 in [the earlier calculation](../choice389/README.md#statement-and-domain). In these coordinates 10 and 28 are even. For each of $(6,10),(6,66),(10,34),(10,6)$ use regions 0, 3 and 5 for 30, since 0 and 1 are interchangeable. For $(10,3)$ use all four live regions 0, 1, 3 and 5. No other assignment is prescribed.

Each leaf uses [whole-region weighted comparisons](../choice389/README.md#weighted-proof), with the ordinary ridge-four table throughout. Keep the 517-label order. Charge zero for 40 in every test. Indeed the [telescoping bound](../rederive339/README.md#compression-and-one-hand-calculation) applies to every sublist of active labels. An absent class is never active. All other ordered marginal prices can be retained unchanged. The high allowance, shape inequalities, pure maxima and low remainder estimates need no change.

The [certificate](cert.json.gz) has 16 leaves, 468 regional tests and 2027 shape multipliers. The [checker](check.py) obtains the least normalized margin on $(10,6)$ in region 0, at least $2828445593/10^{15}$. Every leaf contradicts necessary coverage. As in [the original transport](../choice389/README.md#extension-to-all-1296-pairs-with-even-36), one permutes within each parity and trims regions before assigning 30. A class at 30 serving no selected position can be priced in any live destination. The same transfer applies because the required assignments depend only on parity and the branch at 30, with 40 absent on every branch. Exactly 1240 of the 1296 pairs fit at least one of the five templates. The 56 unmatched pairs are precisely those in the displayed exception.

Among the seven 389 entries in [the 176-target list](https://github.com/sergiopereez/erdos-273/blob/ed6ea538330d6f13715472b260fc74db45e1bc7d/updates/2026-12-27/profiles/targets176.txt), this covers $(6,10),(6,66),(10,34),(10,6)$. It does not exclude any of these entries as a possible cover containing 40.

## Replay

Set NOTE25 and UPDATE as in [the earlier instructions](../choice389/README.md#replay). In this directory run

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" --fast
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
~~~

Compare [replay.txt](replay.txt) and [confirm.txt](confirm.txt). The second calculation uses the [independent kernel](../rederive339/kernel.py) with the original coordinates and rational high coefficients. Its least margin rounded down at the same scale is 2828445594. The one-unit difference is due to the directed rounding in the first checker. Omit `--fast` for pure Python. The [optional search](search.py) uses the [priorities dependencies](../priorities/README.md#replay) and the floating-point accelerator. Regenerated proposals may differ and require their own exact replay.

~~~sh
python3 -Bu search.py "$NOTE25" /tmp/new-drop40.json.gz "$UPDATE"
~~~
