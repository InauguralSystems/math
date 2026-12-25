# Square peg lab

Status: Proof draft

Use these tools to find and inspect square vertices on polygonal paths, check sufficient geometric conditions and test restrictions on a proposed sweep of chords. The numerical tools need only Python 3.10 or later and its standard library. The optional PDF builder uses additional software.

**Scope.** An exact witness proves existence on the supplied polygonal paths. The [research notes](#research-notes) are proof drafts. No computation here resolves the conjecture for arbitrary Jordan curves.

**Main draft.** [A10](notes/radial.md) gives a proposed square theorem for Jordan curves assembled from finitely many radial and Liouville regular arcs. A radial arm must meet each centered circle in its range exactly once, but its angle can reverse arbitrarily. The key local estimate is [A9](notes/recurrence.md). [A11](notes/returns.md) allows repeated crossings under additional bounds. [A14](notes/fibres.md) gives a sufficient condition based on the number of visits to circles. [Run the finite checks](RADIAL.md) on the sample profiles. [A15](notes/endpoint.md) gives a second approach using angular changes about boundary points.

## Inspect squares

Run from this directory. Open the resulting HTML file locally in a browser. All data and drawing code are embedded.

~~~sh
python3 report.py examples/winding.json examples/transverse.json -o inspect.html
~~~

Select an input and use the arrow buttons to move between witnesses. The viewer gives exact coordinates, segment indices and interpolation parameters. The drawing and displayed side length are rounded. The two sample inputs give **8 and 4 distinct squares**, respectively, with zero rational residual. Both searches use both possible assignments of the middle paths. Each count applies only to the listed paths and assignments.

To add all 20 archived polygons, append `../observer/curves.json` to the input list. A single polygon can also be supplied as `{"polygon":[[0,0],[4,0],[0,3]]}`. Arrays of input objects are accepted by the report builder. Each object's optional `id` labels its view. Polygon edges are closed automatically.

For your own data, use one or more input files in the same command. The renderer limits each search to two million segment combinations by default. Adjust this with `--max-cases`. Keep the original inputs for reproducibility. The viewer template only gets data when built with the command above.

## Command-line tools

| Question | Example command | Interpretation |
|---|---|---|
| Which segments contain a square? | `python3 search.py --either-order examples/transverse.json` | [Exact solver](SEARCH.md) with degenerate cases and family samples |
| Which squares are in the same family? | `python3 components.py examples/box.json --graph` | [Connected components](COMPONENTS.md) and their cyclic relabeling on a simple polygon |
| Does square parity survive a redraw? | `python3 persistence.py examples/box.json --subdivisions 2` | [Uniform error in matching time](notes/persistence.md) with a squared side bound |
| Can a square cover a particular observer? | `python3 directional.py examples/box.json --sectors` | [Four-ray test](notes/directional.md) for circumdisk coverage and minimum size |
| Does a winding burst suffice? | `python3 radial.py examples/burst.json` | [Exact lift checks](RADIAL.md) for a piecewise affine angle in squared radius |
| What if the radius reverses? | `python3 returns.py examples/returns.json` | [Return angles](RADIAL.md#allowing-the-radius-to-reverse) and first-hit intervals |
| How many inner passages occur? | `python3 crossings.py examples/crossings.json` | [Count passages](RADIAL.md#counting-inner-passages) and test narrow bursts |
| Where is the narrow burst? | `python3 concentrate.py examples/concentrate.json` | [Subdivision](RADIAL.md#locating-a-burst) and finite comparisons |
| How far apart are visits to one circle? | `python3 fibres.py examples/fibres.json` | [Equal-radius spreads](RADIAL.md#equal-radii) and first-visit oscillation |
| What is the winding of a chord closure? | `python3 endpoint.py examples/endpoint.json` | [Visible point and endpoint angles](ENDPOINT.md) compared to a direct count |
| How many points can one circle meet? | `python3 circles.py examples/circles.json` | [Maximum over all boundary centers](CIRCLES.md) at a specified radius |
| How large is the winding sum at one point? | `python3 tails.py examples/tails.json` | [Rational bounds on the infinite tail](TAILS.md) at a specified boundary point |
| Do two passages force a square? | `python3 passages.py examples/passages.json` | [Gaps and corner positions](PASSAGES.md) for two polygonal arcs |
| How does area compare with 2-variation? | `python3 variation.py examples/variation.json` | [Excursions and signed area](VARIATION.md) against exact variation norms |
| Can opposite height changes force a square? | `python3 elliptic.py examples/elliptic.json` | [All solutions at each test position](ELLIPTIC.md) on two polygonal paths |
| Are the sampled ellipses nested? | `python3 nested.py examples/nested.json` | [Exact containment and motion bounds](NESTED.md) for rational snapshots |
| Can the possible corners lie on folds? | `python3 returncost.py examples/returncost.json` | [Bounds on areas of returns](RETURNCOST.md) for the two end tests |
| How much area can very thin turns enclose? | `python3 thinspiral.py examples/thinspiral.json` | [Exact block areas](THINSPIRAL.md) without traversing every turn |
| How much return area cancels? | `python3 signed.py examples/signed.json` | [Exact signed differences](SIGNED.md) at possible corner lines |
| How much do repeated visits change height? | `python3 slices.py examples/slices.json` | [Exact variation on vertical lines](SLICES.md) and its area bound |
| How much do same-side excursions cancel? | `python3 cancellation.py examples/cancellation.json` | [Exact integral of the signed bound](CANCELLATION.md) over all vertical slices |
| How deep are the nested excursions? | `python3 depth.py examples/depth.json` | [Layer areas and signed depths](DEPTH.md) for a vertical return |
| How much winding cancels on a line? | `python3 sections.py examples/sections.json` | [Signed section integrals](SECTIONS.md) for vertical returns |
| Do different crosscuts give the same increment? | `python3 crosscuts.py examples/crosscuts.json` | [Compare exact integrals and loop areas](CROSSCUTS.md) |
| Can finite chains force a square on folded paths? | `python3 chains.py examples/chains.json` | [Height and gap tests](CHAINS.md) with global separation |
| What if the height ranges overlap? | `python3 localchains.py examples/localchains.json` | [Chain inequalities](LOCALCHAINS.md) using only nearby pairs |
| Can corners get stuck at the ends of the paths? | `python3 convex.py examples/convex.json` | [Clamped times](CONVEX.md) on polygonal crossings |
| How thin are the nested polygons in a common frame? | `python3 width.py examples/width.json` | [Widths and vertical sections](WIDTH.md) from finite snapshots |
| Which square directions occur in a convex polygon? | `python3 directions.py examples/directions.json` | [Exact intervals](DIRECTIONS.md) including families of squares |
| How do radial integrals recover a sector area? | `python3 geodesics.py examples/geodesics.json` | [Exact sector calculations](GEODESICS.md) for polynomial maps |
| How far must paths extend on each side of a narrow gap? | `python3 neck.py examples/neck.json --witness` | [Sharp cone reach](NECK.md) and a direct square search |
| How do radial integrals compare to conjugate Fourier coefficients? | `python3 conjugate.py examples/conjugate.json` | [Coefficients and truncation bounds](CONJUGATE.md) for polynomial maps |
| How far must routes travel on both sides? | `python3 gates.py examples/gates.json --summary` | [Crossing counts and route lengths](GATES.md) inside the hull |
| Which changes of primitive can the trace area support? | `python3 primitives.py examples/primitives.json` | [Switching between two extremes](PRIMITIVES.md) on a finite mesh |
| Do three passages satisfy the fold conditions? | `python3 folds.py examples/folds.json --witness` | [Exact angle and separation tests](FOLDS.md) with a square witness |
| Can a labelled square wind all the way around a polygon? | `python3 lifts.py examples/lifts.json` | [Exact lift test](LIFTS.md) on the entire polygonal square space |
| Can two winding paths use their offset centers to force a square? | `python3 offsets.py examples/offsets.json --witness` | [Exact offset annulus test](OFFSETS.md) with a square witness |
| Which two starting points force detours to both outside arcs? | `python3 anchored.py examples/anchored.json` | [Restricted transition sums](ANCHORED.md) and signed area differences |
| Can a binary choice have a fractional limiting density? | `python3 occupancy.py examples/occupancy.json` | [Weak and strong convergence](OCCUPANCY.md) on a synthetic trace |
| Do two radial changes bracket enough net winding? | `python3 plateau.py examples/plateau.json --witness` | [Exact angle and radius check](PLATEAU.md) with a square witness |
| How much signed area can a square-free arc carry? | `python3 lacunary.py examples/lacunary.json` | [Exact spiral bounds](LACUNARY.md) at arbitrarily small scales |
| How close to a straight tip can a new spiral safely fit? | `python3 attachment.py examples/attachment.json` | [Exact separation from square completions](ATTACHMENT.md) for a first attachment |
| Do two paths wind closely enough around two concentric squares? | `python3 homothety.py examples/homothety.json --witness` | [Exact checks for two square levels](HOMOTHETY.md) with independent square search |
| Can two spiral arms leave a straight line and return without introducing a square? | `python3 interleaved.py examples/interleaved.json` | [Exact bounds](INTERLEAVED.md) on the clock shift, exit rays, spacings and area targets. |
| Can an edge interval be changed while retaining every square vertex? | `python3 nowhere.py examples/nowhere.json --inventory` | [Exact clearance and turn counts](NOWHERE.md) for one insertion, with the original square inventory. |
| Do moving centers and the net change of angle force a square? | `python3 envelope.py examples/envelope.json` | [Local angular bounds](ENVELOPE.md) with exact tail, mean and frozen-center comparisons. |
| Does a cover by endpoint sectors force an ordered square of controlled size? | `python3 sectors.py examples/sectors.json --witness` | [Sector and separation tests](SECTORS.md) with a real-time minimum and exact square coordinates. |
| Does keeping the order of the endpoint directions allow a wider sweep? | `python3 sweeps.py examples/sweeps.json --witness` | [Exact ordered angle test](SWEEPS.md) comparing the same cover with full endpoint sectors. |
| What do right-triangle contacts at one gap say about small squares? | `python3 suffix.py examples/suffix.json --squares` | [Exact contact components and winding](SUFFIX.md) compared with an independent count of square labelings. |
| Can the order of turns around two punctures change the parity test? | `python3 marked.py examples/marked.json --squares` | [Exact words and retained crossings](MARKED.md) with a separate count of short marked square labelings. |
| Can one choose a reference crossing without an isotopy? | `python3 fiber.py examples/fiber.json` | [Three-puncture words](FIBER.md) from the complete diagonal, with signed sums for three probe directions. |
| How do the nonzero crossing words fit together? | `python3 treepath.py examples/treepath.json` | [Order the edges](TREEPATH.md) and recover their signs independently from the last region. |
| How do the three boundary arcs locate a fourth corner? | `python3 chambers.py examples/chambers.json` | [Four states](CHAMBERS.md) with exact ordered passages and a check of each intervening hull inclusion. |
| Can a cover ignore backtracking in a central disk? | `python3 shells.py examples/shells.json --witness` | [Annulus tests](SHELLS.md), a lower bound and an exact ordered square. |
| How do both traversal orders contribute to the interior degree? | `python3 orders.py examples/orders.json --all --squares` | [Six signed comparisons](ORDERS.md) including local square degrees at polygon vertices. |
| Can one nonsupport arc contain a fixed vertex of a spanning family? | `python3 supportarc.py examples/supportarc.json` | [Exact convex tests](SUPPORTARC.md) with rational witnesses and infeasibility certificates. |
| Which arc contributes when the total degree cancels? | `python3 insertions.py examples/insertions.json` | [Eighteen signed comparisons](INSERTIONS.md) with independent square labelings. |
| Can a rotated nonsupport arc fit inside the domain? | `python3 transfer.py examples/transfer.json` | [Exact translation search](TRANSFER.md) for two choices of fixed point. |
| Can a boundary circuit with two moving comparison points force a square? | `python3 circuit.py examples/circuit.json` | [Exact circuit search](CIRCUIT.md) with rational paths and perturbation bounds. |
| How can the lifted angle counts force a common winding index? | `python3 common.py examples/common.json` | [Parity checker](COMMON.md) and formal examples for any integer index. |
| How much height reversal does a curve with two tips require? | `python3 tips.py examples/tips.json --witness` | [Two-tip tests](TIPS.md) and an independently checked ordered square. |
| Can winding force a square? | `python3 annuli.py examples/winding.json` | Angular range and radius conditions on all path segments |
| Can a straight inner path work? | `python3 annuli.py examples/transverse.json` | Transverse displacement and winding checks |
| Does a finite spiral meet the size and count test? | `python3 spiral.py spiral-example.json` | [Piecewise linear profiles](SPIRAL.md), including errors and injectivity |
| Can a word rule out a family of chords? | `python3 word.py --example commutator` | [Loop words](WORD.md) distinguish loops with identical winding sums |

Each tool in the table writes JSON. Use a file name or a dash for standard input. The sufficient-condition checkers return exit status 1 for inconclusive and 2 for malformed input. Their positive results certify the hypotheses of the corresponding proof draft. The direct solver gives a separate way to check polygonal examples.

## Annulus input

Start with [winding.json](examples/winding.json) or [transverse.json](examples/transverse.json). Path values are arrays of coordinate pairs. Consecutive points define straight segments. Supply integers, decimal JSON numbers or quoted rational numbers. The checker uses the given coordinates exactly. Set the optional origin with an array of two coordinates, defaulting to the origin of the plane.

Use a positive radius $r$ and a thickness $0<d\le r/10$. The path T must stay between radii $1.3r$ and $1.6r$ and have one endpoint at each of these two radii. A middle path must stay between $r$ and $r+d$. Each middle path needs at least $7/6$ turn more angular range than T. The range is the difference between maximum and minimum of a continuous lift in turns, allowing backtracking.

- **Winding mode** uses one middle path P. The inner path Q stays within $[2d,r/2]$ and has at least $2/3$ turn more angular range than T.
- **Transverse mode** takes P or the pair P1 and P2. Q stays within radius $r/2$. Write $D=(r+d)^2-r^2$. At one endpoint $X$ of Q require $2\det(Y,X)>D$ for all points $Y$ of T, in coordinates relative to the origin. At the other require $2\det(Y,X)<-D$ throughout. Alternatively, one endpoint may be the origin if the two middle paths have strictly disjoint radial ranges and the opposite endpoint meets one of the strict determinant tests. These tests use the whole outer path. The [argument](notes/transverse.md) allows a smaller subset.

The tool computes minimum radii including interior orthogonal projections. Angular extrema occur at segment endpoints when the segment misses the origin. Rational determinants track crossings of the positive ray. Taking complex angle differences first lets the code compare the residual angle with 30° and 60° by squaring slopes. The field named floor_12_times_excess_turns is the floor of twelve times the difference from the range on T. Values of 14 and 8 meet the respective thresholds exactly. The reported side bound $29r/50$ rounds the proved lower bound down.

An inconclusive result can occur even for paths with an exact square. For a control, shorten Q in the transverse example to end at $(0,1/20)$. The determinant condition fails, but the direct solver still finds squares.

## Research notes

| Record | Lab note | Claim and dependencies | What remains |
|---|---|---|---|
| [L24](../../../lemmas/geometry/L24-three-annuli.md) · Proof draft | [A1 · Three annuli](notes/cross-scale.md) | Square completion and Poincaré–Miranda give a count and size bound and a necessary restriction on radial arms with rapidly growing angles. | The inner and middle windings may occur on widely separated scales. |
| [L25](../../../lemmas/geometry/L25-transverse-displacement.md) · Proof draft | [A2 · Transverse displacement](notes/transverse.md) | The same completion and a corrected face sign allow a straight inner path. | An inner arc can remain close to the line of the outer crossing. |
| [L26](../../../lemmas/analysis/L26-finite-spiral.md) · Proof draft | [A3 · Finite spiral](notes/spiral.md) | Two finite differences and a phase calculation give size, multiplicity and perturbation bounds. | The long plateau and radial control are additional assumptions. |
| [L27](../../../lemmas/topology/L27-chord-word.md) · Proof draft | [A4 · Loop word](notes/free-group.md) | A disk chart and a support line refine the L22 winding test. A point-pushing example separates the criteria. | A trivial word still passes. Membership of the connecting path in the domain needs separate justification. |
| [L28](../../../lemmas/topology/L28-square-multiplicity.md) · Proof draft | [A5 · Multiplicity](notes/multiplicity.md) | L8 and cyclic relabeling force four distinct squares at every boundary point if a compact separating component lacks half-turn symmetry. | Existence of such a component is already an extra assumption. |
| [L29](../../../lemmas/geometry/L29-four-rays.md) · Proof draft | [A6 · Four rays](notes/directional.md) | Radial deformation and cyclic parity force a square of controlled size on certain compact sets separating the origin from infinity. | Suitable observer and directional bounds are required. |
| [L30](../../../lemmas/topology/L30-uniform-tube.md) · Proof draft | [A7 · Persistence](notes/persistence.md) | Interval exclusion, connected components of grid cells and local parity give a uniform certificate for a continuous redraw. | There may be no isolated odd group known to persist. |
| [L31](../../../lemmas/analysis/L31-tangent-products.md) · Proof draft | [A8 · Tangent products](notes/tangent.md) | Area integrals force cancellations for disjoint separating families, with additional tests for polygons and regular curves. | Separation alone has not been shown to force cyclic invariance. |
| [L32](../../../lemmas/analysis/L32-isolated-winding.md) · Proof draft | [A9 · Isolated burst](notes/recurrence.md) | Simultaneous angular equations on an ordered simplex and a telescoping estimate force a square if the middle oscillation dominates the outer oscillation. | Assumes a radial arm reaching the origin. |
| [L33](../../../lemmas/analysis/L33-radial-growth.md) · Proof draft | [A10 · Radial growth](notes/radial.md) | A9 and outward iteration bound the angle on square-free radial arms. With Asano–Ike this gives squares on finite concatenations as specified there. | An arbitrary arc may return to the same radius many times. |
| [L34](../../../lemmas/analysis/L34-radial-returns.md) · Proof draft | [A11 · Radial returns](notes/returns.md) | An ordered fixed point construction and cancellation on completed excursions extend A10 to some nonmonotone radii. | Requires bounds on the angle during returns and on the variation of a power of the radius. |
| [L35](../../../lemmas/analysis/L35-inner-passages.md) · Proof draft | [A12 · Inner passages](notes/crossings.md) | Two starting radii force distinct passages below a narrow burst. | The finite bound depends on the passage count and the burst width. |
| [L36](../../../lemmas/analysis/L36-summing-passages.md) · Proof draft | [A13 · Summing costs](notes/summation.md) | Concentration and variation control the sum of passage costs for return exponents below one. | Requires weighted radial variation. |
| [L37](../../../lemmas/analysis/L37-equal-radii.md) · Proof draft | [A14 · Equal radii](notes/fibres.md) | Control spread on each circle or use a square-integrable upper bound on visits. | Arbitrary curves can have many visits on small scales. |
| [L38](../../../lemmas/analysis/L38-endpoint-winding.md) · Proof draft | [A15 · Endpoint winding](notes/endpoint.md) | An endpoint identity and conformal approximation give a summability test on all Jordan curves. | Requires uniform angular bounds over boundary centers. |
| [L39](../../../lemmas/analysis/L39-boundary-circles.md) · Proof draft | [A16 · Individual circles](notes/circles.md) | Move the center to replace annular oscillation by single-circle readings at dyadic radii. | The estimates still range over all centers. |
| [L40](../../../lemmas/analysis/L40-fixed-center.md) · Proof draft | [A17 · Fixed center](notes/tails.md) | A conformal energy estimate permits a single center throughout each tail sum. | The tails must tend to zero uniformly over centers. |
| [L41](../../../lemmas/analysis/L41-harmonic-measure.md) · Proof draft | [A18 · Harmonic measure](notes/modulus.md) | Integral bounds on boundary displacement give the winding criterion. | The parametrization uses harmonic measure from one or both sides. |
| [L42](../../../lemmas/analysis/L42-passages.md) · Proof draft | [A19 · Two passages](notes/passages.md) | Forces a square by comparing vertical separation in three slabs, even for arcs that double back. | The possible corner positions in the two end tests need single vertical fibers. |
| [L43](../../../lemmas/analysis/L43-variation.md) · Proof draft | [A20 · Complementary variation](notes/variation.md) | Bounds area by coordinate variation at reciprocal sum one, including finite 2-variation. | The more general hull-area criterion still needs uniform control on short arcs. |
| [L44](../../../lemmas/geometry/L44-elliptic.md) · Proof draft | [A21 · Elliptical turns](notes/elliptic.md) | Forces a square on two turns of an ellipse with sufficiently small semiaxis variation, uniformly for large aspect ratios. | The ratio must stay separated from one. |
| [L45](../../../lemmas/analysis/L45-nested.md) · Proof draft | [A22 · Nested ellipses](notes/nested.md) | Allows moving centers and rotating axes under inclusion, with no upper bound on aspect ratio. | The ellipses must remain nested and uniformly noncircular. |
| [L46](../../../lemmas/analysis/L46-returncost.md) · Proof draft | [A23 · Areas of returns](notes/returncost.md) | Replaces single vertical fibers in A19 with bounds on convex hulls of returns to one line. | The total area of the hulls can be infinite. |
| [L47](../../../lemmas/analysis/L47-thinspiral.md) · Proof draft | [A24 · Thin spiral](notes/thinspiral.md) | Constructs unbounded signed chord areas while every contiguous subarc in a prescribed round annulus has bounded angular range. | The arms themselves contain squares on every tail. |
| [L48](../../../lemmas/analysis/L48-signed.md) · Proof draft | [A25 · Signed returns](notes/signed.md) | Bounds returns by local primitive differences, allowing cancellation even when all the absolute estimates diverge. | Each window must have all visits on a common piece with a Liouville primitive. |
| [L49](../../../lemmas/analysis/L49-slices.md) · Proof draft | [A26 · Parallel lines](notes/slices.md) | Gives Liouville regularity from integrable height variation on the ordered visits to parallel lines. | Absolute differences can overcount signed returns. |
| [L50](../../../lemmas/analysis/L50-cancellation.md) · Proof draft | [A27 · Signed jumps](notes/cancellation.md) | Uses partial sums of signed height changes on each side of a vertical line. | Variation on individual lines must still be finite almost everywhere. |
| [L51](../../../lemmas/analysis/L51-depth.md) · Proof draft | [A28 · Nested excursions](notes/depth.md) | Forces signed areas bounded away from zero in every direction near one point of any square-free curve. | The nested excursion domains may be very thin. |
| [L52](../../../lemmas/analysis/L52-sections.md) · Proof draft | [A29 · Signed sections](notes/sections.md) | Bounds signed areas by counting jumps past each height before integrating. | A common integrable bound over levels is required. |
| [L53](../../../lemmas/analysis/L53-crosscuts.md) · Proof draft | [A30 · Interior crosscuts](notes/crosscuts.md) | Characterizes Liouville regularity on null traces by a countable family of interior crosscuts. | The integrals on small crosscuts must tend uniformly to zero. |
| [L54](../../../lemmas/analysis/L54-chains.md) · Proof draft | [A31 · Horizontal steps](notes/chains.md) | Forces a square on two continuous paths by bounding the change of height in a finite chain. | A high or low band must clear the step costs. |
| [L55](../../../lemmas/analysis/L55-convex.md) · Proof draft | [A32 · Thin convex bodies](notes/convex.md) | Allows arbitrary convex profiles and vertical ends on nested thin bodies with one reflection axis. | The horizontal span must be at least 2048 times the half-height. |
| [L56](../../../lemmas/analysis/L56-width.md) · Proof draft | [A33 · Moving frames](notes/width.md) | Removes reflection symmetry for sufficiently thin nested convex bodies. | The diameter must be at least a billion times the minimum width. |
| [L57](../../../lemmas/analysis/L57-directions.md) · Proof draft | [A34 · Square directions](notes/directions.md) | Forces a square near a convex boundary missing a square direction and bounds the aspect ratio of the exceptions. | The nested result still needs actual boundary tracking. |
| [L58](../../../lemmas/analysis/L58-geodesics.md) · Proof draft | [A35 · Conformal radii](notes/geodesics.md) | Characterizes regularity on null traces by signed integrals along images of radii. | Control must be uniform over rays. |
| [L59](../../../lemmas/geometry/L59-neck.md) · Proof draft | [A36 · Four paths through a neck](notes/neck.md) | Gives a sharp reach for two pairs of paths departing from opposite tips. | The opening cones or the separate tip comparisons are hypotheses. |
| [L60](../../../lemmas/analysis/L60-conjugate.md) · Proof draft | [A37 · Squared boundary distances](notes/conjugate.md) | Characterizes regularity on null traces by the continuous harmonic conjugate of a squared distance. | The signed imbalance must vanish uniformly over middle points. |
| [L61](../../../lemmas/analysis/L61-gates.md) · Proof draft | [A38 · Separating intervals](notes/gates.md) | Forces unbounded intrinsic distances in both domains for the same pairs of endpoints. | The separating intervals may be arbitrarily short. |
| [L62](../../../lemmas/analysis/L62-primitives.md) · Proof draft | [A39 · All limiting primitives](notes/primitives.md) | Classifies the primitives of a regular Jordan curve by measures dominated by the area of its trace. | Regularity is assumed. |
| [L63](../../../lemmas/geometry/L63-folds.md) · Proof draft | [A40 · Three strip crossings](notes/folds.md) | Forces a square on three crossings under a sharp angle bound at each end. | Arbitrarily many crossings alone do not suffice. |
| [L64](../../../lemmas/topology/L64-lifts.md) · Proof draft | [A41 · Open paths near a nonconvex loop](notes/lifts.md) | Forces a square on long winding paths near polygons without a winding family of squares. | A winding family makes the test inconclusive. |
| [L65](../../../lemmas/geometry/L65-offsets.md) · Proof draft | [A42 · Two annuli with different centers](notes/offsets.md) | Forces a square on paths winding in two annuli whose radial errors are small compared with the center displacement. | The radii must be comparable and the centers distinct. |
| [L66](../../../lemmas/analysis/L66-anchored.md) · Proof draft | [A43 · Detours in disjoint annuli](notes/anchored.md) | Locates long detours on both sides in disjoint annuli, with two starting points for all intermediate radii. | One fixed start can fail for the signed area bound. |
| [L67](../../../lemmas/analysis/L67-occupancy.md) · Proof draft | [A44 · Trace area and closed integrals](notes/occupancy.md) | Identifies the trace area selected by converging primitives and classifies the limits of closed integrals. | Closed integrals alone do not control running primitives. |
| [L68](../../../lemmas/geometry/L68-plateau.md) · Proof draft | [A45 · A winding interval between radial changes](notes/plateau.md) | Forces a square from net winding in a narrow middle band with suitable radial changes at the ends. | A winding that reverses can fail the net angle test. |
| [L69](../../../lemmas/geometry/L69-lacunary.md) · Proof draft | [A46 · Square-free spirals](notes/lacunary.md) | Constructs square-free spirals of arbitrarily small diameter with arbitrarily large signed area, even allowing an outward radial ray. | The limiting circle is excluded. |
| [L70](../../../lemmas/analysis/L70-attachment.md) · Proof draft | [A47 · A square-free nonregular arc](notes/attachment.md) | Constructs a square-free Jordan arc with unbounded signed areas near its endpoint. | The construction gives an open arc. |
| [L71](../../../lemmas/analysis/L71-homothety.md) · Proof draft | [A48 · Two homothetic convex levels](notes/homothety.md) | Forces a square near two sufficiently close homothetic levels of any convex body except a disk centered at the origin. | The error must be controlled relative to the spacing of the levels. |
| [L72](../../../lemmas/geometry/L72-interleaved.md) · Proof draft | [A49 · Two interleaved spirals with opposite exits](notes/interleaved.md) | Constructs a square-free arc with an interior point of Liouville nonregularity, even with nonzero derivative there. | The two ends remain distinct. |
| [L73](../../../lemmas/analysis/L73-nowhere.md) · Proof draft | [A50 · Preserving every square while destroying regularity on every subarc](notes/nowhere.md) | Perturbs polygonal embeddings to dimension-one examples with the same squares and no Liouville regular subarc. | The starting square set is finite. A closed example retains exactly one square. |
| [L74](../../../lemmas/analysis/L74-envelope.md) · Proof draft | [A51 · A logarithmic angular envelope for moving disks](notes/envelope.md) | Bounds mean oscillation in radius on square-free paths and reduces primitive convergence on nested disk arms to a pointwise limit. | The center speed has two-sided chord bounds. Unrestricted reversal peaks remain possible. |
| [L75](../../../lemmas/topology/L75-sectors.md) · Proof draft | [A52 · Endpoint sectors and cancellation of local square counts](notes/sectors.md) | Uses a finite cover by arcs seen in right angles from their endpoints to force an ordered square with a size bound. | The sector tests constrain the ends of the arcs. Winding and regularity inside them are unrestricted. |
| [L76](../../../lemmas/topology/L76-sweeps.md) · Proof draft | [A53 · Endpoint directions with large clockwise sweeps](notes/sweeps.md) | Permits a clockwise sweep through a semicircle while restricting counterclockwise increases to a right angle in traversal order. | A finite cover is required. The quantitative bound has an additional endpoint test. |
| [L77](../../../lemmas/topology/L77-suffix.md) · Proof draft | [A54 · Right triangles with prescribed suffix winding](notes/suffix.md) | Forces two connected families of three boundary contacts with fixed odd and even winding if an ordered square is absent. | A loop of chords excluding one required class would suffice. The general obstruction is unresolved. |
| [L78](../../../lemmas/topology/L78-marked.md) · Proof draft | [A55 · Marking the four triples of a square](notes/marked.md) | Restricts both contact families to a prescribed lift and forces a passage beyond the missing square corner. | The test records all four chronological triples. Unrestricted Jordan curves can have complicated subarcs between contacts. |
| [L79](../../../lemmas/topology/L79-fiber.md) · Proof draft | [A56 · The whole diagonal fixes a four-point lift](notes/fiber.md) | Locates two families on one lift and forces every letter in a contributing word to have its vertex inside the suffix hull. | The argument leaves both families possible on a general Jordan curve. |
| [L80](../../../lemmas/topology/L80-treepath.md) · Proof draft | [A57 · The crossing words form a path in a tree](notes/treepath.md) | Orders all nonzero lifted crossings by separation and restricts the limits of connected families with nonidentity contributions. | Both possible values of the identity count remain compatible with the path test. |
| [L81](../../../lemmas/topology/L81-chambers.md) · Proof draft | [A58 · Where is the missing corner relative to the lifted disk?](notes/chambers.md) | Forces either an interior contact on a specified lift or two passages, one strictly inside the suffix hull. | The two possibilities may coexist. The three arcs require a common lift. |
| [L82](../../../lemmas/geometry/L82-shells.md) · Proof draft | [A59 · A square from tests on outer annuli](notes/shells.md) | Forces an ordered square with a side bound from windows that leave their central disks unrestricted. | A qualifying cover has yet to be found for arbitrary Jordan traversals. |
| [L83](../../../lemmas/topology/L83-orders.md) · Proof draft | [A60 · Interior contacts in a fixed traversal order](notes/orders.md) | Separates signed interior contact degrees by the position of the third boundary point and compares them to all six square orders. | The forced order can depend on the side. At a single polygon gap both orders may have odd degree. |
| [L84](../../../lemmas/geometry/L84-supportarc.md) · Proof draft | [A61 · Convex constraints on interior contact degrees](notes/supportarc.md) | Forces all nonzero interior degrees onto the preferred lift under bounds on nonsupport arcs or three sharp supports. | A spanning preferred family remains possible. The hull tests allow collapsed completions. |
| [L85](../../../lemmas/topology/L85-insertions.md) · Proof draft | [A62 · Signed square counts by insertion arc](notes/insertions.md) | Splits the six signed degrees by insertion arc and rules out every rooted contribution except the distinguished positive one under L84’s geometric tests. | Signed cancellation leaves individual square counts undetermined. |
| [L86](../../../lemmas/topology/L86-transfer.md) · Proof draft | [A63 · Transferring a contact degree between gaps](notes/transfer.md) | Uses interior comparison points to isolate one triangle gap and improves the diameter bound using the inradius. | Tests with one fixed point may miss comparisons with two moving points. |
| [L87](../../../lemmas/topology/L87-circuit.md) · Proof draft | [A64 · A square from a circuit of comparison points](notes/circuit.md) | Forces a distinguished square when two comparison points travel with a boundary point of nonzero winding. | An isosceles right triangle fails all six circuit tests. |
| [L88](../../../lemmas/topology/L88-common.md) · Proof draft | [A65 · A common winding index for two completed corners](notes/common.md) | Forces spanning strict chords and single contacts with equal winding indices and a trivial connector word. | The common index can be arbitrary in the formal parity data. |
| [L89](../../../lemmas/geometry/L89-tips.md) · Proof draft | [A66 · A square from height reversals at two tips](notes/tips.md) | Forces a positive cyclic square when neither marked tip supports the required reversals on both arms. | The local reversal tests require separate arms. A weaker bound allows crossings of the chord. |

In the records on nested bodies, a cyclic concatenation is always assumed to form a Jordan curve. The A identifiers refer to the full arguments in this directory. Each L identifier links to its record in the lemma index. No priority or independent verification is claimed.

## Build the review PDF

Run `python3 review.py review.pdf` from the lab directory to typeset A9 through A11 and the review checklist. Use `python3 review.py --continuation continuation.pdf` for A12 through A18 and the boundary review guide. The second cover reads the exact five-turn example from [the endpoint input](examples/endpoint.json). Use `python3 review.py --passages passages.pdf` for A19 through A25 and the review checklist. The third cover draws the three slabs and a square from a direct search of [the two folded passages](examples/passages.json). Use `python3 review.py --sections sections.pdf` for A26 through A33. The fourth cover compares the three interior paths from [the crosscut example](examples/crosscuts.json). Use `python3 review.py --limits limits.pdf` for A34 through A41. The fifth cover draws three exact squares from [the clipped polygon](examples/directions.json). Tables in this volume use array, booktabs, calc and longtable. Use `python3 review.py --levels levels.pdf` for A42 through A44. The sixth cover shows a square computed on [two winding paths](examples/offsets.json). Use `python3 review.py --spirals spirals.pdf` for A45 through A50. The seventh cover shows the only square on [an obtuse triangle](examples/obtuse.json) and a safe insertion interval. Use `python3 review.py --sectors sectors.pdf` for A51 through A53. The eighth cover shows the four marked points and an ordered square on [a nonconvex polygon](examples/sectors.json). Use `python3 review.py --contacts contacts.pdf` for A54 through A59. The ninth cover shows the three outward diagonal hits of the [22-edge example](examples/treepath.json). The final review guide illustrates the first [annulus](examples/shells.json). The commands use Pandoc, pdfLaTeX with Latin Modern, amsmath, amssymb, microtype, xcolor, titlesec, geometry and hyperref, plus the Python packages ReportLab and pypdf. It uses Liberation fonts for the cover when available. The source chapters are Markdown files in `notes/`. The guides and cover diagrams are in [review.py](review.py). Rebuilding replaces the named PDF. Read it before sharing. The builder is separate from the numerical test suite.

## Replay

~~~sh
python3 -B -m unittest discover -v
~~~

In the full repository, run the lab alone from the root with `python3 verification/check.py --suite lab --verbose`. The tests compare exact squared distances against the search output, exercise singular and collapsed inputs, check angle thresholds and adverse controls, and test the data embedded in the report. Browser layout is outside the automated suite.

### Recheck the archived polygons

Run `python3 audit.py` from this directory inside the repository. This requires the sibling observer and hull archives. The audit searches each polygon directly, checks filled-square membership by oriented edge tests, and checks circumdisk membership using the dot product with the diagonal endpoints. It reads only the frozen data from the other experiments. It recovered 396 distinct squares summed over the 20 polygons and reproduced both counts at all 500 placements. The range tests rejected 15,775,044 of 15,810,848 segment combinations, leaving 35,804 exact linear systems. These are regression cases drawn from the repository, with no claim of blind validation.

### Check the larger tracking collection

Use `python3 tracking_check.py --case teeth-2-512` to compare all 249 squares on the original 512-edge example against the stored edge parameters. Run `python3 tracking_check.py --jobs 4` for both tracking archives. This optional check requires the sibling tracking directory. It compares sets of exact vertex quadruples, disregarding labels. It matched all 9,793 squares on 87 polygons in the recorded run. Interval pruning left 1,064,409 systems from 2,147,280,483,072 possible segment assignments. The observer and tracking collections overlap.

### Rebuild the sample paths

The script [build.py](examples/build.py) regenerates the two example files with rounded vertices. The rounding defines the inputs. The straight edges between those vertices differ from circular arcs, which is why both endpoints and segment interiors are tested. Rebuilding replaces the two JSON files in that directory.
