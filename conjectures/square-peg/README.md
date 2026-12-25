# The square peg problem

For a continuous one-to-one traversal of a circle in the plane, must some four image points be the corners of a positive-size square? A square's edges may cross the curve. The question here makes no smoothness, length or traversal-order assumption.

**Project status — unresolved.** We have sufficient conditions, controls against several stronger claims and finite computations. No construction here is a square-free Jordan curve.

[Definitions](../../definitions/README.md) · [Lemma index](../../lemmas/README.md) · [Working inventory](Square_Peg_Lemmas.md) · [Experiments](../../experiments/square-peg/README.md) · [Counterexamples](../../counterexamples/README.md)

## Why four rotated copies lead to a test

Hold a candidate center $M$ fixed. Rotate the curve about $M$ through zero, one, two and three quarter turns. A point in the intersection other than $M$ gives four distinct corners on the original curve by undoing the rotations. Conversely every inscribed square gives such an intersection at its center. The side is $\sqrt{2}$ times the distance from the intersection point to $M$.

This lets an observer test a proposed center. If $M$ lies on the curve, it appears in all four renderings automatically. If a proposed center fails, the test gives no general direction in which to move it. The [completion equations](../../lemmas/geometry/L01-square-completion.md) avoid the need to choose the center first.

## What a proof still needs

| Route | What would suffice | What remains to show |
|---|---|---|
| Approximation | Along some convergent approximation, one square per selected stage has side uniformly bounded below. [L2](../../lemmas/analysis/L02-physical-limit.md) then passes it to the limit. | Derive a positive bound from the target or construction without already assuming that the target contains a square. The bound may depend on the curve. |
| Local degree | Isolate a compact family of genuine squares of odd degree modulo two away from collisions. [L5](../../lemmas/topology/L05-isolated-parity.md) then forces persistence. | Control the full isolating boundary through a deformation. A finite series of empty bands cannot do this. [L7](../../lemmas/topology/L07-connected-collapse.md) describes a proposed obstruction. |
| Observer | Under the [L12 deduction](../../lemmas/topology/L12-eligible-chord-sweep.md), an eligible chord family would need to reach every interior observer if a curve were square-free. | Exclude a single eligible path between the two ends of the chord cylinder. Even when the straight bases cover the interior, the covering chords may belong to separate families. |
| Local crossings | [L11](../../lemmas/geometry/L11-local-crossings.md) gives sufficient geometric arrangements. | Show a qualifying arrangement exists, or identify a complementary class and handle it by another method. |
| Winding (Proof draft) | [L32](../../lemmas/analysis/L32-isolated-winding.md) and [L33](../../lemmas/analysis/L33-radial-growth.md) treat radial arms. [L34](../../lemmas/analysis/L34-radial-returns.md) allows some repeated radii using bounds on return angles and radial variation. [L35](../../lemmas/analysis/L35-inner-passages.md) and [L36](../../lemmas/analysis/L36-summing-passages.md) use counts of inner passages to reach return exponents below one. [L37](../../lemmas/analysis/L37-equal-radii.md) allows a square-integrable decreasing majorant on visit counts. | Control unrestricted returns and the area integral, or establish a different route for curves outside these hypotheses. |
| Boundary angles (Proof draft) | [L38](../../lemmas/analysis/L38-endpoint-winding.md) derives Liouville regularity from a weighted sum of angular oscillations about boundary points. [L39](../../lemmas/analysis/L39-boundary-circles.md) reduces the test to circles at dyadic radii. [L40](../../lemmas/analysis/L40-fixed-center.md) uses one center for the entire tail sum. | Exclude large winding over repeated visits to the same annulus on a square-free curve. [L47](../../lemmas/analysis/L47-thinspiral.md) shows why those visits need not yield a long contiguous winding without further assumptions. |
| Harmonic measure (Proof draft) | [L41](../../lemmas/analysis/L41-harmonic-measure.md) relates annular winding to how small a boundary arc looks from both the interior and the exterior. | A possible counterexample needs arcs of comparatively large diameter with exponentially small harmonic measure from both sides. |
| Interior contact order (Proof draft) | [L83](../../lemmas/topology/L83-orders.md) separates signed interior contact degrees by the position of the third boundary point and compares them to all six square orders. | The forced order can depend on the side. At a single polygon gap both orders may have odd degree. |
| Outer annuli (Proof draft) | [L82](../../lemmas/geometry/L82-shells.md) forces an ordered square with a side bound from windows that leave their central disks unrestricted. | A qualifying cover has yet to be found for arbitrary Jordan traversals. |
| Lifted disk (Proof draft) | [L81](../../lemmas/topology/L81-chambers.md) forces either an interior contact on a specified lift or two passages, one strictly inside the suffix hull. | The two possibilities may coexist. The three arcs require a common lift. |
| Crossing order (Proof draft) | [L80](../../lemmas/topology/L80-treepath.md) orders all nonzero lifted crossings by separation and restricts the limits of connected families with nonidentity contributions. | Both possible values of the identity count remain compatible with the path test. |
| Four-point lift (Proof draft) | [L79](../../lemmas/topology/L79-fiber.md) locates two families on one lift and forces every letter in a contributing word to have its vertex inside the suffix hull. | The argument leaves both families possible on a general Jordan curve. |
| Marked triples (Proof draft) | [L78](../../lemmas/topology/L78-marked.md) restricts both contact families to a prescribed lift and forces a passage beyond the missing square corner. | The test records all four chronological triples. Unrestricted Jordan curves can have complicated subarcs between contacts. |
| Winding on a subarc (Proof draft) | [L77](../../lemmas/topology/L77-suffix.md) forces two connected families of three boundary contacts with fixed odd and even winding if an ordered square is absent. | A loop of chords excluding one required class would suffice. The general obstruction is unresolved. |
| Ordered endpoint directions (Proof draft) | [L76](../../lemmas/topology/L76-sweeps.md) permits a clockwise sweep through a semicircle while restricting counterclockwise increases to a right angle in traversal order. | A finite cover is required. The quantitative bound has an additional endpoint test. |
| Endpoint sectors (Proof draft) | [L75](../../lemmas/topology/L75-sectors.md) uses a finite cover by arcs seen in right angles from their endpoints to force an ordered square with a size bound. | The sector tests constrain the ends of the arcs. Winding and regularity inside them are unrestricted. |
| Moving disks and reversals (Proof draft) | [L74](../../lemmas/analysis/L74-envelope.md) bounds mean oscillation in radius on square-free paths and reduces primitive convergence on nested disk arms to a pointwise limit. | The center speed has two-sided chord bounds. Unrestricted reversal peaks remain possible. |
| Preserving square sets (Proof draft) | [L73](../../lemmas/analysis/L73-nowhere.md) perturbs polygonal embeddings to dimension-one examples with the same squares and no Liouville regular subarc. | The starting square set is finite. A closed example retains exactly one square. |
| Interleaved spirals (Proof draft) | [L72](../../lemmas/geometry/L72-interleaved.md) constructs a square-free arc with an interior point of Liouville nonregularity, even with nonzero derivative there. | The two ends remain distinct. |
| Homothetic levels (Proof draft) | [L71](../../lemmas/analysis/L71-homothety.md) forces a square near two sufficiently close homothetic levels of any convex body except a disk centered at the origin. | The error must be controlled relative to the spacing of the levels. |
| Unbounded signed area (Proof draft) | [L70](../../lemmas/analysis/L70-attachment.md) constructs a square-free Jordan arc with unbounded signed areas near its endpoint. | The construction gives an open arc. |
| Rapid approach to a circle (Proof draft) | [L69](../../lemmas/geometry/L69-lacunary.md) constructs square-free spirals of arbitrarily small diameter with arbitrarily large signed area, even allowing an outward radial ray. | The limiting circle is excluded. |
| Net winding (Proof draft) | [L68](../../lemmas/geometry/L68-plateau.md) forces a square from net winding in a narrow middle band with suitable radial changes at the ends. | A winding that reverses can fail the net angle test. |
| Trace area (Proof draft) | [L67](../../lemmas/analysis/L67-occupancy.md) identifies the trace area selected by converging primitives and classifies the limits of closed integrals. | Closed integrals alone do not control running primitives. |
| Detours across scales (Proof draft) | [L66](../../lemmas/analysis/L66-anchored.md) locates long detours on both sides in disjoint annuli, with two starting points for all intermediate radii. | One fixed start can fail for the signed area bound. |
| Two round levels (Proof draft) | [L65](../../lemmas/geometry/L65-offsets.md) forces a square on paths winding in two annuli whose radial errors are small compared with the center displacement. | The radii must be comparable and the centers distinct. |
| Nonconvex loops (Proof draft) | [L64](../../lemmas/topology/L64-lifts.md) forces a square on long winding paths near polygons without a winding family of squares. | A winding family makes the test inconclusive. |
| Strip crossings (Proof draft) | [L63](../../lemmas/geometry/L63-folds.md) forces a square on three crossings under a sharp angle bound at each end. | Arbitrarily many crossings alone do not suffice. |
| Limiting primitives (Proof draft) | [L62](../../lemmas/analysis/L62-primitives.md) classifies the primitives of a regular Jordan curve by measures dominated by the area of its trace. | Regularity is assumed. |
| Interior and exterior (Proof draft) | [L61](../../lemmas/analysis/L61-gates.md) forces unbounded intrinsic distances in both domains for the same pairs of endpoints. | The separating intervals may be arbitrarily short. |
| Four paths (Proof draft) | [L59](../../lemmas/geometry/L59-neck.md) gives a sharp reach for two pairs of paths departing from opposite tips. | The opening cones or the separate tip comparisons are hypotheses. |
| Conformal radii (Proof draft) | [L58](../../lemmas/analysis/L58-geodesics.md) characterizes regularity on null traces by signed integrals along images of radii. | [L60](../../lemmas/analysis/L60-conjugate.md) gives an equivalent test using squared boundary distances in harmonic measure. |
| Square directions (Proof draft) | [L57](../../lemmas/analysis/L57-directions.md) forces a square near a convex boundary missing a square direction and bounds the aspect ratio of the exceptions. | The nested result still needs actual boundary tracking. |
| Convex bodies (Proof draft) | [L55](../../lemmas/analysis/L55-convex.md) allows arbitrary convex profiles and vertical ends on nested thin bodies with one reflection axis. | [L56](../../lemmas/analysis/L56-width.md) allows asymmetric bodies when the diameter is at least a billion times the minimum width. |
| Horizontal steps (Proof draft) | [L54](../../lemmas/analysis/L54-chains.md) forces a square on two continuous paths by bounding the change of height in a finite chain. | A high or low band must clear the step costs. |
| Interior crosscuts (Proof draft) | [L53](../../lemmas/analysis/L53-crosscuts.md) characterizes Liouville regularity on null traces by a countable family of interior crosscuts. | The integrals on small crosscuts must tend uniformly to zero. |
| Actual returns (Proof draft) | [L51](../../lemmas/analysis/L51-depth.md) forces signed areas bounded away from zero in every direction near one point of any square-free curve. | The nested excursion domains may be very thin. |
| Parallel slices (Proof draft) | [L49](../../lemmas/analysis/L49-slices.md) gives Liouville regularity from integrable height variation on the ordered visits to parallel lines. [L50](../../lemmas/analysis/L50-cancellation.md) retains cancellations on each side. | [L52](../../lemmas/analysis/L52-sections.md) replaces the variation hypothesis with an integrable bound on signed section integrals. |
| Elliptical turns (Proof draft) | [L44](../../lemmas/geometry/L44-elliptic.md) forces a square on two turns of an ellipse with sufficiently small semiaxis variation, uniformly for large aspect ratios. [L45](../../lemmas/analysis/L45-nested.md) treats nested ellipses with moving centers and axes. | The ratio must stay separated from one. |
| Line excursions (Proof draft) | [L43](../../lemmas/analysis/L43-variation.md) bounds area by coordinate variation at reciprocal sum one, including finite 2-variation. | The more general hull-area criterion still needs uniform control on short arcs. |
| Separated arcs (Proof draft) | [L42](../../lemmas/analysis/L42-passages.md) forces a square by comparing vertical separation in three slabs, even for arcs that double back. [L46](../../lemmas/analysis/L46-returncost.md) allows repeated vertical visits. [L48](../../lemmas/analysis/L48-signed.md) keeps cancellations on subarcs with a local primitive. | The return areas at the possible corner positions must be controlled. |

These are alternative sufficient routes. The work does not establish any of them in full generality. A marked solution can shrink while a second solution remains large. Conversely, finding a limiting square does not automatically pick a sequence of nearby squares on arbitrary approximations.

## What the observer can distinguish

[The circumdisk proposal](../../lemmas/topology/L10-circumdisk-parity.md) and [the filled-square proposal](../../lemmas/topology/L13-filled-square-parity.md) both compare a coverage parity with an inside bit and a count of partial contacts. They use different events. Their finite checks reuse the same 20 polygons and the same 25 observers per polygon. The resulting bits differ at 167 of 500 placements. Neither test resolves a zero bit into “none” or “evenly many.”

A separate [ray-counting replay](../../experiments/square-peg/traversal/Ray_replay.md) checked 19,200 observer placements and angles on 1,600 polygons. Exchanging inside and outside at corner $B$ preserved the parity in every trial, while changing the raw count 8,444 times. Two triangle cases distinguish the choices.

[The envelope check](../../experiments/square-peg/envelope/README.md) uses a third question. Does any eligible chord go through a particular region? The calculation excludes such chords for one polygon and specified nearby curves. The angular argument in L12 supplies existence under its hypotheses. L13 is an independent attempt to locate a square covering the missed point and thereby control size.

## Which measurements keep the traversal intact?

[L14–L18](../../lemmas/README.md) record what winding and boundary returns constrain. L19 gives an exterior separating loop for the stronger weak-crossing test. L20–L22 use exchanging observers, bent paths and coupled corner windings. [L23](../../lemmas/topology/L23-two-observers.md) reconstructs the ordered base from **simultaneous** readings and detects a genuine path by winding. The [traversal experiments](../../experiments/square-peg/traversal/README.md) include tests where one observer splices together distinct chords even after recording length, gap and unwrapped angle.

### What the connector test now requires

A [75-edge polygon](../../experiments/square-peg/traversal/Comb.md) defeats the proposed search over **all fixed normalized connector shapes** in a proof draft. It contains an explicit square. For a [base-dependent assignment](../../experiments/square-peg/traversal/Connector_criterion.md) a missed observer is equivalent to one continuous bit separating the ends. A further [depth-direction argument](../../experiments/square-peg/traversal/Depth_directions.md) would suffice with this bit on equally deep strict chords alone. Constructing it for all curves remains open here.

## Next review

1. Compare any proposed obstruction with the strict path **before** the outward perturbation in [Hugelmeyer’s Theorem 1 proof](https://arxiv.org/pdf/2301.01340#page=6). A connected weak set alone may use boundary contacts.
2. Check the joined configuration space and the connected-component argument in the [L13 review](../../experiments/square-peg/hull/Review.md). The [arrowhead](../../experiments/square-peg/traversal/Arrowhead_Review.md) defeats the universal search for a missing ratio on straight bases.
3. Use the [edge and continuous-family controls](../../experiments/square-peg/hull/Triangle.md) to distinguish a geometric contact from conservative rejection by the finite solver. Can the reader handle singular contacts by a certified local degree calculation?
4. To test the observer on new data, freeze new inputs and rejection rules before comparing the two solvers. Keep the first 500 comparisons as regression cases.

## Sources and provenance

The starting questions and the observer construction came from Jonathon McReynolds's square peg investigation. The working arguments, simulations and controls were developed with AI assistance. No novelty or independent peer review is claimed. The [reported experiments](reported-experiments.md) preserve the separately supplied Claude results and distinguish them from the local reproductions.

- [Matschke, On the Square Peg Problem and Its Relatives, section 2](https://arxiv.org/pdf/1001.0186#page=5) for parity and isolated regions.
- [Hugelmeyer, Inscribed Squares and Relation Avoiding Paths](https://arxiv.org/abs/2301.01340) for the square envelope. The observer deductions here have their own review status.
- [Spiral source notes](../../experiments/square-peg/spiral/annulus.md) for the assumptions in the Asano–Ike and Greene–Lobb results used in this project.
- [Conformal diagonal notes](../../experiments/square-peg/diagonals/conformal-barrier.md) for the sources behind the two clock choices. Further citations are kept with the arguments they support.
