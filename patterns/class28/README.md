# Odd private points for both 28 and 40 in 1534 pairs of case 389

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

Adopt the bounds and assumptions of [the calculation for 22 residues at 36](../class40/README.md). As there, assume a finite covering by single congruence classes at distinct moduli $m=p-1$ for primes $p\ge5$, with

```math
(a_4,a_6,a_{12},a_{16},a_{18})=(0,1,2,2,0),\qquad a_{10}\equiv1\pmod2.
```

Write $a=a_{36}$ and $b=a_{72}$ in the standard ranges, inserting zero if either is missing. Assume $`a\notin\{6,30\}`$ and $a\not\equiv3,5\pmod6$. These conditions on $a$ force 40 to be odd and both 28 and 40 to have a private point.

**Then 28 is also odd**, except possibly for the following choices.

* $`b\in\{6,30\}`$.
* $`a\in\{10,22,34\}`$, $b\equiv22\pmod{24}$ and $a\not\equiv b\pmod9$.

In particular, for $(a,b)=(10,34)$ the classes at 28 and 40 have odd private points. The conclusion does not exclude this pair. If 28 is even for one of the exceptions, 72 must have a private point. Otherwise delete 72 and apply the result with $b=0$.

## Proof

Suppose 28 has an even residue. Use the same translation and digit permutation as in [the earlier proof](../choice389/README.md#statement-and-domain). In the new coordinates the fixed parities are even at 10 and 40, odd at 28. No other low assignment is prescribed before branching.

Use the templates $(10,34)$ and $(10,3)$. For the former, split at 30 into regions 0, 3 and 5 since regions 0 and 1 are interchangeable. For the latter, split at 30 into 0, 1, 3 and 5. Only when 30 goes to 0, split at 42 into all four live regions. Any unassigned splitting label can be inserted. Any assignment serving no free point can be moved to a live region.

The [checker](check.py) evaluates the [weighted comparisons](../choice389/README.md#weighted-proof) with the ordinary ridge-four cell allowance. The [certificate](cert.json.gz) has one list per leaf, keyed by $b$ followed by the path at 30 and possibly 42. The ten leaves use 512 whole-region tests and 1223 shape terms. All normalized margins are at least $24531192924/10^{15}$, with the smallest at $(10,3)$ on path 01. This contradicts necessary coverage on both templates.

Use the same [subset comparison](../choice389/README.md#extension-to-all-1296-pairs-with-even-36) as for 40. The permutation and subsets are chosen before the split at 30. Both fixed low parities and the available destinations at 30 and 42 are preserved. The checker verifies that among the 1584 pairs of the preceding result, exactly 1534 admit the transfer. The 50 unmatched pairs are precisely those in the two exceptions above.

## Replay

Set NOTE25 and UPDATE as in [the earlier instructions](../choice389/README.md#replay). In this directory run

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" --fast
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
~~~

Compare [replay.txt](replay.txt) and [confirm.txt](confirm.txt). Omit `--fast` for pure Python. The [second calculation](confirm.py) checks all choices at 30 and 42 using the independent rational [calculation for case 389](../choice389/confirm.py). Its margins can differ by one unit in the last place because of rounding.

The [optional search](search.py) uses the [priorities dependencies](../priorities/README.md#replay) and the floating-point accelerator. Regenerated proposals may differ and require their own exact replay.

~~~sh
python3 -Bu search.py "$NOTE25" /tmp/new-class28.json.gz "$UPDATE"
~~~

## Diagnostic for the remaining odd placements

In $(10,34)$ the odd classes at 28 and 40 may agree or disagree modulo 4. In the transformed coordinates of the comparison they are even. The two even regions are full, so we may choose 28 in half 0 by permuting the second binary digit on even integers. Test half 0 and half 1 for 40, using the [shared high charges for halves](../halves339/README.md#combining-the-tests).

For this experiment only, fix 30 and 60 in region 0, 42 and 66 in region 1, and 22, 70 and 88 in the parity of 10. The [floating-point probe](probe.py) uses 30 choices of caps, no assignment credits and an iteration limit of 40. The final [objectives](probe.txt) were approximately $-0.00012491$ for the same half and $-0.00022199$ for opposite halves. The half variables at 60 and 88 remained fractional in both runs. These are diagnostics of the relaxation. They neither certify feasibility nor rule out either branch.

~~~sh
python3 -Bu probe.py "$NOTE25" "$UPDATE"
~~~
