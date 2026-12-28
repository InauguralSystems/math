# L292 in Lean 4

**Formalized at regular lengths, even when the traversal stops.** [`L292.prescribed_side_of_regular_length`](L292.lean) allows zero velocity. [`L292.smooth_regular`](L292.lean) retains the nowhere-zero velocity hypothesis from [Inscribed rectangles with a prescribed side, §§1–3](../conjectures/square-peg/Prescribed_Side.md) and follows from the stronger theorem. The [full smooth statement](L292/Statement.lean) is a proposition named `SmoothPrescribedSide`. Critical lengths and the finite-length case remain open in this formalization.

## Statement

Let $\gamma:\mathbb R\to\mathbb C$ be a $C^2$ map of period one, injective on $[0,1)$. Its velocity may vanish, so the curve can have a corner if the traversal slows to a stop there. Write $D=\operatorname{diam}(\gamma(\mathbb R))$ and fix $0<s<D$. The [regular-value condition](L292/Regular.lean) requires the differential of

$$
\rho(a,b)=|\gamma(b)-\gamma(a)|
$$

to be nonzero at **every** pair with $\rho(a,b)=s$. The two parameters are real lifts of points on $\mathbb R/\mathbb Z$. The condition allows either partial derivative to vanish by itself.

There are four points $A,A+u,A+u+v,A+v$ on the curve with $|u|=s$, $v\ne0$ and $u\cdot v=0$. [`vertices_distinct`](L292.lean) checks that these points are pairwise distinct. Their order along the curve is unrestricted.

## Simple polygons

**Argument on paper.** Lean checks the theorem above. The construction of the polygonal traversal and the following description of its critical lengths have not been formalized.

Merge collinear subdivisions, then give each edge an equal share of one period. On an edge from $P$ to $Q$, let local time $t$ run from 0 to 1 and use

$$
P+q(t)(Q-P),\qquad q(t)=10t^3-15t^4+6t^5.
$$

Since $q'(t)=30t^2(1-t)^2$, the traversal moves strictly forward inside each edge. Its velocity and acceleration vanish at both ends, so the pieces join to give a $C^2$ traversal, including at the closing corner. Simplicity gives injectivity on $[0,1)$.

At a positive length, each partial derivative of $\rho$ is, up to sign, the projection of the corresponding velocity onto the chord. A partial derivative vanishes exactly when its endpoint is at a corner or lies inside an edge perpendicular to the chord. A critical chord must pass this test at both ends. For this traversal, the following list gives all critical lengths in $(0,D)$.

- **Two corners.** The distance between them.
- **One corner and one edge interior.** The perpendicular distance from the corner to the edge, provided the foot lies inside the segment.
- **Two edge interiors.** The gap between parallel edges when a common perpendicular meets the interiors of both segments.

These distances can coincide. For a triangle the longest side is the diameter, so the regularity argument leaves out **at most five lengths** in $(0,D)$, from two sides and three altitudes. An altitude whose foot lies beyond the opposite side contributes nothing. The argument makes no claim about rectangles at the exceptional lengths.

## Check the proof

With Git, Bash and [elan](https://github.com/leanprover/elan) installed, run from the repository root with network access on the first build.

```sh
cd lean
./setup.sh
lake --log-level=error build
```

The log setting keeps repeated dependency warnings out of successful build output. The [toolchain](lean-toolchain) and [manifest](lake-manifest.json) pin Lean and mathlib to 4.37.1. The build checks the transitive axiom lists of both theorems with `#guard_msgs` and `#print axioms`. The expected list contains only Lean's standard `propext`, `Classical.choice` and `Quot.sound`. A proof hole or an additional axiom would fail that check.

## Why two loops suffice

1. [Find a chord and move it](L292/Regular.lean). Rotate the gradient of $\rho^2$ by a quarter turn to get a [tangent field](L292/Tangent.lean). Squaring gives a smooth function even on the diagonal. At a positive regular length this field never vanishes on the level.
2. [Close the orbit](L292/Return.lean). Reduce integer-time samples modulo one. Near an accumulation point, two samples lie on the same [short integral arc](L292/Flow.lean). Uniqueness gives an exact return. The [least positive return](L292/Period.lean) gives a simple loop, and the endpoint lifts make the same number of turns.
3. [Exchange the endpoints](L292/Align.lean). This reverses the flow. If the original and exchanged loops met, uniqueness would give a chord equal to its reversal halfway between the two times. Positive length rules that out.
4. [Compare the records](L292/Pair.lean). Equal records on distinct ordered chords give a [rectangle](L292/Collision.lean). Otherwise the records give two disjoint Jordan curves. The [chord integral](L292/Action.lean) vanishes on each loop. The [area and winding computation](L292/LoopArea.lean) then puts the origin inside both curves and gives them equal area, contradicting [strict nesting](L292/Nesting.lean).

The [planar record](L292/Record.lean) uses the unnormalized chord vector $u$ and midpoint $m$. Its squared radius is $s^2(H+m\cdot u)$. This changes the common area in the paper to $\pi Hs^2$ and preserves record equality.

## Reused proofs

- [JordanPick](https://github.com/rkirov/jordan_pick/blob/b3c9b7cf7358bf81a077d78ad67e6e8247869ddd/JordanPick/JordanCurve.lean) proves the Jordan curve theorem and the component properties used here.
- [MovingSofa](https://github.com/kim-em/isoperimetric/tree/43d68c73dcf24ff3ef06d7ff6c8ff443fc37946c/vendor/moving-sofa) by Dean Cureton uses those results for Jordan separation and proves the signed-area formula.
- [Isoperimetric](https://github.com/kim-em/isoperimetric/tree/43d68c73dcf24ff3ef06d7ff6c8ff443fc37946c/Isoperimetric) by Kim Morrison supplies the orientation and area results for rectifiable Jordan loops.

All three are Apache-2.0 licensed. [Setup](setup.sh) fetches the pinned Isoperimetric repository, including its copy of MovingSofa. [Lake](lakefile.toml) builds the imported modules without the separate isoperimetric benchmark. The upstream licenses stay with their sources. This repository's Lean code uses the [MIT license](../LICENSES/MIT.txt).
