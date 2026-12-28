# A314 · Choosing the side at an isolated degenerate square

Status: Proof draft

## 1. The local result

Suppose an isolated positive square of a rescaled limit has
four regular corners, rank three and a kernel motion $v$ moving
all four. The setup and notation are those of
[A312](limitdegree.md). Assume the original coiled patch is
square-free, so the local degree is zero. Prescribe **any** split
into retained and new parameters with at least one new corner.
Here a new corner has a whole parameter neighborhood free to
move, for example when the limiting cuts miss the four parameters.

There is a side for each new arc and a detour on that side
excluding **all** squares in a fixed smaller configuration
neighborhood. The detours can be made $C^1$ small on the rescaled
model. Each passes beyond the disk of any omitted coil near
that corner. No ratio between the coil sizes and no estimate of
their lap counts is needed. The size of the detour is chosen
against the perturbations at **all** corners. This is a local
existence assertion. It does not certify a particular semicircle
of a prescribed radius.

## 2. Which side?

Orient the unit cokernel vector $n$ by the positive reduced
function $h(u,0)$ of A312 §3. Thus $n_j$ is a nonzero normal
at each incident arc. On each free interval translate the model
by
$$
              d\,\chi_j(t_j)\frac{n_j}{|n_j|} ,
$$
where $\chi_j$ is a fixed smooth cutoff equal to one on a smaller
neighborhood and zero near the ends. In rescaled units let $e$
bound both the uniform positional errors from the limiting arcs
and the radii of all participating coil disks. These errors include
the model itself and all retained insertions. Take $d\to0$
with $e=o(d)$, for instance the square root of a positive upper
bound tending to zero. In original lengths multiply by the
rescaling radius. The detour bends back to the unmodified model
and has bounded length in rescaled units.

Here is the disk clearance in a smaller core. Take coordinates
at each corner with positive normal $n_j/|n_j|$. The model is a
graph there of slope at most $1/4$ eventually. At the abscissa of
an omitted center the translated graph is higher by $d$. Within
horizontal distance $2e$ it is higher than the center by at least
$d-e/2$. The coil is inside its $1.01\mu_i$ disk. Fix the core
strictly inside the plateau so all its disks are covered by this
comparison. Enlarging $e$ to bound the scaled $1.01\mu_i$ causes
no change. The perturbed model remains a graph in the whole chart
by smallness of the $C^1$ perturbation. The four charts are disjoint.

## 3. A uniform exclusion

Write $z$ for the four-vector of translations divided by $d$
on the plateaus, zero at retained positions. A putative square
there satisfies
$$
               F_G(t)+d Qz+O(e)=0,\qquad
               \langle n,z\rangle=\sum_{j\ {\rm new}}|n_j|>0.
$$
This formula involves only positions at the retained points.
It would be incorrect to use $C^1$ convergence of the coiled arcs.
Use the coordinates of A312 on the **limit**. Then $|y|\le
d|z|+O(e)$. On a sufficiently small fixed box,
$$
 h(u,y)\ge h(u,0)-\eta|y|\ge-\eta|y|,
$$
where $\eta$ can be made as small as desired by $Dh(0,0)=0$.
Choose $\eta |z|<\langle n,z\rangle/2$. The last equation of a
square would give
$$
 0=h(u,y)+d\langle n,z\rangle+O(e)>0
$$
for all late stages. This also covers the central value $u=0$.
Outside the box and inside a compact isolating neighborhood
the limiting residual has a positive minimum in norm, so the
small transitions introduce no roots there either.

In fact it suffices to move one available corner with $n_j\ne0$.
A specified common field at several free corners works whenever
its pairing with $n$ is positive at the square. For a finite
collection of isolated squares these are simultaneous strict
linear inequalities on one normal displacement per distinct
free parameter. Feasibility, for instance when the involved
free parameter sets are disjoint, gives one set of cutoffs for
all of them. At a shared parameter use exactly one displacement.
The argument is unchanged by a permutation of the labeled chart
provided the normal is oriented using the reduced function again.

## 4. When this gives actual tails

Here is one replacement for square exclusion on every limit in
[L340](slidingcuts.md). Keep its remaining hypotheses including
subsequential $C^1$ convergence away from zero and simple limits.
Assume

1. no limiting pair of arms has a positive square **through zero**,
2. along some scales $r_k\to0$ with limit $G$, choose two positive
   cut parameters $c_1,c_2$ in rescaled outward arclength. Every
   positive square of $G$ with at least one parameter on or above
   its arm's cut and one on or below its cut is isolated, misses
   the cuts themselves, and satisfies the rank and motion conditions
   of §1,
3. the finite system of side inequalities in §3 on their free
   parameters is feasible. Free means below that arm's cut.

Then there are turn-calm tails. In particular the side condition
is automatic for just one such geometric square. If there are
only isolated regular rank-three squares with full motion and
no shared corner parameters on this limit, choose cuts missing
their projections. Isolated squares are countable, so there is
no need to first count all of them.

**Compactness of the mixed list.** The largest parameter of
a mixed limiting square is bounded below by the smaller cut.
It is bounded above as well. Otherwise divide each configuration
by its largest parameter and pass to a further rescaled limit.
One point would be at zero, another at parameter magnitude one,
giving the forbidden square through zero. To justify this use
of two limits, for a configuration on $G$ with maximum parameter
$M_j\to\infty$, approximate $G$ on $[-M_j,M_j]$ along the
defining sequence with error below $1/j$, taking $r_{k(j)}M_j<1/j$.
Use the hypotheses at the new scales $r_{k(j)}M_j$. The same
argument bounds the minimum parameter magnitude away from zero
by ordinary compactness on the resulting bounded interval.
Collapse to a single point would be at a cut. Nearby the model
limit is a regular graph in a narrow cone, which excludes
perpendicular sides. Thus the positive mixed list is compact and
finite by isolation.

**Place the cuts.** Use the strip selection in A311 §2 at
$c_\nu r_k+o(r_k)$ on each arm. For any fixed small
$\delta>0$, in $[(c_\nu-\delta)r_k,c_\nu r_k]$ each strip
that meets the interval has its whole slot inside the same
interval enlarged by $o(r_k)$ at both ends. The covered fraction
is at most $(L-b)/(2b)+o(1)<1$. Let $\delta$ decrease slowly to
zero. Moving a surviving parameter to its inner slot end costs
$o(r_k)$. Restore the model to zero from these cuts and perform
the finitely many detours of §3 in fixed compact free parameter
intervals away from zero and the cuts. The total new length is
$O(r_k)$.

**Check the joins and the other scales.** A mixed collision
or square on arbitrarily late replacements has all parameters
tending to zero by original simplicity and square exclusion.
Its largest parameter is at least a fixed multiple of $r_k$.
If the ratio to $r_k$ diverges, normalize by that parameter
as above. The free point goes to zero, which rules out a collision
by simplicity and a square by condition 1. Otherwise pass to $G$.
A mixed collision or collapse would be at one cut by simplicity.
The cut neighborhoods are unchanged by the detours. The projection
argument of A311 §§3–4 gives simplicity there and $|B|=O(r_k^2)$
on every passing collapsing square. Away from the cuts the new
model portions remain simple by graph control on the compact
supports, separation of distinct parameters and simplicity of
the unchanged model near zero. Positive mixed limiting squares
have all been excluded in §3. On the new portion alone every
primitive increment is $O(r_k^2)$ by its length and position.
This proves the assertion without requiring square exclusion
on the changed model itself.

A family crossing a cut, or a limiting square through zero,
cannot be disposed of by this finite list argument. In particular
a cutoff vanishing at a parameter of a limiting square has no
strict sign margin there.
