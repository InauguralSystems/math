# Moving-side crossing lists

Status: Proof draft

[Argument A68](notes/itinerary.md) · [L91](../../../lemmas/topology/L91-itinerary.md)

Run from this directory.

```sh
python3 itinerary.py examples/itinerary.json
python3 -m unittest -v test_itinerary
```

Give a simple counterclockwise `polygon` (or `xy`) and a rational `gap` strictly between zero and one, in laps. Each of the $n$ edges takes one time unit. Use fractions such as `"7/19"` for exact ratios. The closing vertex may be repeated once. A single dash reads standard input.

The two lists for $C$ and $D$ each report every crossing. The two times are the starting time of $A$ and the time of the boundary hit in edge units. A positive entry goes inside. The component is the [observer component](OBSERVER.md) at the sign indicated for that list. The opposite component uses the **same ordered pair of endpoints** at the opposite sign. Null means the remaining corner is exterior. The reduced word records rows of the form

```text
[corner, component, opposite component or null, hit on forward AB arc, entry sign]
```

This uses a coarser label than §2 of A68. It does not distinguish components of an intersection of open sets with the same separate component labels. Component numbers refer to this polygon and sign only. The word is cyclic, so the starting position is immaterial.

## Computation

Split the lap wherever $A$ or $B$ changes edge. The target is affine on each piece. Solve its intersection with each boundary edge by two determinants. A hit at a vertex or breakpoint, an overlap or a simultaneous hit returns `regular=false` without a word. The tool does not perturb such inputs. Invalid inputs exit with code 2.

At a regular hit the two boundary parameters defining an observer pair lie on open edges. The right vertex is also on an open edge. Its map from the two parameters is affine locally, so the inward condition cuts a single open half-plane there. Indeed if that affine map took values only on the right vertex's edge line, solving for the target from the first parameter and the moving right vertex would keep the target on the hit line, contradicting transversality.

Thus precisely one interior component approaches this point. The code finds it in the observer cell graph by testing closures of feasible cells. The segment from the limiting point to any feasible point in the same product satisfies all open constraints away from the limiting end. This also handles vertical seam intervals. A pushed loop can realize one crossing with the given sign by moving the right vertex by a constant small inward displacement near the hit. Away from such neighborhoods compactness excludes new hits.

The tool compares degree totals and reduced cycles with two interior observers per sign. It compares the two winding counts and checks the length bound. For the example $W=1$ and the two cycles each have length two. The joint word has length eight. At positive component zero the signed contributions are $+1$ inside and $-2$ outside, giving degree $-1$. At gap $13/19$ the cycles persist but $W=0$. On a polygon the word can change across square hits.
