# Matching any smooth approximations by nearby area charts

Status: Proof draft

## 1. Consequences for square actions

Let $\gamma$ be a positive Jordan traversal with trace of area
zero enclosing area $A$. For **any** positive traversals of smooth
regular Jordan curves or simple polygons converging uniformly to
$\gamma$, let $A_j$ be their enclosed areas. On all sufficiently
late curves there are squares $P,Q,R,S$ in positive geometric
order with
$$
        A_j-\delta_j(P,Q)-\delta_j(R,S)\longrightarrow\lambda ,
                                                                    \tag{1}
$$
where $\delta_j$ is the integral of $\det(z,dz)/2$ along the
forward arc and $\lambda$ is the **same** number for every such
sequence. In particular
$$
   \min\{A^2/(8m^2), A/2\}
       \le \lambda \le \min_s ( B(s)+s^2/2 ) < A                \tag{2}
$$
for the least hull width $m$, by [L307](sideextension.md).
This is a real lift with the indicated labeling. In contrast to
a residue alone, it counts whole forward arcs. As in
[L209](squarephase.md), a sequence of small squares with large
primitive oscillation can still carry such an action.

For the smooth sequences after area normalization, the L298
lifetimes converge uniformly to the same $B$, independently
of the approximations and limiting area chart. This also makes
the convex formula [L306](sideconvex.md) independent of its
particular charts. The normalization here and below is the
one in [L298](chordtime.md), with lengths scaled by
$\sqrt{\pi/A}$ and actions by $\pi/A$ when necessary.

The additional geometric ingredient is the following elementary
matching assertion. No control of the derivatives or lengths of
the approximating traversals is needed.

## 2. A smooth curve close to the circle

Suppose smooth regular embedded circles $C_j$ of area $\pi$
have positive traversals tending uniformly to $e^{iv}$ for
$v\in\mathbb R/2\pi\mathbb Z$. We require only continuous
homeomorphic traversals of the smooth images. There are smooth
Hamiltonian plane maps $f_j$ with
$$
       f_j(S^1)=C_j,\qquad \|f_j-\mathrm{id}\|_\infty\to0,       \tag{3}
$$
supported in one compact set for all late $j$. The clocks of
the given traversals need not be induced by $f_j$.

Work in a collar in angle $\theta$ and area coordinate
$y=(|z|^2-1)/2$. Fix a small $b>0$ and a division into $n\ge4$
equal sectors with angles $\theta_i=2\pi i/n$. We construct a
map supported in $|y|<b$ moving points by at most $C(b+1/n)$
for all sufficiently late $j$, with an absolute $C$. Then use
a diagonal choice as $b\downarrow0$, $n\to\infty$.

Choose $\epsilon_j\downarrow0$ with the traversal in $|y|<
\epsilon_j$ and its angle within $\epsilon_j$ of $v$ throughout.
In the collar $-b\le y\le b$ take disjoint smooth arcs $T_i$
from $(\theta_i,-b)$ to $(\theta_i,b)$, with
$|\theta-\theta_i|<5\epsilon_j$, agreeing with the vertical
lines near their ends. Each is to meet $C_j$ **once and
transversely**.

Here are details of existence. On the two sides of $\theta_i$
choose vertical lines at angular distances between $3\epsilon_j$
and $4\epsilon_j$ transverse to $C_j$, by regular values. With
top and bottom at $y=\pm b/2$ they give a rectangle. All its
left-side crossings occur in the clock interval
$(\theta_i-5\epsilon_j,\theta_i-2\epsilon_j)$, and the right-side
ones in the corresponding positive interval. There is a single
proper arc joining the sides, namely the one through clock
$\theta_i$ inside the rectangle. Indeed any such passage must
run through that clock, as the other way round would pass
through a clock outside the rectangle. All other arcs return
to the same side, and there are finitely many by transversality.
They cut off pockets along the lateral sides. Thus the faces
adjacent to the spanning arc reach respectively the top and
bottom edges, as in [L302 §4](exteriorchord.md). Cross that arc
on a short smooth transverse segment, extending on either side
by a simple smooth path in the corresponding face to the
midline endpoint $(\theta_i,\pm b/2)$. These paths may be taken
vertical near their endpoints by using the empty end strips.
Extend vertically to $y=\pm b$. This constructs $T_i$.

## 3. Exact areas and small displacement

The arcs partition the collar into disks. Each disk is divided
in two by one subarc of $C_j$, since $C_j$ crosses each cut
once in the indicated cyclic order. Write $a_i^-,a_i^+$ for
the areas in sector $i$ below and above that subarc. We have
$$
       \sum_i a_i^-=\sum_i a_i^+=2\pi b,\qquad
                      a_i^\pm\to 2\pi b/n .
$$
The sums use the common area $\pi$. For convergence, outside the
strips around the vertical cuts and the band $|y|\le\epsilon_j$
the sectors and sides are already the standard ones. The total
area of those strips tends to zero for fixed $b,n$.

On the model side keep the circle $y=0$ but bend the cuts.
Choose smooth bumps $\beta_\pm$ compactly supported in the two
open halves of $[-b,b]$, each with integral one. The new cuts are
$$
         \theta=\theta_i+c_i^-\beta_-(y)+c_i^+\beta_+(y),
 \qquad c_0^\pm=0,\qquad
         c_{i+1}^\pm-c_i^\pm=a_i^\pm-2\pi b/n .
$$
These close cyclically by the area sums. The coefficients tend
to zero, so for large $j$ there is no crossing and each half
sector has precisely the corresponding target area, by integration
of the angular difference. In particular the cuts are unchanged
near both boundary circles and near $y=0$.

There is an orientation-preserving smooth diffeomorphism $g$
matching these two graphs of arcs, equal to the identity near
$y=\pm b$ and outside the collar. Use the transverse crossing
boxes, edge strips and extension over disk faces of L302 §4.
Both graphs coincide on the end collars so the matching there
can be the identity. We detail the relative area correction
to ensure that its support stays within the collar.

Take a primitive $\xi$ of $g^*\omega-\omega$ vanishing near the
two ends, with $\omega=dy\wedge d\theta$. For instance, for
density $k(y,\theta)$ integrate from $-b$ to $y$ and multiply
by $d\theta$. At the upper end the resulting one-form on the
circle has integral zero since the total areas agree. Subtract
the differential of its angular primitive times a cutoff rising
from zero to one. The periods of $\xi$ on the model graph
including the boundary circles vanish. The face cycles have
zero integral by the area equalities, and together with one
boundary circle they generate all cycles. Integrate $\xi$ on
the graph, obtaining a function constant near each end. Extend
smoothly with these same constants on the end collars. Locally
at an interior crossing use straightened coordinates and add
the two edge functions minus their common value at the crossing,
then patch by partition of unity. Subtract the differential
of this extension from $\xi$.

The resulting Moser fields for
$\omega+\lambda'(g^*\omega-\omega)$, $0\le\lambda'\le1$, are
tangent to the graph edges and vanish near the ends. Precompose
$g$ with their time-one map as in L302 §3. This gives an
area-preserving diffeomorphism of the plane supported in the
collar and carrying each model cell to the corresponding
target cell. It is Hamiltonian by the plane argument there.
Each point and its image lie between the same successive sector
angles up to errors tending to zero, with $|y|\le b$ for moved
points. This proves the displacement estimate and (3).

## 4. Comparing the smooth models

By winding stability off the null limiting trace and dominated
convergence, $A_j\to A$. Normalize all curves separately to
area $\pi$. Take the limiting area chart $\phi$ and a sequence
of smooth charts $\phi_j\to\phi$ from L298. Their inverses
converge uniformly as well. Reparametrize once using the limiting
chart so that $\phi^{-1}\gamma$ traverses the unit circle at the
standard speed. For smooth approximants $\Gamma_j$ the curves
$$
                          C_j=\phi_j^{-1}\Gamma_j
$$
now satisfy §2. By (3) we can replace $\phi_j$ by $\phi_j f_j$,
still supported in one compact set and converging uniformly to
$\phi$, with exactly the prescribed smooth images.

The smooth object of each image is independent of this choice
by [L302 §3](exteriorchord.md), including the agreement between
compact cutoffs and separate kernel actions. Apply the one-plane
kernel estimate of L298 §3 to the two sequences of charts. The
two sequences of displacement objects have pairwise distances
tending to zero at equal indices. Hence the lifetime functions
have the same uniform limit by restriction, and the extension
levels have the same limit by L307 §2. This compares any two
sequences by using the one fixed $\phi$ and also proves
independence from the chart. Now L307 §4 supplies (1)–(2) on
the smooth inputs after undoing the area normalization. The
choice of a positive traversal does not change the forward arcs.

## 5. Polygons and the forward integrals

At a fixed polygon use the smoothings of [L209 §5](squarephase.md)
with uniform convergence of traversal and primitive on the
polygon clock. For limits with distinct vertices the forward
integrals converge as real numbers. Indeed the two clocks of
each arc stay separated, so one can choose the forward lifts
continuously near the limiting pair. If the squares collapse,
the four clocks tend to one clock along a subsequence by
injectivity. Each forward integral then tends to zero or the
full area after passing to a further subsequence, by uniform
primitive convergence. The expression in (1) thus approaches
an integer multiple of the area in this case.

Work in the common area normalization. If polygonal choices
could not approach the limiting value, some subsequence would
miss an open interval about that value. Take a smaller closed
interval about it strictly inside $(0,\pi)$. At each fixed
polygon all sufficiently fine normalized smoothings miss that
closed interval, by the two alternatives just proved. Choose
one per polygon with traversal error tending to zero. This
contradicts the smooth result and proves (1) for arbitrary
mixtures of the two types of input.

In particular the chosen real value occurs **exactly** on a
fixed polygon, by taking a constant sequence and compactness
away from collapse as above. This last observation does not
control the size of the selected squares along varying polygons.

## 6. Replaying the real values

Run [directed.py](../directed.py) in the lab, for example

```sh
python3 -B directed.py examples/squarephase.json
echo '{"xy":[[0,0],[4,0],[4,1],[0,1]]}' | python3 -B directed.py -
```

The tool takes the exact component samples from
[squarephase.py](../squarephase.py). It returns both real actions,
starting the geometric labeling at two successive vertices. Starting
two vertices later only exchanges the two forward integrals in
the sum. Each action is constant throughout a connected labeled
family. Indeed it is continuous as a real function on distinct
vertices even as an arc passes the clock origin, and constant
modulo area by [L209 §7](squarephase.md). A sample side length
need not be constant on a family.

Let $k$ count the full positive laps taken by concatenating the
four forward arcs in geometric order. The two actions sum to
$(2-k)A$. The tool checks this and also computes both sums
independently from the four arc areas after closing each with
its chord. It normalizes clockwise inputs to positive boundary
orientation. Minimum width squared is computed exactly from the
convex hull edge normals. Between successive changes of support
vertices the projection width is a positive sinusoid, so its
minimum is at an endpoint.

The list `l307_candidates` retains the distinct actions between
the numerical lower bound of (2) inclusive and $A$ exclusive.
The list `candidates` uses the sharper [L309 (7)](sideratio.md).
It tests $(A-c)^2\le 2m^2c$ for $0<c<A$ with exact rationals.
For the $4$ by $1$ box the readings are $1/2$ and $7/2$, so the
bound $2$ leaves only $7/2$. On the $7/4$ by $1$ box only the sharper test
excludes $1/2$. In a run over all twenty archived polygons,
the improved test reduced the sum of the list lengths from
447 to 278 over 396 component orbits. Eleven lists shrank.
The new lengths ranged from two to thirty-six, so there is
still no unique candidate in any archived case. The [tests](../test_directed.py) include the three possible
lap counts and an independent check of scaling on a rotated triangle.
