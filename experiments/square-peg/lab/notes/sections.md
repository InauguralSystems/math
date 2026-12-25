# A29 · Summing height jumps in the order of the observer

Status: Proof draft

[The signed test in A27](cancellation.md) assumes finite height variation on almost every individual line. For a Jordan curve one can instead count the height jumps that pass a given observer, adding their signs **before** integrating the height. Only finitely many jumps reach each observer off the trace. This gives a local obstruction in every direction at the same point, without any finite variation assumption.

## 1. The section test

Let $P$ be a compact Jordan arc in an oriented orthonormal frame, with coordinates $X,Y$. Fix a vertical line $x=s$ and times $u<v$ when $X=s$. A right gap $(a,b)$ is a component of $\{t\in(u,v): X(t)>s\}$. Its endpoints have abscissa $s$. Define at height $y$, off the trace,
$$
 F_+(s,y;u,v)=
 \sum_{(a,b)\text{ right gap}}\!
 \left(\mathbf 1_{Y(b)>y}-\mathbf 1_{Y(a)>y}\right).
$$
Define $F_-$ by the same formula for left gaps, and set the two sums to zero on the trace. Each nonzero term spans the observer's height, so its endpoints are separated by at least twice the distance of $(s,y)$ to the arc. Only finitely many can do so by uniform continuity. The functions of $y$ are measurable since the gaps are countable.

**Local hypothesis.** There is a nonnegative integrable function $G$ of $s$ such that for almost every $s$, for **all** choices $u,v$ and either side, whenever $F_\pm(s,\cdot;u,v)$ is absolutely integrable in height, we have
$$
 \left|\int_{\mathbb R} F_\pm(s,y;u,v)\,dy\right|\le G(s). \tag{1}
$$
The exceptional set of levels must be common to all choices. There is no condition on nonintegrable sections. The hypothesis refers to time-ordered visits and which side the intervening paths use. It requires neither smoothness nor an integral along the path.

**Conclusion.** Suppose every point of a Jordan curve is interior, relative to the curve, to a compact subarc satisfying the local hypothesis in some frame. Then the curve inscribes a square. When the trace has area zero the curve is Liouville regular and hence inscribes rectangles of every similarity class. When the trace has positive area, all these rectangles follow directly by intersecting translated copies of the trace as in [A28 §4](depth.md).

Consequently a square-free curve would have a single point $p_*$ such that in **every** compact subarc neighborhood and **every** frame, the signed section integrals in (1) have no integrable majorant. This includes arbitrarily small intervals of levels about the projection of $p_*$.

## 2. Winding on a vertical section

Suppose the trace has area zero. Take any subarc $C$ of $P$ with both endpoints on $x=c$ and let $n_C$ be the winding of its straight closure as in A28. Fix $s>c$. When $C$ meets $x=s$ take its first and last visits $u,v$. At an observer $(s,y)$ off the trace,
$$
 n_C(s,y)=F_+(s,y;u,v). \tag{2}
$$
If there are fewer than two visits the right side means zero. For $s<c$ the formula is $-F_-(s,y;u,v)$.

To see (2), use a horizontal ray to the right from the observer. The part of the closed path with $x\le s$ misses the ray, including the return chord. For each right gap with both endpoints above or both below the observer, replace that excursion by its vertical chord. The straight homotopy avoids the observer, since the interior stays strictly to the right until the final time and the chord misses the observer. These replacements are simultaneous and continuous, since the diameters of all but finitely many excursions are arbitrarily small. For each remaining gap replace the path by two segments through $(s+1,y)$, using the same half-plane homotopy. The two segments together cross the ray once, positively for an upward jump and negatively for a downward jump. This gives the formula by the degree of the direction map, or one can move the intermediate vertex a little vertically to keep crossings away from vertices. Reflection gives the left formula.

Now use the formula only on returns with $n_C\in L^1(\mathbb R^2)$. Almost all of their sections are integrable by Fubini, and almost every section of the original trace is null. Hence (1) gives
$$
 |A(C)|=\left|\int n_C\right|\le \int_{X(C)}G(s)\,ds. \tag{3}
$$
This tends to zero as the diameter tends to zero. If Liouville regularity failed, the argument of A28 §§3–4 would give one point $p_*$ in whose every neighborhood there are arbitrarily small integrable returns of area magnitude bounded away from zero, in every direction. The same point works across frames because A28 splits one shrinking sequence of arcs in any chosen direction, with uniform loss. Take the local frame at $p_*$ and use (3) to get a contradiction. Only levels arbitrarily near $X(p_*)$ enter (3) for returns in shrinking neighborhoods. This proves the local assertion.

For comparison, if $V(s)$ of A26 is finite, the sum over all gaps of the absolute endpoint height differences is finite. At a level with a null trace section, termwise integration in the definition of $F_\pm$ is then legitimate. Its integral is the corresponding signed sum of [A27](cancellation.md). This recovers that bound when both apply.

## 3. A sufficient condition using observers off the trace

Let $W_P(z)$ be the oscillation in turns of a continuous argument of $P(t)-z$ on the entire parameter interval, for $z$ off $P$. Set it to zero on $P$. This is measurable by local continuity off the compact arc. At every observer off $P$,
$$
 |F_\pm(s,y;u,v)|\le W_P(s,y)+1 .
$$
Indeed the right-ray count on the subarc between the two visits differs from the argument change by the difference of two endpoint arguments on one branch, less than a turn. The same applies to the left ray. This argument for an open path uses exactly the replacements in §2, since the two endpoints miss the observer and the open ray. Both section counts vanish outside the bounding rectangle of $P$. Thus local integrability of $W_P$ on the plane implies (1) by integrating $W_P+1$ over the height range in that rectangle.

This sufficient condition does not depend on the frame. It also implies (3) directly by bounding the extra angle of the closing chord by half a turn. The signed test (1) permits cancellation between different heights.

## 4. Infinite height variation at almost every interior level

Here are details showing that the observation in §3 can work even with $V(s)=\infty$ at almost every level in a projection interval. Use the disk construction in the [appendix of A25](signed.md), with the following choices at stage $n$.

* Choose the radius cap small enough that the sum of areas of the disks enlarged concentrically by $2^n$ is below $2^{-n}$. This is possible by the sum-of-squared-radii estimate in that appendix, since the preceding polygon has finite length.
* Keep the disks and the projection coverage from that argument. Around the abscissa of the outgoing endpoint of each disk of radius $R$, exclude an interval of radius $10\chi R$, taking $\chi$ small enough that the total excluded length at this stage is below $2^{-n}$. Use $\chi<(1-\kappa)/16$ as in A25. Take enough tracks that $NR\sqrt{1-\kappa}>n$, in addition to the requirements there.
* Choose the angles and radii generically to avoid horizontal edges. This dispenses with the last perturbation of each polygon in the appendix. In fact the two original radial directions are already nonhorizontal. Choose the two rays bounding the missing sector nonhorizontal, choose interior subdivision angles avoiding equal endpoint heights on any edge, and choose the last track radius avoiding a horizontal exit segment. These are finite exclusions within strict choices. The gaps in the angular partition can be made arbitrarily small.
* Keep the total subsequent position change below $\chi R$ for every disk as in A25. Also require the limiting trace to have area zero. After each stage choose a neighborhood of its polygon with area below $2^{-n}$ and impose the corresponding additional upper bound on the sum of subsequent uniform errors. All these requirements are compatible with the geometric tail choices of A25.

At almost every interior level $s$ of the horizontal projection $[0,1]$, only finitely many stages exclude $s$ by summability of the lengths. At every sufficiently late stage some disk has horizontal center distance to $s$ at most $\kappa R$, by the coverage property. On its reference circle take the two arcs where the abscissa is within $4\chi R$ of $s$. Both are away from the omitted sector, since that sector is within $\chi R$ of the outgoing endpoint. One is above the center and the other below. Each has absolute height relative to the center at least $R\sqrt{1-(\kappa+4\chi)^2}$. On the corresponding parameter portions of each track the limiting path differs from the reference circle by at most $3\chi R$. It therefore hits the line on both portions with height difference at least $R\sqrt{1-\kappa}$. Indeed $1-(\kappa+4\chi)^2\ge 3(1-\kappa)/4$ and $6\chi\le 3(1-\kappa)/8$. The $N$ pairs of visits on distinct tracks have disjoint time interiors. Thus $V(s)>n$ at arbitrarily late stages.

To bound winding, fix an observer outside the limiting passage, avoiding the countably many intermediate polygons, which together form a null set. Compare the argument changes from the start to a variable time on two consecutive polygons.

Inside any one replacement disk the argument change in turns on any prefix is bounded by an absolute constant. To see this, pair the first and second complete tracks, then the third and fourth, and so forth. Closing each pair and its intermediate radial segment by the other short radial side gives a simple polygonal loop. The loops bound disjoint annular sectors between consecutive homothetic tracks, by the strictly increasing polar angle of the base track. Their winding sum has absolute value at most one. The closing radial sides cancel against the radial joins between these pairs up to one straight segment, because all these segments are on a single ray. More explicitly, the pair paths together with the joins concatenate to the sum of the loops plus the straight traversal between the starting and final radii on that ray. The observer can be taken off all these auxiliary segments. There is at most one unpaired complete track, one incomplete one, the entry portion and a bounded number of straight pieces. Any portion of a single track lies on a convex polygon boundary and has argument change at most one turn in absolute value. This follows by monotonicity for an interior observer and half-plane separation for an exterior one. These estimates give, for example, a bound of 12 turns.

At stage $n$, completed replacements outside disks containing the observer do not change the argument increment, by homotopy in the disk. At most one original disk contains the observer and at most one further replacement is unfinished. Thus the change of a prefix increment is bounded by 30 turns. Outside the union $U_n$ of the enlarged disks, only an unfinished replacement can contribute, and both the old and new partial paths there subtend angles in an interval of width at most $2\arcsin(2^{-n})$ radians. Hence the change of the prefix increment is bounded everywhere under consideration by
$$
 30\,\mathbf 1_{U_n}(z)+2^{1-n}
$$
in turns. The sum is integrable on bounded sets. The initial two-edge polygon has bounded prefix increments. Uniform convergence to the limiting arc implies convergence of the argument increments at each fixed observer off that arc and off the excluded null sets, by lifting the uniformly small angular differences. Taking twice the bound for the absolute prefix increments gives local integrability of $W_P$ as claimed.

## Scope

The example concerns the two hypotheses in one fixed frame. The general argument has no bound on the signed section integrals of arbitrary square-free traces. The pointwise counting formula makes no assumption that a winding function is integrable on every subarc.

[Exact section integrals on polygonal returns](../SECTIONS.md)
