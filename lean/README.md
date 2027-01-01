# L292 in Lean 4

For the separate [paired square measurements](../conjectures/square-peg/Paired_Cuts_Lean.md) target, use [the PairedCuts replay](../verification/README.md#paired-cuts-in-lean-4). The instructions below cover L292.

[**`L292.smooth_prescribed_side`**](L292/Smooth.lean) proves the [original statement](L292/Statement.lean) of part 1 of [Inscribed rectangles with a prescribed side](../conjectures/square-peg/Prescribed_Side.md). Every length strictly between zero and the diameter occurs as a side of an inscribed rectangle on a regular $C^2$ Jordan curve. This includes the critical lengths.

[**`L292.rectifiable_prescribed_side`**](L292.lean) proves [part 2](L292/PartTwoStatement.lean). On **any simple closed plane curve of finite length**, every length strictly between zero and the diameter is a side of an inscribed rectangle. The traversal need only be continuous and of bounded variation on $[0,1]$, with equal endpoints and injectivity on $[0,1)$. The theorem has no domain hypothesis.

The proof combines [the local domain lemma](#the-local-domain-lemma) with [the implication in §§6–7](#every-length-assuming-the-domain-lemma). [L292](../lemmas/analysis/L292-chordaction.md) has status **Formalized**. No mathematician has reviewed the paper. The frozen plans below record the scope and status at the start of each stage.

Jonathon McReynolds steered this work. OpenAI Codex, an AI agent, wrote the Lean proofs. The parts that came from other projects are credited under [Reused proofs](#reused-proofs).

## Smooth curves

Let $\gamma:\mathbb R\to\mathbb C$ be a $C^2$ map of period one, injective on $[0,1)$. Write $D=\operatorname{diam}(\gamma(\mathbb R))$ and fix $0<s<D$. Two different regularity conditions appear in the proofs.

- A **regular traversal** has $\gamma'(t)\ne0$ for all $t$. The [all-length proof](L292/Smooth.lean) assumes this.
- A **regular length** is a value $s$ at which the differential of $\rho(a,b)=|\gamma(b)-\gamma(a)|$ is nonzero at every pair with $\rho(a,b)=s$. Either partial derivative can vanish by itself. [`L292.prescribed_side_of_regular_length`](L292.lean) assumes this [condition](L292/Regular.lean) and allows the traversal to stop. [`L292.smooth_regular`](L292.lean) retains both hypotheses.

In either case there are four points $A,A+u,A+u+v,A+v$ on the curve with $|u|=s$, $v\ne0$ and $u\cdot v=0$. [`vertices_distinct`](L292.lean) checks that these points are pairwise distinct. Their order along the curve is unrestricted.

## Finite length and almost every side length

[`L292.rectifiable_ae_prescribed_side`](L292.lean) gives an independent proof for almost every length. The [fixed statement](L292/AEStatement.lean) uses only continuity and bounded variation on $[0,1]$, closure $\gamma(0)=\gamma(1)$ and injectivity on $[0,1)$. For each such curve the exceptional lengths form a Lebesgue null set in $(0,D)$, where $D$ is the diameter of $\gamma([0,1])$. The theorem gives four distinct vertices. The almost-everywhere conclusion alone cannot guarantee a rectangle at an individually prescribed length.

The [plan](AE_PLAN.md) and statement preceded the proof. Three steps let us reuse the loop, winding and area arguments from the smooth case.

1. [Parametrize by arclength](L292/ArcLength.lean) using Isoperimetric. Extend the new traversal periodically, keeping the same trace and a Lipschitz bound $K$.
2. [Count grid cells](L292/GridPacking.lean). In each of the $N^2$ cells, chord lengths differ from the center value by at most $K/N$. Count the resulting intervals containing $s$ and divide by $N$. The integral of this quantity over $s$ is $2K$. Fatou's lemma gives a bounded subsequence for almost every $s$. Points more than $1/N$ apart occupy distinct cells. The [shortest-loop argument](L292/ChainLimit.lean) needs this bound only at arbitrarily small scales.
3. [Average the curve over short intervals](L292/PeriodicAverage.lean) to obtain periodic $C^1$ approximations with the same Lipschitz bound. The smooth chord action vanishes for these approximations even if they cross themselves. [Integration by parts](L292/ContinuousAction.lean) moves the derivative off the approximation error, so uniform convergence suffices.

## The local domain lemma

[**`L292.local_domain_lemma`**](L292/LocalDomain.lean) proves the [local statement](L292/LocalDomainStatement.lean) used in §§4–5. Fix a simple periodic Lipschitz traversal and $0<s<D$. Suppose a compact set $K$ of ordered chords of length $s$ has exactly one nonpolar complementary region $U$. Then **two distinct chords in $K$ have the same record**. The argument uses no information about collisions elsewhere on the level.

The [plan](LOCAL_DOMAIN_PLAN.md) and the [unconditional statement](L292/PartTwoStatement.lean) preceded the proof. The Lean argument works with grid squares and continuous logarithms. It proves the area identity needed for these Lipschitz maps directly. The code measures angular increments in radians, so the closed boundary sum is $2\pi$ times the winding number.

1. **Signed area tends to zero.** In the [radial record](L292/DomainRecord.lean), a chord vector $u$ with midpoint $m$ maps to $\sqrt{H+m\cdot u}\,u$, with $H$ large enough to keep the radicand positive. On the prescribed level this preserves record equality. Select grid squares by their lower left corners in $U$. [Endpoint actions cancel](L292/GridAction.lean) on opposite sides of each square. Shared edges also cancel. On each remaining edge the [error](L292/EdgeAction.lean) is bounded by a constant times the mesh squared because the length differs from $s$ by at most a constant times the mesh. The [chord level is null](L292/ChordNull.lean) by the two-circle intersection bound and Fubini. Thus the [area of the cells near $K$](L292/GridCollar.lean) tends to zero, as does the [total signed area](L292/GridArea.lean).
2. **Winding accounts for all the area.** [Integrating each edge’s angular increment](L292/EdgeDisk.lean) over a disk containing the image gives the [area identity on each square](L292/CellDisk.lean). The integral of its absolute winding is bounded by a constant times the square's area. [Common refinements](L292/GridRefinement.lean) show that the sums of winding numbers stabilize almost everywhere. Only cells near $K$ can change their labels under refinement. The same bound on these cells and [Fatou's lemma](L292/GridTurn.lean) give convergence in $L^1$, so no area can concentrate on the null image of $K$.
3. **An injective record would force nonzero area.** Circle maps up to real lifts can be represented by nonvanishing complex maps modulo continuous logarithms. On a compact plane set, [directions from complementary regions generate these classes](L292/LogInduction.lean). The proof cuts the set into narrow strips and records integer jumps between logarithms. Choosing one direction from each bounded region gives [independent classes](L292/LogPoles.lean). An injective record would give a homeomorphism on $K$. The [half-turn reversal of chords](L292/TorusDuality.lean) accounts for the polar class. There is at most one nonpolar target region. A [test map](L292/GridTest.lean) makes one full turn across a strip from the diagonal to $U$. Since [logarithms give zero boundary winding](L292/GridLog.lean), the nonpolar target region must exist and carry nonzero winding. [All other regions have zero winding](L292/GridDegree.lean). The nonzero value on a nonempty open set contradicts the zero area integral.

## Every length assuming the domain lemma

[**`L292.rectifiable_side_of_domain_lemma`**](L292.lean) checks the implication from §4’s [`DomainLemma`](L292/DomainStatement.lean) to the conclusion of part 2. For each simple closed plane curve of finite length it gives a rectangle at **every** $0<s<D$. [The statement and plan](DOMAIN_PLAN.md) were fixed before the proof. The [local theorem](L292/LocalDomain.lean) now supplies the hypothesis of this intermediate theorem.

**The hypothesis.** Fix a period-one simple Lipschitz traversal and a length $0<s<D$. On the ordered chord level $X_s$, record the chord vector $u$ and the scalar $m\cdot u$, where $m$ is the midpoint. This scales each part of the paper’s record by $s$, preserving exactly its collisions. If the record is injective on $X_s$, no compact $K\subseteq X_s$ has exactly one nonpolar complementary domain. Changing from arclength to another simple Lipschitz traversal just relabels the two parameters by the same circle homeomorphism. This preserves the record, compact sets and complementary components.

**Why the hypothesis matters.** As stated, `DomainLemma` is logically equivalent to part 2. The Lean theorem gives one implication. Conversely, a rectangle with vertices $A,A+u,A+u+v,A+v$ gives two distinct oriented chords from $A$ to $A+u$ and from $A+v$ to $A+u+v$. Their vectors agree and their midpoint projections differ by $v\cdot u=0$. If part 2 holds, the record is never injective on a whole level in the range considered, so `DomainLemma` holds vacuously.

**The local version.** The argument in §§4–5 uses injectivity only on $K$. [`LocalDomainLemma`](L292/LocalDomainStatement.lean) says that for each compact $K\subseteq X_s$, if the record is injective on $K$, its complement cannot have exactly one nonpolar component. A collision elsewhere on $X_s$ alone would tell us nothing about injectivity on $K$. Lean checks [`LocalDomainLemma.domainLemma`](L292/LocalDomainStatement.lean) by restricting whole-level injectivity to $K$.

**The parameter space.** Cutting the torus along its diagonal gives the open cylinder of distinct ordered parameters. Compact $K$ misses a neighborhood of the diagonal. Capping the two ends separately gives a sphere with polar domains $A,B$ that may coincide. On the torus the diagonal joins them into one component $V$. Its frontier is $\partial A\cup\partial B$. The nonpolar components are unchanged. In Lean these are the components disjoint from the diagonal.

**The implication.** Fix $s$ and suppose there is no rectangle. Then the record is injective.

1. [Minimize a closed separator](L292/MinimalSeparator.lean) between a longer chord and the diagonal. The two distinguished components satisfy $K=\partial U=\partial V$. The [domain hypothesis supplies another component](L292/ThreeDomains.lean) $O$. A [real lift of a circle map on the open cylinder](L292/CylinderBoundary.lean) proves $P=\partial O$ connected. If $P$ split in two, a function equal to zero and one on the two parts would give incompatible lifts on the closures of $U$ and $O$.
2. [Isolated visits](L292/IsolatedVisits.lean) to $K$ on $P$ occur on at most countably many lines. A [one-dimensional grid count](L292/PartnerGrid.lean) gives finite fibers almost everywhere on the transverse pieces. Thus [accumulating partners](L292/PartnerNormal.lean) lie on the normal line for almost every first parameter. There are at most two, and swapping endpoints gives the horizontal bound.
3. [Translate the grid](L292/MeshPacking.lean) to avoid the exceptional lines. If one cell contains $P$, it suffices. Otherwise connectedness forces every occupied cell to meet $P$ on its perimeter. At most $4N$ hits, each in at most four cells, give a cover by at most $16N$ cells. [Transfer the packing bound](L292/SwapPacking.lean) to the frontier of $W=O\cup S(O)$, where $S$ swaps endpoints.
4. The [distance function of §7](L292/BoundaryLevel.lean) has level $s$ exactly on $\partial W$. Since this lies in $X_s$, the [loop and area criterion](L292/Smooth.lean) gives the [contradiction](L292/Domain.lean). The exceptional sets concern the grid lines. The prescribed length was arbitrary.

## Simple polygons

**Argument on paper.** A $C^2$ traversal can stop at a corner and change direction. This allows the regular-length theorem to apply to polygons. The construction of the traversal and the following description of its critical lengths have not been formalized.

Merge collinear subdivisions, then give each edge an equal share of one period. On an edge from $P$ to $Q$, let local time $t$ run from 0 to 1 and use

$$
P+q(t)(Q-P),\qquad q(t)=10t^3-15t^4+6t^5.
$$

Since $q'(t)=30t^2(1-t)^2$, the traversal moves strictly forward inside each edge. Its velocity and acceleration vanish at both ends, so the pieces join to give a $C^2$ traversal, including at the closing corner. Simplicity gives injectivity on $[0,1)$.

At a positive length, each partial derivative of $\rho$ is, up to sign, the projection of the corresponding velocity onto the chord. A partial derivative vanishes exactly when its endpoint is at a corner or lies inside an edge perpendicular to the chord. A critical chord must pass this test at both ends. For this traversal, the following list gives all critical lengths in $(0,D)$.

- **Two corners.** The distance between them.
- **One corner and one edge interior.** The perpendicular distance from the corner to the edge, provided the foot lies inside the segment.
- **Two edge interiors.** The gap between parallel edges when a common perpendicular meets the interiors of both segments.

These distances can coincide. For a triangle the longest side is the diameter, so the regularity argument leaves out **at most five lengths** in $(0,D)$, from two sides and three altitudes. An altitude whose foot lies beyond the opposite side contributes nothing. The finite-length theorem covers those exceptional lengths as well.

## Check the proof

With Git, Bash and [elan](https://github.com/leanprover/elan) installed, run from the repository root with network access on the first build.

```sh
cd lean
./setup.sh
lake --log-level=error build
```

The [toolchain](lean-toolchain) and [manifest](lake-manifest.json) pin Lean and mathlib to 4.37.1. The build checks the transitive axiom lists of the main theorems and the local domain lemma with `#guard_msgs` and `#print axioms`. The expected list contains only Lean's standard `propext`, `Classical.choice` and `Quot.sound`. A proof hole or an additional axiom would fail that check.

The [ellipse test](tests/CriticalEllipse.lean) checks an example where the distinction matters. Lean proves both that the minor axis of an ellipse with semiaxes 1 and 2 has critical length 2 and that the smooth theorem gives a rectangle with that side. The [coordinate test](tests/DomainCoordinates.lean) derives the conditional result for four distinct points on the original trace, checking the side length, opposite edges and dot product in coordinates. The [part 2 test](tests/PartTwoCoordinates.lean) starts with any two points farther apart than $s$ and recovers four parameters in $[0,1)$ directly from the unconditional theorem. To run the tests and replay the project modules in Lean’s kernel, stay in `lean/` and run

```sh
lake env lean -DautoImplicit=false tests/CriticalEllipse.lean
lake env lean -DautoImplicit=false tests/DomainCoordinates.lean
lake env lean -DautoImplicit=false tests/PartTwoCoordinates.lean
LEAN_NUM_THREADS=1 lake env leanchecker -v L292
```

## Second check

After building, run [`./check-nanoda.sh`](check-nanoda.sh) from `lean/`. The script runs `leanexport` on all four main theorems, the local domain lemma and their dependencies, then sends the result to `nanoda_bin`. Both programs come from the pinned toolchain. [nanoda.json](nanoda.json) requires all five declarations to be present and rejects every axiom except `propext`, `Classical.choice` and `Quot.sound`. A nonzero exit status from either program fails the check.

```bash
set -euo pipefail
bin="$(lean --print-prefix)/bin"
export LEAN_ABORT_ON_PANIC=1
lake env "$bin/leanexport" L292 -- \
  L292.smooth_prescribed_side L292.rectifiable_ae_prescribed_side \
  L292.rectifiable_side_of_domain_lemma L292.local_domain_lemma \
  L292.rectifiable_prescribed_side | \
  "$bin/nanoda_bin" nanoda.json
```

## Adding a main theorem

Append the theorem’s fully qualified name after `--` in `check-nanoda.sh` and to `pp_declars` in `nanoda.json`. Keep the existing names. If the new theorem’s module is not already imported, list it before `--`. Update the command above and run `./check-nanoda.sh` from `lean/` after rebuilding.

## How the proof covers critical lengths

At a critical chord both endpoint velocities are perpendicular to the chord. The flow used in the regular-length proof can stop there. [The full proof](L292/Smooth.lean) works on the entire level $X_s$ of ordered chords of length $s$. Section 3 of the paper follows this proof.

1. **Bound how many points fit on the level.** The velocities at a critical chord are nonzero and parallel. The [mixed second derivative](L292/CriticalChord.lean) of $\rho^2$ is therefore nonzero. A directional derivative argument covers the level locally by [four Lipschitz graphs](L292/GraphPatches.lean). Compactness gives a [uniform bound](L292/LevelPacking.lean) of $B/\delta$ on the number of points separated by more than $\delta$, for $0<\delta\le1$. Lean also checks a [two-intersection bound](L292/LineBound.lean) separately.
2. **Detect a loop.** Cut the parameter torus along the diagonal to get a cylinder. A chord longer than $s$ allows a [circle-valued map](L292/Obstruction.lean) on the sublevel $\rho\le s$ with opposite degrees on the two boundary circles. Swapping endpoints negates the map. A continuous real lift on $X_s$ would extend across the superlevel and give a [homotopy between the two boundary maps](L292/ObstructionLift.lean), which is impossible.
3. **Minimize.** The obstruction gives [closed chains](L292/LiftChain.lean) of arbitrarily short steps whose lifted angles change by a nonzero integer. In a [shortest chain](L292/ShortChain.lean), alternate points form a packing, so the total length stays bounded. [Compactness](L292/ChainLimit.lean) gives a Lipschitz loop and then one with the least speed bound in the lifted space. A repeated point would allow a [shorter loop](L292/SimpleLoop.lean) with nonzero angle change.
4. **Rule out meeting the swapped loop.** Assume there is no rectangle. The [area calculation for Lipschitz motions](L292/TorusArea.lean) forces every simple loop's record to have winding $+1$ or $-1$. If an arc joins a chord to its reversal, reverse time on just that arc and swap its endpoints. The [modified loop](L292/LevelLoop.lean) is still minimizing and simple. The chord directions at the ends of the arc are opposite, so reversing its angular increment changes the winding by an [odd integer](L292/WindingParity.lean). The difference between two unit windings is even.
5. **Compare areas.** The loop and its swap have disjoint records. Both enclose the origin and have the same area, contradicting [strict nesting](L292/Nesting.lean).

The [loop theorem](L292/LevelLoop.lean) works for any continuous function on the parameter torus that is symmetric under endpoint exchange, vanishes on the diagonal, exceeds $s>0$ somewhere and has a uniform packing bound at arbitrarily small scales on its level $s$. The [proof of §7](L292/Domain.lean) applies it to a function whose level is the boundary of $O\cup S(O)$. The [original plan](CRITICAL_PLAN.md) records the starting point.

## The regular-length proof by a flow

1. [Find a chord and move it](L292/Regular.lean). Rotate the gradient of $\rho^2$ by a quarter turn to get a [tangent field](L292/Tangent.lean). Squaring gives a smooth function even on the diagonal. At a positive regular length this field never vanishes on the level.
2. [Close the orbit](L292/Return.lean). Reduce integer-time samples modulo one. Near an accumulation point, two samples lie on the same [short integral arc](L292/Flow.lean). Uniqueness gives an exact return. The [least positive return](L292/Period.lean) gives a simple loop, and the endpoint lifts make the same number of turns.
3. [Exchange the endpoints](L292/Align.lean). This reverses the flow. If the original and exchanged loops met, uniqueness would give a chord equal to its reversal halfway between the two times. Positive length rules that out.
4. [Compare the records](L292/Pair.lean). Equal records on distinct ordered chords give a [rectangle](L292/Collision.lean). Otherwise the records give two disjoint Jordan curves. The [chord integral](L292/Action.lean) vanishes on each loop. The [area and winding computation](L292/LoopArea.lean) then puts the origin inside both curves and gives them equal area, contradicting [strict nesting](L292/Nesting.lean).

The [planar record](L292/Record.lean) uses the unnormalized chord vector $u$ and midpoint $m$. Its squared radius is $s^2(H+m\cdot u)$. This changes the common area in the paper to $\pi Hs^2$ and preserves record equality.

## Reused proofs

OpenAI’s [CircleDomains component argument](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/Analysis/CircleDomains/Topology/ComponentTopology.lean#L20-L27) (Apache-2.0) was a reference for disjointness of distinct complementary components. [ThreeDomains](L292/ThreeDomains.lean) uses mathlib’s `connectedComponentIn_eq` directly. The separator and cylinder lift proofs need no additional library.

- [JordanPick](https://github.com/rkirov/jordan_pick/blob/b3c9b7cf7358bf81a077d78ad67e6e8247869ddd/JordanPick/JordanCurve.lean) by Rado Kirov proves the Jordan curve theorem and the component properties used here.
- [MovingSofa](https://github.com/kim-em/isoperimetric/tree/43d68c73dcf24ff3ef06d7ff6c8ff443fc37946c/vendor/moving-sofa) by Dean Cureton uses those results for Jordan separation and proves the signed-area formula.
- [Isoperimetric](https://github.com/kim-em/isoperimetric/tree/43d68c73dcf24ff3ef06d7ff6c8ff443fc37946c/Isoperimetric) by Kim Morrison supplies the orientation and area results for rectifiable Jordan loops.

All three are Apache-2.0 licensed. [Setup](setup.sh) fetches and checks the pinned revisions of JordanPick and Isoperimetric, including the latter’s copy of MovingSofa. [Lake](lakefile.toml) builds the imported modules without the separate isoperimetric benchmark. The upstream licenses stay with their sources. This repository's Lean code uses the [MIT license](../LICENSES/MIT.txt).
