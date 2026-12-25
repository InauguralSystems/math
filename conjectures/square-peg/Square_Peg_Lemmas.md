# Square peg problem | Lemma inventory

**Working question.** Does every simple closed plane curve contain the four vertices of a square of positive side length? The sides may leave the enclosed region.

**Status.** The general step remains open here. The entries distinguish elementary deductions, results using earlier literature, and our proof drafts. Numbering organizes the arguments and makes no claim of novelty. The [computational checks](../../experiments/square-peg/README.md) concern finite examples. See the [individual lemma records](../../lemmas/README.md) for dependencies and source links. No draft has been formally verified or independently peer reviewed.

## Notation and scope

Write $\Gamma=\gamma(\mathbb R/\mathbb Z)$ for a Jordan curve with a counterclockwise traversal. Let $\Omega$ be its bounded interior and $J(x,y)=(-y,x)$. Label a square $A,B,C,D$ in counterclockwise geometric order. An *ordered* square has that same order on the traversal. In square counts, identify the four cyclic choices of the first vertex. Count every traversal order unless specified.

For times use shorter circular distance $d(s,t)$. Three gap statistics have appeared.

| Symbol | Quantity | Largest possible value |
|---|---|---|
| $g$ | Smallest of all six pairwise time gaps | $1/4$ |
| $h$ | Smaller of the two opposite-vertex gaps | $1/2$ |
| $H$ | Larger of those two gaps | $1/2$ |

Then $g\le h\le H$. A subscript “max” takes the supremum over the indicated squares, with value zero for an empty set. The numerical thresholds are different. Under the hypotheses of L3, positivity along a subsequence transfers between all three statistics.

## Geometry and limits

### L1 · Square completion and total collapse — elementary

For distinct opposite vertices $A,C$, put $M=(A+C)/2$. The remaining vertices are $M\pm J(A-C)/2$. Equivalently set

$$
\Phi=(A+C-B-D,\ J(B-A)-(D-A)).
$$

A zero is a counterclockwise square or four coincident points. The two consecutive sides have equal length and differ by a quarter turn. Thus even one repeated vertex at a zero forces complete collapse. This reduces the geometry to two boundary points.

### L2 · Physical limit — compactness

If compact images $\Gamma_n$ converge to $\Gamma$ in Hausdorff distance and infinitely many contain squares of side at least $s>0$, the limit contains a square of side at least $s$. Extract a subsequence of four vertices in a common compact set, then use continuity of $\Phi$ and of side length. The argument requires no traversal or regularity. Only one surviving sequence is needed.

### L3 · Time separation — compactness with a common traversal

Suppose $\gamma_n\to\gamma$ uniformly with injective limit. Write $\eta_n=\|\gamma_n-\gamma\|_\infty$ and

$$
m(\delta)=\min_{d(s,t)\ge\delta}|\gamma(s)-\gamma(t)|>0.
$$

A square with $H\ge\delta>0$ has side at least $(m(\delta)-2\eta_n)/\sqrt2$. This follows from the triangle inequality on one diagonal. L2 then applies along any such subsequence. In the limit all four parameters are distinct, which explains the positivity statement above.

**Failure control.** Adding increasingly many shallow teeth to part of a triangle makes the maximum normalized arclength gap tend to zero while the same side-$1/2$ square survives. The changing clocks lack a common injective uniform limit.

### L4 · Local exclusion and the residual — elementary

A traversal arc with a strictly monotone linear projection cannot contain an ordered square. The sums of opposite projections would have to agree, impossible for four strictly ordered readings. A regular $C^1$ arc also excludes sufficiently small local squares of every order, since its short chords are nearly parallel.

For four collinear points with nonzero spread, the normalized residual $\|\Phi\|^2/\sum_{i<j}|p_i-p_j|^2$ is at least $(7-\sqrt{33})/8$. On the mean-zero subspace its eigenvalues are $1/4$ and $(7\pm\sqrt{33})/8$. This estimate does not cover arbitrary rough neighborhoods.

## What survives a deformation

### L5 · Isolated odd groups — standard degree argument

An isolated compact group of square configurations separated from collisions with nonzero mod-2 degree contains a square and persists under sufficiently small uniform perturbations. Through a continuous deformation the degree persists if the isolating boundary stays zero-free and the relevant solutions stay compact away from collapse. At regular isolated solutions this degree is parity. For a continuum use a small transverse perturbation inside the isolator.

A square-free band of side lengths throughout a deformation can supply such a boundary for the larger squares. A band empty at sampled times gives no guarantee between them. This is the principle in [Matschke, Lemma 2.5](https://arxiv.org/pdf/1001.0186#page=6).

### L6 · Chord history and local orientation — proof draft

For an ordered square, move the diagonal $AC$ to $BD$ by sliding $A$ to $B$ and then $C$ to $D$ along the traversal. The moving chord never vanishes. Its lifted angle change has the form $\pi/2+2\pi k$. The integer $k$ is locally constant along noncollapsed labeled families. One cyclic shift sends $k$ to $-k$, so $|k|$ and its parity survive forgetting the first label. Separately, cyclic relabeling reverses the sign of the local four-time degree, when nonzero.

**Failure control.** One fixed twisted curve has marked ordered squares with both history parities, both local signs and both strict circumdisk readings about the boundary tip in every combination at arbitrarily small scales. The tip has zero clearance. More generally, the marked-arc construction carries an individual marked square to collapse on a simple limiting curve. Other squares can survive. A persistent label alone supplies no positive size bound.

### L7 · Connected collapse obstruction — proof draft

Deform a circle to the target through either normalized interior or exterior conformal curves. Include stage in the configuration and close the set of ordered square orbits, retaining any actual limiting collisions. If the target has no compact isolated odd group, the connected component containing the initial circle family must meet collapse at the terminal stage.

The smooth intermediate stages exclude collapse locally. If the initial component missed every collision, compactness would separate it from them by a relatively open-and-closed block. L5 would transport the initial odd degree to the target. Consequently this component must attain every $h$ between zero and $1/2$. Connectedness alone supplies no continuous or monotone choice of a square. The intermediate values can occur on different curves.

### L8 · Separating families of actual squares — proof draft

Represent each directed square by its first directed side in the open cylinder of distinct ordered boundary pairs. A compact connected family separating the two cylinder ends must attain every initial vertex and side direction. The first-coordinate and chord-direction maps have nonzero winding on the cylinder and remain essential on a separating continuum. A lifted-angle argument using support lines forces traversal order for these squares.

If a compact component of directed solutions is invariant under advancing two corners, the separate diagonal argument gives uniqueness of such a component and quarter-turn invariance. Existence of an invariant component does not follow merely from separation. These families consist of actual squares, unlike the incomplete squares in L12.

## Observers and local certificates

### L9 · Circumdisk clearance — elementary

Fix $O\notin\Gamma$ with clearance $d_O=\operatorname{dist}(O,\Gamma)$. For a square of center $M$ and circumradius $r$,

$$
(A-O)\cdot(C-O)=|M-O|^2-r^2.
$$

A nonpositive reading puts $O$ in the closed circumdisk. For $z=|M-O|\le r$, some vertex is at squared distance at most $r^2+z^2-\sqrt2rz\le r^2$ from $O$. Hence the side is at least $\sqrt2\,d_O$.

**Failure control.** Even the center of the largest interior disk can miss the circumdisk of the only inscribed square. The tent examples move that disk arbitrarily far away in units of inradius. Choosing the deepest observer does not ensure a successful reading.

### L10 · Circumdisk parity — proof draft

If $O$ is on a square circumcircle, L9 already applies. Otherwise let $P_{\rm disk}$ be mod-2 degree for squares whose open circumdisks contain $O$, and let $b$ be one inside the curve and zero outside. The proposed identity is

$$
P_{\rm disk}=b\oplus W_{135}.
$$

Here $\oplus$ is addition modulo two. On the circle through $O$, label the first corner after $O$ counterclockwise by $A$. The rays to $A,D$ are separated by $135^\circ$. The three-contact degree $W_{135}$ uses $A,D,C$ on the curve with $B$ strictly inside. The disk and triple counts change at the same boundary events. Multiple hits on one ray must be retained. A zero parity can include a positive even count.

### L11 · Local crossing tests — sufficient conditions

**Four crossings.** Center four coordinate rectangles at $(-1,1),(1,1),(1,-1),(-1,-1)$. Run the two top rectangles horizontally and the bottom two vertically. If $0<3\delta\le L<1$, each rectangle has half-width $\delta$ and half-length $L$, and the curve has a compact connected crossing between its short ends in each, a square has one vertex in each crossing and side at least $2-2\delta$. The predicted longitudinal position uses three transverse errors. Poincaré–Miranda gives simultaneous equality. Approximation by short chains handles connected sets. The factor three is sharp for these prescribed contacts.

**Independent directions.** For disjoint boxes with residual $\Phi=\Phi(p)+Tt+Nv$, longitudinal half-lengths $L$ and transverse bounds $\delta$, invertible $T$ and the componentwise inequality $|T^{-1}\Phi(p)|+|T^{-1}N|\delta\le L$ suffice. This allows directions the preceding test misses, including a circle.

**Two arcs.** A horizontal base with a continuous return arc above it staying between its endpoints' vertical lines has a square. Split the return at its maximum height, shear the first half by $(x,y)\mapsto(x+y,y)$ and use planar crossing. For a rough lower arc of height error $\eta$, the stricter margin and degree hypotheses in the two-arc notes give side at least $h_{\rm low}-\eta$. A generic pair of arcs need not satisfy those hypotheses.

### L12 · One family must sweep every interior observer — deduction from Hugelmeyer

For distinct $P,Q\in\Gamma$ call the directed chord eligible if both $R=P+J(Q-P)$ and $S=Q+J(Q-P)$ lie strictly inside. [Hugelmeyer's proof of Theorem 1, page 6](https://arxiv.org/pdf/2301.01340#page=6) supplies, for a hypothetical square-free curve, one continuous path of eligible chords between the two ends of the ordered-pair cylinder. This is the stage before he pushes the first two corners outside.

Fix any interior $O$ and lift the argument of $\gamma(t)-O$ to $\phi(t)$ with $\phi(t+1)=\phi(t)+2\pi$. For $P=\gamma(s)$ and $Q=\gamma(s+u)$, $0<u<1$, the difference $\phi(s+u)-\phi(s)$ runs continuously between the limiting values $0$ and $2\pi$. Indeed $\phi(t)-2\pi t$ is uniformly continuous and periodic. At $\pi$ the observer lies on the open segment $PQ$. The same path works for every interior observer.

**Corollary.** One interior point missed by every eligible chord forces an inscribed square. The angular argument alone gives no side estimate. Ruling out an end-to-end path in the eligible set also suffices, even if the union of chords covers the interior.

### L13 · Filled-square observer parity — proof draft

The proposed identity is $P_{\rm hull}=b\oplus W_{\rm edge}$. The count here selects squares containing the observer in their open interiors. Boundary contacts require a separate case. A missed interior observer would lie in a closed filled square of side at least $\sqrt{2}d_O$. This is independent of the angular argument in L12. See the [statement and hypotheses](../../lemmas/topology/L13-filled-square-parity.md) and [proof draft](../../experiments/square-peg/hull/Filled_Square_Draft.md).

## Following the same directed base

Here $u$ is the forward gap. See the [notation key](../../definitions/README.md) and [traversal study](../../experiments/square-peg/traversal/README.md). The two displacement and accumulation deductions are elementary. The remaining eight records are proof drafts.

| Record | Guaranteed behavior under the stated hypotheses |
|---|---|
| [L14](../../lemmas/topology/L14-complementary-winding.md) | Closing complementary boundary arcs along the base gives integer windings summing to one at each interior point off that base. |
| [L15](../../lemmas/topology/L15-ordered-recurrence.md) | On a strict sweep the winding tells which direction in time to look for a base passing through a given added corner. Iteration goes to an end. |
| [L16](../../lemmas/topology/L16-contact-winding.md) | At a noncollapsed boundary contact, the inward winding extends locally constantly over weak chords. |
| [L17](../../lemmas/geometry/L17-displacement.md) | A repeated added corner forces endpoint displacements related by a signed 45° rotation and a factor of $\sqrt2$. |
| [L18](../../lemmas/geometry/L18-contact-accumulation.md) | If the two contact types accumulate at the same noncollapsed base, that base completes to a square. On a compact square-free band they are quantitatively separated. |
| [L19](../../lemmas/topology/L19-exterior-separation.md) | The absence of a weak connected crossing is equivalent to a loop winding once with some added corner exterior at every stage. |
| [L20](../../lemmas/topology/L20-observer-exchange.md) | Any weak crossing intercepts two exchanging observers on a single base at one exchange time. |
| [L21](../../lemmas/topology/L21-connector-coverage.md) | On a connected family approaching both ends, any continuous assignment of shrinking connectors sweeps every interior point. |
| [L22](../../lemmas/topology/L22-coupled-winding.md) | The two base and two corner windings satisfy a common identity. A family approaching both ends forces at least one base index to vanish. |
| [L23](../../lemmas/topology/L23-two-observers.md) | Two simultaneous normalized readings recover the base. After identifying the ends, a loop of nonzero phase winding is equivalent to an actual end-to-end path. |

The [connector investigation](../../experiments/square-peg/traversal/Connector_criterion.md) and [depth-direction argument](../../experiments/square-peg/traversal/Depth_directions.md) are follow-up drafts outside the numbered records. See [C26–C27](../../counterexamples/README.md) for the fixed-shape and diameter counterexamples.

## Additional restricted results in the notes

- **Conformal diagonal tests.** Fix a forward time offset $0<\delta<1/2$ in the relevant conformal clock, complete the diagonal $A,C$ to $A,B,C,D$, and exclude simultaneous boundary contact of $B,D$. In the interior clock, keeping $D$ in the closed interior suffices for odd parity of ordered squares with $h>\delta$. In the exterior clock, keeping $B$ in the closed exterior with winding one about an interior point suffices. A pointed example defeats both tests while retaining an isolated square.
- **Central symmetry.** The fixed-axis draft gives odd parity for any compact isolated group of squares invariant under inversion about the interior symmetry center and containing every centered square. Arbitrary curves have no such assumed symmetry.
- **Spirals.** For $z(t)=t^{-1/2}e^{2\pi it}$ the two-branch draft gives at least $2(3N/50)^3$ different squares on $N/2\le t\le3.02N$ for positive multiples $N$ of 50. Different windows overlap. Separate two-arm drafts require explicit phase, opening, join and cap hypotheses. These results give no general classification of singularities.
- **Regular moving families.** A separate odd-parity draft treats a regular $C^2$ curve with an embedded periodic family of squares, cyclic shift symmetry of the family, nonzero vertex velocities and only simple zeros of $|M'|^2-|v'|^2$, where $v$ is the vector from center to first corner.

## Scope of the computations

| Check | What was established in the particular test |
|---|---|
| Nine fixed-clock continuations | Degree $-1$ in each of nine boxes, giving $H_{\max}\ge79/512$ under their specified future refinements. |
| Circumdisk bit | 500 matches on 20 regular polygons. Keeping nearest hits alone made 82 errors. There were 139 positive even coverage counts. |
| Chord exclusion | On the seven-sided example, no eligible chord reaches $[0.85,1.95]\times[0.05,1.15]$. The bounds still exclude it for a coordinate error of $0.0005$ under the enclosure hypotheses. At $0.001$ the bounds are inconclusive. |
| New filled-square draft | A separate check on the same 500 placements matched filled-square parity in all cases. The disk and filled-square parities differed 167 times. See the [paired data](../../experiments/square-peg/hull/hull_audit.csv). |

**Open step.** The [capped spiral](../../experiments/square-peg/traversal/L12_Notes.md) defeats universal omission by straight bases. We have no proof that every Jordan curve excludes the required strict sweep or has an isolated odd group. Either would suffice. No example here contradicts the square peg conjecture.
