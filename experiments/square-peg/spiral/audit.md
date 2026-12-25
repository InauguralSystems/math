## What transfers between the two experiments

**The limit lemma checks out.** For continuous curves converging uniformly to a one-to-one traversal, positive separation of any fixed pair in a sequence of exact squares keeps a positive physical side along a subsequence. Compactness then gives a square. In the image-only version a uniform positive side and Hausdorff convergence of compact images are enough. Both require a source for the lower bound.

The three statistics used in the discussion differ. The minimum of all six time gaps is at most ¼. The smaller of the two diagonal gaps is at most ½, as is their maximum. The inequalities between the three are immediate. For the reverse implication about *positivity along a subsequence*, any one positive lower bound yields a limiting nondegenerate square by the preceding argument. All six limiting gaps are then positive. This requires common-clock convergence to an injection. The actual numeric thresholds do not transfer.

A fixed empty size band and an odd finite count above it on every approximant suffice for existence in the limit. Even one square above a common positive threshold for infinitely many approximants suffices. An empty band only at sample times cannot transport parity through intervening deformations. For a fixed curve the set of inscribed side lengths, including zero, is compact. The only possible shrinkout is through zero.

**Residual checks.** Take the gap penalty with \(\mu>0,\ \delta>0\) on an injective traversal. Its zero set has the stated property. For collinear positions the energy numerator is the quadratic form \(M^TM\), with rows of M equal to \((1,-1,1,-1),(-1,1,0,0),(-1,0,0,1)\). On the mean-zero subspace the sum of six squared pair distances is four times the squared norm. The characteristic polynomial of \(M^TM/4\) on that subspace is

\[
 (X-1/4)(X^2-7X/4+1/4).
\]

The minimum is \((7-\sqrt{33})/8\). Local straight-line control requires a regular point and suitable uniform control of the nearby tangents, for instance a regular \(C^1\) arc. A gradient descent bound for E does not automatically apply to the normalized quotient. That quotient is undefined at collapse. A penalty positive at the solution spoils zero detection but its positivity alone does not force a change in minimizer. A constant penalty is an elementary counterexample. The reported Newton results require the actual objective, starts, stopping tests, Hessians and error bounds to audit. Small numerical gradients do not certify an exact stationary point.

**Radial control for the failed search.** Even the infinite cosine series in the supplied example is a continuous positive radial graph since the full deviation starting at \(k=0\) is bounded by \(0.15/(1-0.7)=0.5\). Smooth angular truncations converge uniformly and remain positive. In polar coordinates, \(y\,dx=\tfrac12d(xy)-\tfrac12r^2\,d\theta\). The sign matters here. With \(\lambda=y\,dx\), the exact difference is with the negative of \((x\,dy-y\,dx)/2\). Thus their running primitives converge uniformly on compact angle intervals, directly verifying Asano and Ike's criterion. Failure to find a square by descent here measures the solver's limitations.

## A failure in the noisy fjord construction

Assume a centered notch with \(c=1/2\), regular initial polygons, and the stated two-coordinate jitter bound for each of the four moving points. These assumptions exhibit one allowed realization. They do not identify the unspecified seeds. Write \(a=(1-w)/2\), L for a current edge length and θ for the opening of an original corner. With no noise, the two shortened edges adjacent to that corner point along the two original rays and have length ratio a.

**A deterministic collision.** At every step take the child next to this original corner on each of the two incident edges. Turn each such child toward the other ray by \(\alpha=\theta/(2n)\), preserving the child length \(aL\). This only moves that child's free endpoint. The displacement is \(2aL\sin(\alpha/2)<aL\alpha\).

| Base | a | θ | n | Upper bound on displacement / L |
|---|---:|---:|---:|---:|
| Regular pentagon | .375 | 108° | 59 | .005993 |
| Square | .35 | 90° | 46 | .005979 |

After n steps both shortened edges occupy the same segment, oppositely traversed. Their two far endpoints are distinct parameter values and remain coincident at all subsequent levels. If a previously formed intersection makes the recursion invalid, the simplicity guarantee has already failed. Otherwise continue by using the left normal of every directed edge.

With zero noise thereafter even the limiting image cannot be a Jordan curve. The two descendants are simple arcs by the triangle argument below. They run between the same endpoints on opposite sides of their common base, differ at their top vertices and also share the same interior mouth point at fraction a of the base. Distinct simple arcs between the same endpoints in a Jordan curve have disjoint interiors. The construction uses exact coordinates, since floating point at depth 46 near a nonzero original corner may lose the entire feature.

**A repair.** Keep both mouth points on the baseline. Allow their along-edge jitter and the full top-corner jitter up to .006 per local coordinate. Use over each unit edge the triangle

\[
 0\le y\le .9\min(x,1-x).
\]

Every descendant triangle uses the left normal and has relative height .45. Each shoulder triangle stays in the parent by similarity. For the other three triangles the nominal wall and cap tops and the three apices have minimum slack against the two upper supporting lines of at least .035. For example the left wall apex is \((a-.45h,h/2)\), and the cap apex is \((.5,h+.45w)\). Each apex coordinate changes by at most \(1.9(.006)\) from the endpoint formula, losing at most \(1.9^2(.006)<.035\) of slack. All heights remain nonnegative.

Adjacent child triangles meet only at their shared corner. Each occupies an angle \(\arctan(.9)\) there, and the angle between the incident rays is bounded below by

\[
 \pi/2-\arctan(.012/.274)-\arctan(.012/.238)>2\arctan(.9).
\]

The left shoulder and wall lie in \(x\le a+.006\), their right counterparts in \(x\ge1-a-.006\). The cap lies above both shoulders because \(h-.006>.45(a+.006)\). The original triangles lie in the sectors from the polygon center to the corresponding edges, touching other sectors only at shared endpoints. All child lengths are below \(.39L\). Shrinking nested triangles and sibling separation now prove injectivity in the equal-fifths clock, with only shared endpoint representations identified. In particular an outer endpoint belongs only to successive endpoint children.

**Running primitive after the repair.** Write \(S_n\) for the sum of squared edge lengths at level n. The estimate \(S_{n+1}\le5(.39)^2 S_n\) is uniform. For one completed edge the change in the integral of \(y\,dx\) costs at most a constant times \(L^2\). Subtract the initial y before integrating, since the endpoints agree and both paths have length bounded by a constant times L. On one unfinished edge the constant part contributes at most an additional constant times L. Therefore consecutive primitives differ uniformly on one lap by at most

\[
 C\big((5(.39)^2)^n+.39^n\big).
\]

This is summable, and any fixed compact interval covers only finitely many laps. The polygonal maps converge uniformly by the same shrinking bound. Smooth each simple polygon by sufficiently narrow periodic convolution, with uniform and first derivative integral errors as small as desired. At each corner the incident directed segments share a strictly increasing projection, preserved locally by this smoothing. Compact separation handles the remaining pairs, so the smoothed curve is an embedding. For each fixed polygon uniform convergence and derivative convergence in integral norm give convergence of its primitive. Choose the smoothing error on one lap below \(2^{-n}\). This supplies the smooth approximations required by Definition 1.1.

**Additional route if simplicity is proved independently.** Even with both mouth coordinates free, the child ratio bound .39 still holds for the centered model. Equal time per child gives a Hölder traversal of exponent \(\log(1/.39)/\log 5>1/2\). Indeed a subinterval no longer than a level-n cell meets at most two cell interiors, each with image diameter \(O(.39^n)\) by summing descendant displacements. This implies finite p-variation for some \(p<2\), so Li and Pan's result applies whenever the limiting traversal is an embedding. The unperturbed perimeter and squared-length multipliers in the original proposal are exact only for the corresponding noiseless centered construction. A partial notch traversal need not have area bounded by the area of the completed notch. The estimates here require neither equality.

## Why the counts need a separate audit

If Q begins as a literal square, at depth zero it has infinitely many inscribed squares. In the box \([-1,1]^2\), rotate \((1,t)\) successively by quarter turns for any \(0<t<1\). Each choice produces a distinct inscribed square. If the five-sided base is regular, its finite square count must be a multiple of five by rotation through 72 degrees. A nondegenerate square cannot be fixed by a rotation of order five. The reported three and three therefore call for the actual starting coordinates or a stated convention, such as perturbed bases. The draft counterexamples above use regular bases for their own purposes.

The affine two-edge solve is valid when its matrix is nonsingular. Singular systems can represent an entire family. Endpoint solutions must also be deduplicated across incident edges and cyclic vertex choices. Residuals near machine precision check candidates but do not certify completeness. No original seeds, base coordinates or full solver were available for a replay of the supplied fjord totals.

