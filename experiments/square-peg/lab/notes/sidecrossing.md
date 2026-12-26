# Connected families near the diameter

Status: Proof draft

## 1. Reading a gap below the derivative

Let $\Gamma$ be a null Jordan curve, normalized to enclose area $\pi$.
Write $D$ for its diameter, $\mathcal R$ for its set of ordered
positive rectangle side pairs, $A$ for the half-turn selector of
[L274](oneside.md), and $p(s)=-A'(s)$ wherever defined.
For **almost every** sufficiently small $s>0$ we have the following
simultaneous implication for every $q>0$:
$$
 q<p(s),\qquad (s,q)\notin\mathcal R
 \quad\Longrightarrow\quad
 \begin{gathered}
 \text{a compact connected subset of }\mathcal R\cap\{y>q\}\\
 \text{meets both }x<s\text{ and }x>s .
 \end{gathered}                                                  \tag{1}
$$
We may further restrict $x$ to any open interval about $s$. Thus the
coefficient $(x-s)/y$ ranges over a neighborhood of zero there.

Here are two consequences.

* Under square exclusion, on a set of density one at zero there is
  a compact connected set crossing $x=s$ in $y>x$. This needs no
  regularity of the curve. Indeed $p(s)>s$ on a set of density one
  by L274 (5). Take a gap just above $s$ by square exclusion and
  restrict the interval of first sides.
* Suppose $\Gamma$ is covered by countably many regular $C^1$ arcs
  and a compact set $K$ with $\mathcal H^1(K)=0$ and null distance
  set. For every $0<\epsilon<D$, on a set of density one at zero
  we can make the entire crossing lie in $y>D-\epsilon$. No square
  exclusion is needed for this assertion. In fact the planar measure
  of $\mathcal R$ is zero under this hypothesis, as proved in §2.
  Thus almost every vertical section has gaps arbitrarily close
  below any positive $p(s)$. Apply (1) and L274 (5).

Under the hypotheses of [L278](sidefanout.md), these crossings coexist
with a connected family on the side $x>y$. They are separate assertions.
The coefficient neighborhood for the near-diameter family may shrink
with $s$. All connectedness here concerns side pairs.

## 2. The area of the side set

For this section take the covering hypothesis of §1. The arcs may
extend beyond the trace. An arc endpoint may be treated in an extended
regular chart. The argument of [L275 §3](sidevolume.md) gives area zero
for the side pairs using at least one exceptional vertex. Indeed it
needs just the two smallness assumptions on $K$ and regular arc
coordinates covering the other vertices.

For the remaining rectangles work on four fixed regular charts in
four scalar variables. Impose the three equations
$$
           X+Z=W+Y,\qquad |X-Z|^2=|W-Y|^2 .
$$
At every genuine solution their differential has rank at least two.
This follows from the midpoint equations unless all the tangents are
parallel. In that case parametrize with the same unit tangent at the
four points. A simultaneous opposite variation at $X,Z$ preserves
the midpoint and tests the component of the first diagonal in that
direction. Use $W,Y$ to test the second diagonal. Both components
cannot vanish.

Rank three gives local curves by the implicit function theorem.
At rank two solve two independent equations to obtain a local
$C^1$ surface. At each rank-two solution in this chart its tangent
space is the kernel of all three linearized equations. We claim
that the map $(|X-Y|,|X-W|)$ restricted to the surface has derivative
of rank at most one at those points.

Indeed in ambient rectangle coordinates write
$$
 X,Z=m\pm v,\qquad W,Y=m\pm e^{-i\beta}v,\qquad J=|v|^2.
$$
Use the clockwise ordering with $0<\beta<\pi$, swapping labels if
needed. These are local smooth coordinates on the ambient solution
manifold for unrestricted planar vertices. Its constraints have full
rank there, so the kernel above maps into its tangent space. For
$\lambda=(z_1\,dz_2-z_2\,dz_1)/2$, $\omega=d\lambda$, direct
substitution and exterior differentiation on this **smooth ambient**
manifold give
$$
 \lambda_W+\lambda_Y-\lambda_X-\lambda_Z=-J\,d\beta,\qquad
 \omega_W+\omega_Y-\omega_X-\omega_Z=-dJ\wedge d\beta .
$$
Each term on the left of the second identity vanishes on the two
surface tangents, since each vertex moves in a single tangent line.
Thus $dJ\wedge d\beta$ vanishes on them. The two sides depend smoothly
only on $J,\beta$, proving the rank assertion. This calculation never
differentiates the arc tangents.

Apply the area formula on the surface to the rank-two solution
subset. Its image is null. Use countably many patches and include
both orders of the sides. This proves the claim on $\mathcal R$.
The side set is a countable union of compact sets by lower bounds on
both lengths, so Fubini applies.

## 3. A density point with no connected crossing

Take a positive rational $q<D$ and a closed interval $I$ with rational
endpoints inside the range of L274 §4, with $(I\times\{q\})\cap
\mathcal R=\varnothing$. Set
$$
 H=\mathcal R\cap(I\times[q,D+1]),\qquad
 E=I^\circ\setminus\bigcup_{C\text{ component of }H}
                       \operatorname{int}\operatorname{proj}_x C .
$$
Here $H$ is compact and $E$ relatively closed. We prove
$$
         p(t)\le q\quad\text{at every density point }t\in E
                    \text{ where }A\text{ is differentiable}.   \tag{2}
$$
This suffices by the density theorem and countability. For any missing
height in (1) we can choose a slightly larger rational one still
below $p(s)$ and still missing over a small rational band with $s$
in its interior. This uses relative closedness at positive sides.

Fix $t$ as in (2). As $h\downarrow0$, all intervals missing $E$ in
$[t-2h,t+2h]$ have length $o(h)$ by density. Choose finitely many
ordered points of $E$ there with first point below $t-h/2$, last
above $t+3h/2$ and maximum spacing $o(h)$. For instance take a finite
$h^2$-net in the compact portion of $E$ there. Put disjoint very
narrow closed vertical strips about these points in $I^\circ$, of
widths at most $h^2$.

In each strip a simple polygonal arc joins height $q$ to height
$D+1$ missing $H$. Indeed a connected subset of $H$ crossing the
width would put the chosen point in the interior of the projection
of a component. Apply the planar crossing alternative of
[L237 §4](angleinterval.md). We may arrange straight vertical ends,
with interiors between the height faces. The consecutive arcs, closed
by horizontal segments at $q,D+1$, bound Jordan disks of maximum
area $o(h)$ since each width is $o(h)$. They cover all points of $H$
over a neighborhood of $[t,t+h]$, and all boundaries miss $H$.

## 4. Displacement and the slope

Use the translation-line families of L274 §4 before passage to the
limit, with smooth approximations and smoothing widths tending to
zero. By L237 §3 and L274 (2), their nonzero covectors have positive
translation component and the ratio $P$ of parameter to translation
components is an average of $Y_x(J)$. In particular $P\ge0$.
All limits of the projected covectors $(x,P)$ over the interior of
$I$ lie in
$$
   M=(I^\circ\times\{0\})\ \cup\
                        \big(\mathcal R\cap(I^\circ\times(0,D])\big).
$$
Indeed a positive limiting ratio forces $4J>x^2$ and a true limiting
rectangle of sides $x,P$. These covectors are uniformly bounded on
compact subintervals, by the common diameter bound.

For each fixed small $h$ use the disk exchanges of L237 §4 on the
columns of §3. To check the hypotheses, all boundaries miss $M$,
the top edges have free vertical exits above $D$, and the bottom
edges are in a common gap strictly above zero. Shrink to disjoint
smooth disks retaining all the enclosed points of $M$ and clean
exits. For each disk of area $a_i$ reserve an outer disk of area
$8a_i$ with concentric partner of area $a_i$ above $D+3$ over a
fixed open subinterval of $I^\circ$ away from $t$. These fit by
stacking since $\max a_i=o(h)$. Join to the exits by disjoint thin
tubes in the free upper region as in L237. The simultaneous exchange
has compact support in $P>0$ and Hamiltonian supremum norm at most
$5\max a_i=o(h)$. Every moved point of $M$ goes to a partner disk,
away from $[t,t+h]$. All others stay fixed. Thus after the motion
the projected covectors on a neighborhood of this interval satisfy
$0\le P\le q$ for all sufficiently late smooth families. This follows
by compactness for the fixed motion since the moved limiting set
misses the closed region $P\ge q$ over this interval.

Apply L237 (5) and return from smooth slices to the limiting modules
of L274 §2, exactly as in L237 §5. The costs for this last passage
can be made smaller than $h^2$ at fixed $h$, by L234 (7) applied
to both the objects and the smoothing of the kernels. We get
comparisons from $Q_{t+h}$ to $Q_t$ and back, composing to lowering,
of total cost at most
$$
                             qh+o(h).                            \tag{3}
$$
Here $Q_x$ denotes the degree-one module for the side law at $x$.
All comparisons commute with level maps.

For clarity, fix $t$ and let $T_t$ be the finite set of changes in
the nested images of $Q_t(r)$ in $Q_t(\pi/2)$ on
$3\pi/4\le r\le5\pi/4$. Finiteness follows from
[L235 §1](attain.md) across the fixed gap. Take the forward and
return costs to be $\lambda,\nu$ respectively. A witness at
$c=A(t+h)$ exists by L274 §2. Its forward image lowered to $\pi/2$
cannot also come from $Q_t(c+\nu+e)$ for any sufficiently small
$e>0$. Otherwise returning that preimage gives a class above $c$
agreeing with the witness at $\pi/2-\nu$. This level still exceeds
the target $\pi/4$ plus the comparison padding of L274, so the higher
class would witness the same nonzero target. It follows that
$T_t$ meets $[c-\lambda,c+\nu]$ by letting $e$ tend to zero.
Shrink the original side interval so all these levels are in the
interior of the indicated range, using $A(0)=\pi$.

By continuity and finiteness the only possible such change for all
sufficiently small $h$ is $A(t)$. Hence
$|A(t+h)-A(t)|\le qh+o(h)$, proving (2). No estimate on the number
of columns is needed. The density point gives the required estimate
on their **maximum** area.
