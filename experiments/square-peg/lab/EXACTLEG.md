# One exterior angle and exact lengths

Status: Proof draft

[A125 / L148](notes/exactleg.md) has two checks, a degree calculation on a full polygon and a local construction on a specified arc.

```sh
python3 exactleg.py examples/exactleg.json --case cut --compare --details
python3 exactleg.py examples/exactleg.json --case pole
python3 exactleg.py examples/exactleg.json --case sweep
python3 -m unittest -v test_exactleg
```

All inputs use a positive simple `polygon` without the repeated last vertex and a strictly interior `observer`. Use integers or rational strings. Omit `--case` for a single input object. Results use rational strings or expressions in a quadratic field. No floating point tolerances enter either test.

## Counting at a length

Supply `length` as in [L146](LENGTHBINS.md). For each exterior triangle the three signed columns record the exterior defects from the next to the opposite vertex at $A,B,C$. The degree in each row must alternate. The parity of one plus the odd degree in column three predicts the quotient parity for larger squares with $\sum B_i+m$ odd. Only parity one certifies existence by this test.

With `--compare` the checker also enumerates the larger squares independently, recomputing the four interior diagonal defects on each. The example has 16 exterior contacts, degree $-1$ on the odd selection and 14 larger squares. Its predicted parity zero agrees with enumeration. A degenerate slice can return `regular=false`. An unresolved enumeration gives `comparison=null`.

## Extracting the triple

Supply `abc` as three edge clocks, with time $j+t$ on edge $j$ at fraction $t$. The optional clock cut `start` defaults to zero. The interval spanning $A,C,U$ after this cut and the point $D$ must lie in the open half-plane based at the observer with inward normal `axis`. This local test needs no global clearance estimate. Choose `base_squared` in $[|AU|^2,s^2)$, defaulting to the left endpoint.

The checker verifies oddness, first hit, equality of the clipped defect and the diagonal alignment. It returns $U$, the point $P$ on the extended diagonal, the adjusted endpoint $U'$ and the middle point $Q$. Read the triple as $A,Q,U'$ when `A_first` is true, and in reverse otherwise. The two examples use side 100.

| Case | First hit $U$ | Aligned point $P$ | Adjusted endpoint $U'$ | $M^2$ |
| --- | --- | --- | --- | --- |
| pole | $(0,80)$ | $(100,100)$ | $(30,86)$ | 20000 |
| sweep | $(0,60)$ | $(155,155)$ | $(25,85)$ | 20000 |

In `middle`, take the **least positive root** among the quadratics $at^2+bt+c$ given as triples of coefficients in `positive_roots`. Use this fraction of the directed `segment`. It specifies the first exit from the intersection of the two open radius-$M$ disks. Each listed quadratic has $a>0,c<0$ and is nonnegative at 1. An unlisted disk contains the whole segment by convexity. The certificate works even if two successive choices require nested radicals. For rational segment endpoints and centers the checker also returns the explicit `point`. The examples illustrate the construction regardless of any other squares on the polygon.
