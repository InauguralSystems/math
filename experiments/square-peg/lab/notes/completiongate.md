# A barrier formed by missing fourth corners on each side

Status: Proof draft

**Later proof of the barrier.** [A300](triplegate.md) combines the
[interior degree](orders.md) with the [exterior comparison](outside.md).
For any square-free Jordan curve this gives the barrier on each side
with a connected family of triples. It also treats arbitrary small
opposite-arm crosscuts at a lone tip. The separate two-crossing test
below keeps its original hypotheses.

## 1. Moving just one corner

Write $T$ for the possible missing corners of **nondegenerate**
squares with three vertices on $\Gamma$. Equivalently,
$$
    T=\{X+Z-Y:X,Y,Z\in\Gamma,\ Z-Y=i(Y-X),\ X\ne Y\}.
$$
No traversal order is imposed. Its union with $\Gamma$ is compact
by allowing constant triples. If $\Gamma$ is square-free the two
sets are disjoint.

**Two crossings.** Suppose $\Gamma$ is a square-free Jordan curve
with a nonempty smooth regular open arc $U$. Fix two different
points $a,b$ on $U$. Let $\Lambda_j$ be smooth regular Jordan
curves of the same enclosed area as $\Gamma$, meeting $\Gamma$
only at $a,b$, transversely there. Suppose the areas of the
symmetric differences of the enclosed domains tend to zero. Then
$$
                       \Lambda_j\cap T\ne\varnothing             \tag{1}
$$
for all sufficiently large $j$.

The other three corners are on the **original** trace. The curves
$\Lambda_j$ need no derivative bound or prescribed timing.

**On each side.** Under the same square exclusion and smooth arc
hypothesis there is a compact connected subset of $T\cup\Gamma$
meeting $\Gamma$ and reaching a positive distance from it, lying in
the closure of the bounded domain. There is another such set on
the exterior side. In each case the points off $\Gamma$ are genuine
missing corners. The sets can be taken in arbitrarily thin collars.
The assertion concerns the union of completed points. It does not
supply a continuous choice of the triples. Section 8 proves this
barrier statement with just one open continuous graph patch.

The strategy is to use a small-area Hamiltonian deformation of
one factor of the product in [L209](squarephase.md). A pointwise
small displacement estimate on the whole deformation will not be
needed. We only need to estimate its effect on the lifted coordinates
at the two crossings.

## 2. A model for two smooth curves

Normalize the common area to $\pi$. Let $C,D$ be smooth simple closed
curves enclosing that area and crossing transversely just twice.
Write $L$ for the area inside $D$ and outside $C$, equal to the
area inside $C$ and outside $D$. They are the image of two unit
circles
$$
                        C_0,\quad C_0+d
$$
by one smooth area-preserving diffeomorphism $h$ of the plane,
where $d$ is a real number in $(0,2)$. In fact the analogous
crescent area for the unit circles is continuous strictly increasing
from zero to $\pi$ as the distance runs from zero to two. This
follows by integrating the overlap lengths of horizontal sections.
In particular $d\to0$ as $L\to0$.

Here are details of the simultaneous change of coordinates. There
is an orientation-preserving smooth diffeomorphism $g$ of compact
support carrying the ordered circles to the ordered pair. Use the
crossing whose ordered positive tangent vectors give positive
orientation on each drawing as corresponding vertices, and likewise
for the other crossing. Straighten the two curves simultaneously
at each vertex by local defining functions. Extend the matching
over thin strips along the four remaining edges with their prescribed
sides. The three bounded faces are disks, with corresponding boundary
orders since the same two inside labels specify each face. After
rounding the strip boundaries, extend over the disks by smooth
Schönflies and extension of an orientation-preserving circle map
over a disk, retaining a smaller collar. On the remaining annulus
interpolate to the identity on a large circle. These collar
extensions use the elementary isotopy of an increasing circle lift
to the identity by linear interpolation.

To correct area, take $\omega$ to be the area form and choose a
compactly supported primitive $\alpha$ of $g^*\omega-\omega$. For
example, $g^*\lambda-\lambda$ works for a primitive $\lambda$ of
$\omega$. Every face integral of the difference on a bounded
face vanishes by the areas chosen above. The integrals of $\alpha$
on the graph therefore vanish on cycles, since the three bounded
face boundaries generate its cycle space. Integration from one
vertex defines a continuous function on the graph, smooth along
each circle, with differential $\alpha$ in the tangent directions.
Extend it to a compactly supported smooth function $G$ on the
plane. In straightened crossing coordinates extend the restrictions
by $G(x,0)+G(0,y)-G(0,0)$, then use ordinary strips and a partition
of unity. Thus $\beta=\alpha-dG$ vanishes on both tangent lines
wherever each is defined.

For $\omega_s=(1-s)\omega+s g^*\omega$ solve
$\iota_{V_s}\omega_s=-\beta$. This compactly supported smooth
field is tangent to the graph and zero at both crossings. Its
flow $k_s$ satisfies $k_s^*\omega_s=\omega$ by differentiation.
Take $h=gk_1$.

## 3. A uniform lift estimate at the crossings

Use a Hamiltonian generating translation, cut off outside a fixed
ball, to send $C_0$ to $C_0+d$ by $z\mapsto z+d$. Its oscillation,
first derivative and absolute value are $O(d)$. Conjugate the flow
by $h$ from §2. The time-one map $\psi$ sends $C$ to $D$. Its
Hamiltonian is the old one composed with $h^{-1}$, so its amplitude
remains $O(d)$ independently of $h$. For the product use this
Hamiltonian in the first coordinate, multiplied by a smooth cutoff
between zero and one in the second, equal to one near the whole of
$C$. Thus on $C\times C$ the flow is exactly the desired flow on the
first coordinate with the second fixed. Its time-one map $\Psi$
has Hofer norm $O(d)$.

In the symmetric primitive $\lambda=(x\,dy-y\,dx)/2$, use the
convention in which the lifted coordinate of $C$ is a primitive
$f_C$ modulo $\pi$. Reversing the convention negates all the
differences below. Denote the induced primitive on $D$ by $f_D^*$.
Its constant is fixed by applying the Hamiltonian lift to $f_C$.
At either crossing $z$,
$$
              \operatorname{dist}(f_D^*(z)-f_C(z),\pi\mathbb Z)
                               \le C_*d                       \tag{2}
$$
with an absolute $C_*$ for small $d$.

Indeed write $x=h^{-1}z$ and $y=x-d$. Both $x,y$ lie on $C_0$.
Write $h^*\lambda-\lambda=dG_h$ on the plane. Thus on $C_0$,
$f_C\circ h=f_0+G_h+c$ modulo $\pi$ for some constant $c$.
The Hamiltonian lift of the conjugate, along the trajectory
from $h(y)$ to $h(x)$, adds the model lift increment plus
$G_h(x)-G_h(y)$. This follows by integration of the primitive on
the trajectory and the Hamiltonian term, whose value is unchanged
by conjugation. The cutoff in the second coordinate contributes
nothing extra there. Subtracting $f_C(z)$ therefore gives
$f_0(y)-f_0(x)$ plus the model lift increment. The first difference
has magnitude $O(d)$ modulo $\pi$ by the short circular arc,
and the latter is $O(d)$ because the model motion is bounded in
speed by $d$ on a fixed compact set and has Hamiltonian of size
$O(d)$. This proves (2) without bounding the derivatives of $h$.

## 4. Approximating the first curve while fixing a test curve

Suppose (1) fails and take a subsequence missing $T$. The trace of
$\Gamma$ is null by square exclusion. For each **fixed** $j$ take
smooth regular Jordan approximations $C_{j,n}\to\Gamma$ as traversals,
of area $\pi$, coinciding with $\Gamma$ on fixed neighborhoods of
$a,b$ and still crossing $\Lambda_j$ just twice there.

For clarity, start with simple polygonal approximations converging
as traversals, as in [L212 §2](localdefect.md). Replace a fixed
short piece around each crossing by the corresponding smooth arc,
joining in shrinking windows away from the crossings by the trimming
and segment construction of L212 §3. Use generic nearby polygon
edges transverse to the smooth pieces. In the segment case use a
generic two-segment path in the same shrinking ball if needed, so
contacts are transverse and avoid polygon vertices, taking endpoints
in the interiors of the pieces to join. Compactness and transversality
give only finitely many intersections in the windows. Smooth the
finitely many joins, keeping smaller crossing neighborhoods unchanged.
This uses the positive local projection argument of L209 §5, with
smoothing blended to the fixed curve on regular pieces. Retain
likewise a third small smooth piece disjoint from $\Lambda_j$.
Since the areas converge by nullity, an arbitrarily small normal
bump there corrects the area. The derivative of area in a normal
variation is the signed integral of its normal speed and can be
chosen nonzero. All unwanted intersections with $\Lambda_j$ are
excluded for large $n$ by separation away from the fixed neighborhoods.

Let $d_{j,n}$ be the model distance for $C_{j,n},\Lambda_j$. It
tends for fixed $j$ to the model distance $d_j$ specified by their
limiting crescent area, by convergence of domain indicators almost
everywhere. By hypothesis $d_j\to0$.

For each such pair use the transformation in §3. Consider
intersections of $D\times C$ with the rotated product
$R_{\pi/2}(C\times C)$ in spatial coordinates, where
$D=\Lambda_j$, $C=C_{j,n}$. The moved factor is the first output
factor, labeling that corner $Q$ in either orientation. Write
$P,R$ for the input pair and $S$ for the other output. At a spatial
intersection consider
$$
                  B=f_D^*(Q)+f_C(S)-f_C(P)-f_C(R)
                          \pmod{\pi}.                          \tag{3}
$$

For fixed $j$, as $n\to\infty$, **every** such intersection must
approach one of the two fully collapsed configurations at $a,b$.
Indeed any noncollapsed subsequential limit has three vertices
on $\Gamma$ and its fourth on $\Lambda_j$, contrary to
$\Lambda_j\cap T=\varnothing$. A collapse must belong to both
curves. Near the crossings all the primitive differences on the
same curve relative to that crossing vanish uniformly for this
fixed $j$. This uses the fixed smooth arcs, even though the
primitive constants may depend on $n$. By (2), for large $j$,
$$
 \limsup_{n\to\infty}\sup_{\text{intersections}}
       \operatorname{dist}(B,\pi\mathbb Z)\le C_*d_j.           \tag{4}
$$
Choose $n(j)$ sufficiently large that the supremum is at most
$C_*d_j+1/j$, that $d_{j,n(j)}\le d_j+1/j$, and that the
traversal error is below $1/j$.

## 5. Persistence rules out (4)

Use the notation and source conventions of L209 §§2–4. Write $F_j$
for the smooth product quantization at $C_{j,n(j)}$ and $\Psi_j$
for the chosen product perturbation. In
$$
    \ell^! q_* \operatorname{Hom}^{\star}
           (K(\Psi_j) F_j,\ \mathcal R_{\pi/2}F_j)
$$
we perturb the **unrotated** product. This gives exactly the spatial
test in §4. The translations used in convergence of $F_j$ cancel
between the two arguments.

The distance between $K(\Psi_j)$ and the identity kernel is
$O(d_{j,n(j)})$. Here one uses the equality of kernel distance
and spectral norm in [Asano–Ike, version 5, §2.3, p. 9](https://arxiv.org/pdf/2412.21057v5)
and the standard spectral norm upper bound by Hofer norm for
compactly supported Hamiltonian diffeomorphisms of Euclidean
symplectic space. Equivalently the positive and negative spectral
bounds are controlled by the time integrals of the maximum and
negative minimum of the generating Hamiltonian. All our product
Hamiltonians are compactly supported. No estimate via a uniform
spatial displacement of $\Psi_j$ is being used.

As in [L211 §2](defect.md), the displayed objects converge in
interleaving distance to $V(F)$, with the positive microsupport
point at $0<a_*<\pi$ of L209. The smooth microsupport intersection
argument there applies to the two different arguments here.
The lift on $D\times C$ uses $f_D^*+f_C$ by construction and
the rotation preserves the symmetric primitive on the product.
Thus some spatial intersections have (3) tending to $\pm a_*$
modulo $\pi$, in the sense of distance to those two residues.
This contradicts the choice in §4, proving (1).

## 6. Passing from test curves to a connected barrier

Fix either side of $\Gamma$. A compact subarc of $U$ has a
neighborhood disjoint from $T$. Otherwise take limits of triples
whose missing corners approach that compact subarc. A noncollapsed
limit gives a square. In the collapsed case the three vertices
eventually belong to one graph chart with all chords in a double
cone of half-angle strictly below $\pi/4$, impossible for the
two perpendicular legs.

Use a closed annular collar on the chosen side, with coordinates
$(s,r)\in(\mathbb R/\mathbb Z)\times[0,r_*]$, where $r=0$ gives
$\Gamma$. Arrange smooth normal coordinates over a closed subarc
inside $U$ with a little room at its ends. This is the usual
relative form of the planar collar construction. One can first
attach a narrow smooth normal strip there and then complete the
collar on the remaining arc by Schönflies. More explicitly, in the
closed disk of the chosen side on the sphere, remove the strip from
the boundary. The remaining disk has the other arc of $\Gamma$,
the two end segments and the far edge of the strip on its boundary.
Map it to a disk prescribing these four arcs in order. A crosscut
joining the far ends of the segments cuts off a rectangle along the
remaining arc. The parametrization on that rectangle can match the
two prescribed segments by extension of a boundary homeomorphism.
For the exterior choose the crosscut so the rectangle avoids
infinity.

Choose the clocks in cyclic order $a,c,d,b$, writing $a,b$ also for
the two points of §1. Use the **long** interval $[c,d]$ going away
from this smooth strip. Choose them so the complementary interval
$[d,c]$ is in the smooth strip and contains $b,a$ in its interior.
The entire narrow collar over $[d,c]$ is free of $T$.

We claim that for some $r_0>0$ and every $0<r_1<r_0$, in the
rectangle
$$
                        [c,d]\times[r_1,r_0]
$$
there is a compact connected subset of $T$ meeting both radial
levels. Suppose otherwise. Take $r_0\downarrow0$ and offending
$r_1$ at each stage. The portion of $T$ in each rectangle is
compact because the rectangle misses $\Gamma$. The planar rectangle
crossing lemma gives a path in the complement joining the two ends
$s=c,d$. One proof uses finer and finer rectangular grids. Color
closed cells meeting $T$ black. If chains of black cells meeting
at edges or vertices connect the two radial levels at arbitrarily
fine meshes, the connected unions have a Hausdorff limit along
a subsequence, giving the forbidden continuum. Otherwise a chain
of white cells sharing edges connects the other sides, by the
elementary planar grid duality obtained by tracing the boundary
of the white cells reachable from one end. This gives the desired
path.

The path can be made a simple smooth crosscut with endpoints in
the relative interiors of the end segments. Indeed clear the
radial edges slightly using compact separation, join in the open
complement by a simple polygonal arc in the plane, and smooth
the corners. At the two ends the chart is smooth and the sides
are clear of $T$. Use short end pieces at constant radial level
in the chart. One may trim within these clear strips before
joining so that no other part of the arc meets them.

Complete the crosscut along the smooth strip to a smooth test curve.
Extend over $[a,c]$ and $[d,b]$ by positive normal graphs, tapering
to zero transversely at $a,b$. The changed long arc and the original
long arc bound a region of area $L_j>0$ tending to zero, since it
lies in the shrinking collar of a null trace. On $[b,a]$ take a
graph on the **opposite** side enclosing exactly $L_j$ with the
old short arc. To see the smooth matching and area adjustment
together, take the two positive extensions exactly linear in the
normal chart near the zeros. Choose their slopes so small that
the smoothly continued opposite graph, with a small positive
magnitude throughout its interior, sweeps less than the area
already between the crosscut and the original arc over $[c,d]$.
This area is strictly positive before choosing the slopes. Increase
the magnitude by an interior bump. The area is continuous and
strictly increasing, with positive derivative bounded below near
zero by the smooth normal chart. Thus the matching magnitude
still tends uniformly to zero.

The resulting curves meet $\Gamma$ transversely just at $a,b$.
Their two area changes have opposite signs and equal magnitudes,
and their symmetric differences have area $2L_j\to0$. They avoid
$T$ by construction, contradicting (1). This proves the claim
about the rectangles.

Fix such an $r_0$, let $r_1\downarrow0$ and take a Hausdorff
subsequential limit of the continua. It is compact and connected,
meets both levels $0,r_0$ and lies in $T\cup\Gamma$ by closedness.
The latter level has positive distance from $\Gamma$. The argument
uses either side and allows the initial collar to be arbitrarily
thin. This proves the second assertion of §1.

## 7. Scope

A path through the collar avoiding $T$ must work from one smooth
end to the other on arbitrarily thin strips to contradict the
conclusion. A gap at one specified depth need not suffice. The
argument has not constructed the avoiding paths in general, nor
removed the smooth patch used for the two crossings. The continuum
is in the plane of missing vertices. Different triples can give
the same point, so a path or a connected family in the space of
triples cannot simply be inferred.

## 8. The barrier only needs one continuous graph patch

Here is a strengthening of the second assertion of §1. It suffices
that some open subarc be a graph of a **continuous** function in
orthogonal coordinates. We no longer know a neighborhood of the
patch missing $T$. The replacement for this fact will be a direct
estimate on the lifts of all intersections along the part of the
test curve used to balance area.

Use $y=g(x)$ on a compact interval strictly inside the graph patch,
with room on both ends. In the collar construction of §6 now use
vertical coordinates $(x,g(x)+r)$ on the strip, reversing the
vertical sign for the other side. This is a topological chart and
the two end segments of the long rectangle are straight. Choose
$a,c,d,b$ as in that section, so **$d,b,a,c$** occur successively
on the short graph piece. Use increasing $x$ in that order.
All the following graph constructions take place in a thin box
about this compact piece meeting no distant arc of $\Gamma$.

Suppose again that no $r_0$ works. For the offending rectangles
take simple crosscuts missing $T$ between the end segments at
$c,d$. The grid proof in §6 did not require the end segments to
be clear as long as the path itself is clear. Choose the crosscuts
smooth with horizontal ends, entering the rectangle transversely
to its end segments. This uses only small open balls about the
clear endpoint positions strictly between the radial levels, and
straight end segments in the graph patch. Call this part of the
test curve the long crosscut.

Complete each test curve over the short graph piece with a smooth
arc monotone in $x$, allowing vertical segments at $a,b$. Require
this arc to converge to the graph, cross it only in those vertical
segments, and give equal areas as before. Here are details of the
construction.

* Use the selected side over $[d,b]$ and $[a,c]$, and the opposite
  side over $[b,a]$. Work with offsets of positive magnitude
  tending uniformly to zero. Away from the crossings take smooth
  approximations to $g$ plus the signed offsets, with errors less
  than half the local offset. Near $d,c$ use tiny intervals where
  the horizontal end pieces remain on the required side, blending
  to the smooth graphs by cutoffs. They can be kept outside the
  rectangle of the long crosscut except at their common ends.
* At each crossing join the two offset graphs by a vertical
  interval on the crossing abscissa containing the graph point
  in its interior. Make the incident ends horizontal at positive
  separation from the graph by continuity, then round the right
  angles in tiny disks disjoint from the graph. The rounding
  is monotone in $x$ and leaves a smaller vertical crossing.
* The area used on the chosen side has a strictly positive lower
  bound **at each fixed stage**, given just by the region between
  the long crosscut and the old arc over $[c,d]$. The opposite
  offset and roundings can be made small enough to use less
  than this bound. Both side areas tend to zero by the shrinking
  collar and uniform graph approximation. Add a nonnegative smooth
  bump of the opposite sign supported strictly between $b,a$ to
  balance them. The extra area is the integral of the bump, so
  its amplitude can tend to zero.

These choices give smooth equal-area test curves $\Lambda_j$,
each with a compact long crosscut avoiding $T$. Their entire
short parts have vanishing uniform discrepancy $|y-g(x)|$.
In particular no control on the derivatives of $g$ is used.

For fixed $j$ approximate $\Gamma$ as in §4, replacing it over a
slightly enlarged graph interval by smooth graphs converging
uniformly to $g$. Keep the exact graph values at the two crossing
abscissas by arbitrarily small smooth corrections. Join to polygonal
approximations in the enlarged margins, and correct area with a
small graph bump in a fixed spare interval. A graph bump changes
area by its signed integral. The vertical crossings are transverse
for smooth graphs, and for large $n$ there are no further crossings
because all other parts of the fixed test curve are separated from
the trace outside the crossing neighborhoods.

For this fixed $j$ there are no rotated product intersections
with $Q$ on the long crosscut for sufficiently large $n$. A limit
would either put $Q$ on $\Gamma$ or in $T$, both excluded there.
Choose $n(j)$ sufficiently large for this exclusion, with the same
area and traversal convergence as in §4. The remaining intersections
have $Q$ on the short part. As $j\to\infty$ they all coalesce at
the graph in the sense that any subsequential limit is diagonal
there, since $\Gamma$ is square-free.

Measure all primitives from the crossing $a$ using the graph
pieces. For a smooth path monotone in $x$, including vertical
segments, the primitive increment between endpoints is
$$
                  \tfrac12[xy]_{\rm ends}-\int y\,dx .
$$
The discrepancy in the integral from using $g$ instead is at most
the horizontal span times $\sup|y-g(x)|$. This also works on the
approximating smooth graphs. Consequently, at corners coalescing
on the graph the four increments from $a$ differ by $o(1)$.
The primitive constants at $a$ agree up to $O(d_{j,n(j)})$
modulo $\pi$ by (2). Thus (3) again tends uniformly to zero
modulo $\pi$. Section 5 gives a contradiction and the continuum
conclusion of §6 follows.

This extension proves the barrier statement with a graph patch.
The two-crossing assertion for **arbitrary** test curves in §1
was stated only with smooth crossings. For the extension we built
the short parts of the test curves explicitly. A curve without
any open graph piece is still outside the argument.

[Exact intersections of test segments with missing corners](../COMPLETIONGATE.md)
