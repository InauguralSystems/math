# Size of the other rectangle side from translated overlaps

Status: Proof draft

This gives quantitative versions of the side problem in
[L292](chordaction.md). The zero-degree argument in §8 also
applies to Jordan curves of infinite length.

## 1. Statements

Let $\gamma:\mathbb R/L\mathbb Z\to\Gamma$ be a positive unit-speed
traversal of a rectifiable Jordan curve of diameter $D$ enclosing the
bounded open set $\Omega$. For $0<s<D$ let $Y(s)$ be the maximum companion length
of a rectangle of side $s$, taking zero if there is none. Write
$\ell(y)$ for the largest shorter arclength between endpoints at distance
at most $y$, and $E(y)$ for the maximum absolute signed area of such a
shorter arc closed by its chord. Include both choices at a tie.
For $0\le y\le D$,
$$
 E(y)\le (\ell(y)+y)^2/(4\pi)\le \ell(y)^2/\pi .
$$
The first bound is the signed isoperimetric inequality for a closed
rectifiable path. Both functions are nondecreasing, right continuous
by compactness and tend to zero at zero. Let
$$
 \rho(a,b)=|\gamma(b)-\gamma(a)|,\qquad
 \nu(I)=\iint_{\rho\in I}da\,db,\qquad
 \mu(I)=\iint_{\rho\in I}|\nabla\rho|\,da\,db\le\sqrt2\,\nu(I).
$$
The clocks are in arclength units, and pairs are ordered. Write
$$
 g(v)=|\Omega\cap(\Omega-v)|,\qquad
 O(s)=\max_{|e|=1}g(se)-\min_{|e|=1}g(se).
$$

**Interval bound.** On $I=[a_0,b_0]\subset(0,D)$ put $Y_* =\max_I Y(s)$.
Then
$$
 \boxed{\quad \ell(Y_*)\ge a_0\quad\text{or}\quad
 \int_I\sqrt s\,O(s)\,ds\le \sqrt{D E(Y_*)}\,\nu(I).\quad}             \tag{1}
$$
In fact $O(s)$ can everywhere be replaced by the larger quantity
$B(s)$ of §2. No assumption of rectifiability of individual length
levels is needed.

**Fixed side.** For a finite measure $\sigma$ use
$$
 \sigma_*(s)=\liminf_{\substack{s\in I,\ |I|\to0\\|I|>0}}
                        \sigma(I)/|I|
$$
over closed intervals, allowing one-sided intervals. At any
$0<s<D$ with $\nu_*(s)<\infty$,
$$
 \ell(Y(s))\ge s\quad\text{or}\quad
 \sqrt s\,B(s)\le \sqrt{D E(Y(s))}\,\nu_*(s).                         \tag{2}
$$
Thus a proposed bound $Y(s)\le y$ is ruled out if $\ell(y)<s$ and
$\sqrt s\,O(s)>\sqrt{D E(y)}\,\nu_*(s)$. For an explicit inverse bound
one may use $E(y)\le\ell(y)^2/\pi$. When $B(s)>0$ and $0<\nu_*(s)<\infty$
this gives
$$
 \ell(Y(s))\ge
 \min\left(s,\frac{\sqrt{\pi s}\,B(s)}{\sqrt D\,\nu_*(s)}\right).
$$
At the opposite extreme there is a separate conclusion, including
levels where the density is infinite.
$$
 \boxed{\quad B(s)=0\quad\Longrightarrow\quad
                 2\ell(Y(s))\ge\min(s,D-s).\quad}                       \tag{3}
$$
These tests concern actual rectangles at the prescribed length.
The density assumption in (2) holds almost everywhere. Section 8
gives a refinement of (2) and a test comparing the two sides, and
§9 gives uniqueness and the leading constant on the scale $\sqrt{D-s}$ near a unique nondegenerate
diameter.

## 2. The strip version of overlap

Use $e=e^{i\theta}$ with $i$ counterclockwise rotation by $\pi/2$.
For each $\theta$ take the signed measure $\lambda_{s,\theta}$ on
the real line obtained by pushing
$$
       \mathbf1_\Omega(P+se)\,d(P\cdot e),\qquad P\in\Gamma ,
$$
forward by $P\mapsto P\cdot e$. Put
$$
 B(s)=\frac{s}{4}\int_0^{2\pi}\|\lambda_{s,\theta}\|_{\rm TV}\,d\theta .
                                                                         \tag{4}
$$
Thus opposite crossings at the same projected coordinate cancel.
Using only total signed mass in place of total variation already
dominates $O(s)$ with this normalization.

Here are details valid also at exceptional distances. For any fixed
$s>0$,
$$
 |\{(a,\theta):\gamma(a)+se^{i\theta}\in\Gamma\}|=0.                    \tag{5}
$$
Indeed the distinct centered circles of this radius meet pairwise
in at most two points. Only countably many can intersect $\Gamma$
in positive length since $\Gamma$ has finite length. This also proves
continuity of $B(s)$ by dominated convergence, bounding the variation
of a difference of measures by the integral of the absolute difference
of their densities before projection. Measurability follows by testing
against a countable dense set of continuous functions on a fixed
compact interval.

With $n$ the outward unit normal, the weak gradient of the overlap is
$$
       \nabla g(v)=\int_\Gamma n(P)\mathbf1_\Omega(P+v)\,d\ell_P.
$$
This follows by differentiating
$\int\mathbf1_\Omega(z-v)\mathbf1_\Omega(z)\,dz$ in distributions,
using the boundary formula for a rectifiable Jordan domain. Equivalently
smooth the first factor. Since $n\cdot ie\,d\ell_P=-d(P\cdot e)$,
$$
       \partial_\theta g(se)=-s\,\lambda_{s,\theta}(\mathbb R)             \tag{6}
$$
in the weak circle sense at each fixed $s$. To see the fixed-radius
assertion, convolve $g$ in the plane with a smooth approximate identity.
It converges uniformly, and the smoothed gradient formula has the
second indicator mollified. Equation (5) permits passing to the limit
in $L^1(d\theta)$. Finally $g(se)$ is $\pi$-periodic since $g$ is even,
so its total variation over $2\pi$ is at least $4O(s)$. This proves
$B(s)\ge O(s)$.

## 3. Chord action and cancellation on a rectangle

Write $X$ for the clock torus minus the diagonal, oriented by
$da\wedge db$, and put
$$
 P=\gamma(a),\quad Q=\gamma(b),\quad Q-P=\rho e,\quad
 m=(P+Q)/2,\quad h=m\cdot e,\quad z=m\cdot ie,\quad F=(\theta,h).
$$
Use $X_s=\{\rho=s\}$ and $U_s=\{\rho>s\}$. The record cylinder is
oriented by $dh\wedge d\theta$. Let $f$ be the arclength primitive
of $(x\,dy-y\,dx)/2$ along the lifted curve and set
$$
 \Lambda(a,b)= f(b)-f(a)+\tfrac12\det(P,Q),
                        \qquad a<b<a+L .                               \tag{7}
$$
The value is single valued on $X$. With $u=Q-P$,
$$
 d\Lambda=\tfrac12(\det(Q,dQ)-\det(P,dP)+d\det(P,Q))
          =\det(m,du)=\rho h\,d\theta-z\,d\rho .
$$
For piecewise smooth levels, on each contour of $X_s$ this says
$d\Lambda=s h\,d\theta$. In particular the integral over a full
contour vanishes, even if its record winds around the cylinder.

Define the maximum action jump
$$
 M(s)=\max\{|\Lambda(x)-\Lambda(x')|:
                      x,x'\in X_s,\ F(x)=F(x')\}.                        \tag{8}
$$
The diagonal choice is included. Both $M$ and $Y$ are upper
semicontinuous on $(0,D)$ by compactness. Indeed two different equal
records give $P'=P+v,\ Q'=Q+v$ with $v\perp e$, and $|v|$ is precisely
the companion side.

Write $H(P,P')$ for the signed area of a chosen shorter arc from $P$
to $P'$ closed by the straight chord back. If the shorter endpoint
moves $P\to P'$ with $Q$ fixed, then $Q\to Q'$ with $P'$ fixed, miss
the diagonal, the two moves use compatible real lifts in (7). Then
$$
             \Lambda(x')-\Lambda(x)=H(Q,Q')-H(P,P').                    \tag{9}
$$
Indeed twice the extra determinant contribution is
$$
 \det(Q,Q')-\det(P,P')+\det(P',Q')-\det(P,Q)
     =\det(Q-P,v)+\det(P-Q,v)=0.
$$
In particular there is no error of size $s|v|$. We have
$$
                  \ell(Y(s))<s\quad\Longrightarrow\quad
                  M(s)\le 2 E(Y(s)).                                 \tag{10}
$$
The clearance condition can be weakened as in §8. The real lift matters
when this clearance fails.

## 4. Reading the overlap as a degree

Use $d_s(y)=\deg(F,U_s,y)$ off $F(X_s)$, extended by zero on this
exceptional set. For each $s>0$, $X_s$ is null by the same circle
intersection argument as (5), now using second-clock sections.
Thus $F(X_s)$ is null since $F$ is Lipschitz near $\overline U_s$.
The signed area formula gives an integrable degree and for every
smooth compactly supported test $\phi$,
$$
 \begin{aligned}
 \int \phi(\theta,h)d_s(\theta,h)\,dh\,d\theta
 &=\int_{U_s} F^*(\phi\,dh\wedge d\theta)\\
 &=\int_0^{2\pi}\int \phi(\theta,x+s/2)\,d\lambda_{s,\theta}(x)\,d\theta.
 \end{aligned}                                                         \tag{11}
$$
In the first equality almost every target has finitely many preimages,
all differentiability points with invertible derivative, by the area
formula and the null-set property of Lipschitz maps. Their local signs
give the degree. The second equality will first be proved on polygons.
It implies
$$
                  \int|d_s|\,dh\,d\theta=4B(s)/s.                      \tag{12}
$$
Indeed testing against products and a countable dense family in the
height variable identifies the two signed height measures for almost
every angle.

Take a simple positive polygon and a generic level $s$. In the finitely
many edge-pair cells the positive length levels are smooth conic arcs
or straight lines at a regular value. Avoid the critical values also on
cell edges and vertices, and the distances of parallel supporting lines.
There remain finitely many disjoint piecewise smooth closed contours
oriented as $\partial U_s$. For almost every angle, the incidences
$Q=P+se$ avoid vertices and have nonparallel tangents. Indeed a
vertex permits finitely many partners, and a parallel edge pair
permits at most two directions for fixed length.

Take $\Psi_h=\phi$, using an ordinary primitive in the height variable.
Stokes turns the middle expression in (11) into
$\int_{\partial U_s}\Psi\,d\theta$. At a generic angle an incidence
has sign $\operatorname{sgn}\det(P',Q')$ in this boundary integral,
where primes are forward tangent vectors. In fact the displacement
map has Jacobian $\det(-P',Q')$, polar coordinates have positive
orientation $d\rho\wedge d\theta$, and the outward side of $U_s$
is toward smaller $\rho$. Following the positive traversal of $P$,
the jump of $\mathbf1_\Omega(P+se)$ at that incidence is
$\operatorname{sgn}\det(Q',P')$, since the interior is to the left.
Consequently the signed sum of $\Psi(\theta,P\cdot e+s/2)$ at that
angle is
$$
  -\oint \Psi(\theta,P\cdot e+s/2)\,d\mathbf1_\Omega(P+se)
  =\oint \mathbf1_\Omega(P+se)\phi(\theta,P\cdot e+s/2)\,d(P\cdot e).
$$
This proves (11) on polygons. Passage to every rectifiable curve
and every fixed $s>0$ is given in §7.

## 5. A plane path with bounded action on its closed subpaths

We need an absolute area estimate, since only the signed integral
cancels in (7). Let $C:[0,1]\to\mathbb R^2$ be a rectifiable closed
path of length $P_C$ with
$$
       \left|\int_{C|_{[t,u]}}y\,dx\right|\le b
       \qquad(0\le t\le u\le1,\ C(t)=C(u)).
$$
Then
$$
                \int_{\mathbb R^2}|\operatorname{wind}_C|
                              \le \sqrt{b/\pi}\,P_C .                  \tag{13}
$$
In particular the hypothesis concerns contiguous portions of the
original path, even though the absolute area counts multiplicities.

First take a polygon in general position, subdividing edges at
intersections. Erase simple cycles chronologically. In detail, keep
a stack of distinct vertices along the unclosed trail. When the next
vertex is already on the stack, the part from that occurrence to
the new occurrence is a simple cycle on the remaining trail. Erase
it back to the repeated vertex, retaining the time of the original
occurrence there. The erased cycles partition the edges. Their
original time intervals, including previously erased parts, are
nested or disjoint up to endpoints. Indeed a new cycle reaches
back along the stack only to a vertex still present there. Order
the cycles in the resulting forest by inclusion. Each subtree
therefore uses exactly the edges of one original closed time interval.

Let $a_j$ be the signed integral $\int y\,dx$ of a simple cycle and
$b_j$ the sum over its subtree. Thus $|b_j|\le b$ and
$a_j=b_j-\sum_{k\text{ child of }j} b_k$. Call a cycle large when
$|a_j|>b$. Put $c_j=\operatorname{sgn}a_j$ at large nodes and inherit
the parent's value at all other nodes, starting with zero above each
root. Then
$$
 \sum_{\rm large}|a_j|-\sum_{\rm small}|a_j|
 \le \sum_j c_j a_j
 =\sum_j (c_j-c_{\rm parent})b_j
 \le 2b\,\#\{\text{large nodes}\}.
$$
Consequently
$$
 \sum_j |a_j|\le 2\sum_j\min(|a_j|,b)
       \le 2\sqrt b\sum_j\sqrt{|a_j|}
       \le \sqrt{b/\pi}\,P_C .
$$
The last step is isoperimetry on the simple cycles. Winding adds
over the cycles, proving (13).

For a general path use constant-speed parametrization and generic
polygonal approximations converging uniformly with a common Lipschitz
bound and lengths tending to $P_C$. The closed-subpath bounds are
at most $b+o(1)$. Otherwise extract convergent endpoints violating
the original bound. The integrals converge on such intervals by
uniform convergence and bounded variation, using integration by parts
on the term with the changing integrator. Winding converges off the
null original path, so Fatou proves (13).

## 6. The bound at regular polygon levels

On a polygon at a generic level $s$, write $P_s$ for the sum of
the lengths of the contours of $\partial U_s$ in the two clock
coordinates. For now allow speeds at most $v_0$ instead of one on
the polygonal traversal. We will prove
$$
 \sqrt{s}\, B(s)
   \le c_0\sqrt{D M(s)}\,v_0 P_s,\qquad
          c_0=\frac{3+1/\pi}{4\sqrt\pi}<\tfrac12.                    \tag{14}
$$

Lift the contour records to the plane with coordinates
$(x,y)=(\sqrt D\,\theta,h/\sqrt D)$, allowing the angle to be real.
The area element is preserved in absolute value, and $y\,dx=h\,d\theta$.
Contours with zero angular winding give closed lifts. Each has
closed-subpath integrals bounded by $M(s)/s$ by (7) and (8).

The remaining contours are simple essential circles in the source
cylinder. Their signed generator coefficients sum to zero, since
they bound $U_s$ there. Under the full cylinder's angle map they
all have the same absolute nonzero degree $k$. Indeed the half-lap
generator has antipodal chord directions under a half-period shift,
so its degree is odd. Pair contours with opposite degrees. For a
pair construct a single closed lifted path as follows.

* If the record images meet, start both contours at a common
  record and concatenate the lifts. A closed subpath crossing
  the join has integral of absolute value at most $2M(s)/s$.
  In (7) the possible jump at the join and the difference at
  the subpath endpoints are each at most $M(s)$.
* If the images are disjoint, choose a common angle and a closest
  pair of heights among the two compact fibers there. The vertical
  segment joining them meets neither image in its interior. Start
  at the first chosen record, follow its lift, use the segment
  at that lift's terminal angle, follow the second lift, then
  use the reverse segment at the starting angle. The two bridges
  are on different vertical lines since $k\ne0$. Both have zero
  action. A closed subpath with endpoints on the same contour has
  the bound from (7). No equal points occur between the two
  contour images or in bridge interiors. If the terminal point of
  the last bridge is used, identify that point with the initial
  point and use total action zero, or take the complementary
  portion of the first contour. The same $2M(s)/s$ bound holds.

These closed paths suffice to bound the absolute degree integral.
Indeed the two bridges cancel after projection. For any smooth
compactly supported cylinder test $|\phi|\le1$ use the primitive
$\Psi\,d\theta$ of §4 on the lifts. Green's formula bounds the
absolute value of its integral by the sum of the absolute winding
integrals of the closed paths, since the lifted two-form has density
at most one. Green's formula here also follows by polygonal
approximation or the signed degree formula on a cone filling.
Taking the supremum gives the bound on $\int|d_s|$.

To estimate total length, put the origin on the curve, so $|z|\le D$.
On a regular contour with clock velocity $q=(\dot a,\dot b)$,
$$
 2|\dot m|^2+\tfrac12s^2|\dot\theta|^2
    =|\dot P|^2+|\dot Q|^2\le v_0^2|q|^2,\qquad
 \dot h=e\cdot\dot m+z\dot\theta .
$$
Cauchy–Schwarz gives
$$
 D\dot\theta^2+D^{-1}\dot h^2
 \le \left(\frac{2D}{s^2}+\frac1{2D}+\frac{2D}{s^2}\right)v_0^2|q|^2
 \le \frac{9D}{2s^2}v_0^2|q|^2.
$$
Each bridge pair costs at most $2\sqrt D$, because the two heights
at a common angle differ by at most the projected width $D$.
Each pair of essential contours has angular variation at least $4\pi$,
and total angular variation is at most $\sqrt2 v_0 P_s/s$. Thus the
sum of the lifted lengths including bridges is at most
$$
                 \frac{3+1/\pi}{\sqrt2}\,\frac{\sqrt D}{s}v_0 P_s.
$$
Apply (13) with $b=2M(s)/s$ and multiply by $s/4$ from (12). This
is (14). The bridge count applies just as well with any number
of components.

## 7. Passage to arclength traversals and fixed lengths

We explain the polygon approximation to specify what convergence
is used. There are simple positive polygons on the same clock
converging uniformly with constant speeds $v_j\to1$ and derivatives
converging in $L^2$. One construction starts with piecewise linear
interpolations on a uniform mesh, perturbed to general position
with a vanishing extra speed bound. Subdivide at crossings and
erase cycles as in §5. At a fixed interior point the total winding
is one eventually, so retain one positively winding simple cycle.
Its edges occur in original cyclic order. Each skipped time gap
has endpoints at the same spatial point on the interpolant. Its
shorter clock distance tends uniformly to zero by injectivity of
the limit. A skipped gap occupying almost the whole circle would
confine the retained cycle to a set of diameter tending to zero
near the boundary, impossible by winding at the fixed interior
point. Thus all skipped gaps are uniformly short.

Keeping the cycle stationary on skipped gaps gives uniform convergence
to the original clock. Its length tends to $L$ by lower semicontinuity
and the original interpolation bound. Its accumulated length up to
clock $t$ differs from $t$ by $o(1)$ uniformly, by the upper speed
bound $1+o(1)$ and convergence of the total. Hence rescaling to
constant speed on the old clock preserves convergence, with a
corresponding choice of time origin. The derivatives converge
weakly in $L^2$ by uniform convergence and bounded speeds. Their
norms tend to the norm of the original derivative, giving strong
convergence. Pass to a subsequence with convergence almost everywhere.
Primitives in (7) converge uniformly, as do the endpoint traces.
Indicators of the bounded domains converge away from $\Gamma$ by
winding stability.

For (11) at an arbitrary fixed $s>0$, choose regular polygon levels
$s_j\to s$. On the left use the middle spatial integral. The determinants
of record derivatives are uniformly bounded on $\rho_j>s_j$, away
from collapse, and converge almost everywhere. Since $X_s$ is null
the integral converges by domination. On the right (5) and the
indicator convergence give convergence by domination as well.
This proves (11) and (12) in full generality. In particular the
argument with the signed area integral shows $B_j(s)\to B(s)$
need not be assumed. At fixed $s$, testing the signed measures
against smooth functions of norm at most one gives
$B(s)\le\liminf_j B_j(s)$ by (5) and (11), also when $s$ is not
regular for a polygon. The signed-measure expression in (4) alone
suffices for this lower semicontinuity.

Integrate (14) in $s$ over $I$, using coarea on the polygonal
clock torus. In the limit this gives
$$
 \boxed{\displaystyle
 \int_I\sqrt{s}\,B(s)\,ds
   \le c_0\sqrt D\iint_{\rho\in I}
                    \sqrt{M(\rho)}\,|\nabla\rho|\,da\,db .}             \tag{15}
$$
Indeed the left side is bounded by the lower limit by Fatou.
For the right side, $\limsup M_j(r_j)\le M(r)$ whenever
$r_j\to r>0$, by taking subsequences of maximizing pairs in
(8) and using the convergence of the primitives. The distance
gradients converge almost everywhere and are uniformly bounded.
The endpoints of $I$ have null level sets, and the primitive
bounds are uniform. Reverse Fatou gives the stated upper bound.

If $\ell(Y_*)<a_0$, (10) and $\mu\le\sqrt2\nu$ give (1) with
$2c_0<1$ in place of one. At a fixed $s$ with $\mu_*(s)<\infty$,
use intervals attaining the lower density along a sequence.
Continuity of $B$ and upper semicontinuity of $M$ give
$$
            \sqrt s\,B(s)\le c_0\sqrt{D M(s)}\,\mu_*(s).               \tag{16}
$$
Equation (2) follows immediately. In particular when $B(s)>0$
and the density is finite, a rectangle at exactly this length
must have a nonzero real action jump. If $\mu_*(s)=0$, (16)
forces $B(s)=0$.

## 8. When the strip overlap vanishes, and a comparison with a square

Here is a purely topological form of (3). Use **any Jordan curve**
and any $0<s<D$. Let $\Delta(y)$ be the largest smaller intervening
arc diameter for pairs at distance at most $y$, as in
[L287](chordmedian.md). Assume
$$
             d_s=0\quad\text{everywhere off } F(X_s).
$$
Then
$$
                   2\Delta(Y(s))\ge\min(s,D-s).                   \tag{3a}
$$
For a rectifiable curve with $B(s)=0$, (12) gives the hypothesis
by local constancy off $F(X_s)$. Since $\Delta(y)\le\ell(y)$,
this proves (3). On an arbitrary curve the degree is still defined
off the compact record set, whatever the measure of that set.

Suppose $\Delta(Y(s))<r<\tfrac12\min(s,D-s)$. In each clock
coordinate, two preimages of the same record can be joined by
an arc of image diameter $<r$. This follows from the rectangle
at a repeated record. The arc is unique, with the constant arc
used at coincidence, since $2r<D$. Its signed clock increment
depends continuously on the endpoints satisfying this bound.
Indeed a small motion of the endpoints keeps the chosen lifted
interval small in image diameter, by uniform continuity.

By compactness, cover the record set by finitely many relatively
open neighborhoods with this same strict pairwise bound for the
preimages of each neighborhood. Choose one representative pair
over each neighborhood and a subordinate partition of unity.
At a record, take any preimage and lift its two clocks to the
line. In each coordinate lift all representatives with nonzero
weight from that clock along the indicated small arcs. Average
these lifted values with the given weights and project back to
the clock circle.

The result is independent of the preimage. In either coordinate,
the three arcs joining two preimages and one contributing
representative form a closed path missing some point of the
circle, since the union has image diameter at most $3r<D$.
Thus the three increments sum to zero and all contributing lifts
change by a common period multiple. The resulting map $G$ of
records into clock pairs is continuous. Indeed the construction
upstairs is continuous on $X_s$ by the increments just described,
and the projection onto the compact record set is a quotient map.
The lifted average lies between the extremal values, so the straight
homotopy from the initial clock to the average stays on one of its
chosen small arcs. During this homotopy from inclusion to $G F$
the chord distance therefore stays between $s-2r>0$ and $s+2r<D$.

As in [L295 §5](chordboxes.md), identify $X$ with the punctured plane by an oriented cylinder
coordinate and exponentiation. Use the vector $A$ from a chosen
diameter chord $c$ in these plane coordinates, so
$\deg(A,U_s,0)=1$. The preceding homotopy shows that $A$ and
$(A\circ G)\circ F$ are homotopic on $X_s$ through nonzero vectors.
Extend $A\circ G$ from $F(X_s)$ as a continuous planar vector on
the record cylinder, then approximate it on a compact neighborhood
of $F(\overline U_s)$ by a smooth map $T$ with zero a regular value.
Tietze extension in the two coordinates, smooth approximation and
a small regular-value translation suffice. Choose the approximation
close enough to keep the homotopy through nonzero vectors on $X_s$.
Thus $A$ and $T\circ F$ have the same degree on $U_s$ at zero.
For clarity, extend the boundary homotopy to the closed cylinder
of the homotopy over $\overline U_s$, keeping the specified end maps,
by coordinatewise Tietze extension. Only the boundary has to avoid
zero.

On the other hand the composition formula for degree gives
$$
    \deg(T\circ F,U_s,0)=
      \sum_{y\in T^{-1}(0)\cap F(\overline U_s)}
                              \operatorname{sgn}\det DT(y)\,d_s(y)=0.
$$
All these finitely many points avoid $F(X_s)$. This contradiction
proves (3a). It uses the signed degree for the whole superlevel,
so no classification of individual components of $X_s$ is needed.

Returning to rectifiable curves, for a stronger comparison in (10), let $\Delta_\ell(y)$ be the
maximum diameter of a shorter-arclength arc whose endpoints are
at distance exactly $y$, including both arcs at a tie. If
$$
       \Delta_\ell(y)<\sqrt{s^2+y^2}\qquad(0<y\le Y(s)),               \tag{17}
$$
then $M(s)\le 2E(Y(s))$ as well. Indeed in the first endpoint move
of §3, hitting $Q$ would put $P'$ and $Q$ on that arc at distance
$\sqrt{s^2+y^2}$. In the second move, hitting $P'$ would put the
same two points on that second arc. Both are impossible.

Consequently, if (17) holds for $0<y\le s$ and $\mu_*(s)<\infty$,
then
$$
      \sqrt{s}\,B(s)> c_0\sqrt{2D E(s)}\,\mu_*(s)
                 \quad\Longrightarrow\quad Y(s)>s .                  \tag{18}
$$
If side $s$ itself has no square, it suffices to check (17)
for $0<y<s$. One sufficient condition for this latter check is
$\Delta_\ell(y)\le\sqrt2\,y$ on that interval. This is a
one-sided test for a longer partner. There is no conclusion that
a partner equals $s$ when the inequality changes sign.

## 9. Local refinement near a diameter

There is a direct calculation at a unique nondegenerate diameter
that even gives the leading constant. This part allows a Jordan curve
of **arbitrary length**. Suppose the unordered diameter pair is
unique, the two arcs there are regular $C^2$, and the Hessian of
$D-\rho$ in the two local arclength coordinates is positive definite.
Compare [L288](enddiameter.md) for prescribing the short side with
only one controlled endpoint.

Put the endpoints at $(0,0),(D,0)$ and represent the two arcs
by horizontal coordinates $l(v),D-r(v)$ at height $v$. The tangents
are vertical by maximality. Thus the values and first derivatives
of $l,r$ vanish at zero. Write $a=l''(0)$, $b=r''(0)$. The quadratic
part of the deficit for heights $p,q$ is
$$
       \tfrac12\left(ap^2+bq^2-(q-p)^2/D\right).
$$
In particular $a,b>0$ and $D>1/a+1/b$.

For **every** $s<D$ sufficiently close to $D$ there is exactly one
geometric rectangle with side $s$, and
$$
                  Y(s)\sim\sqrt{\frac{8(D-s)}{a+b}} .            \tag{19}
$$
Indeed for a rectangle with long side tending to $D$, the short
sides tend to zero by the diagonal bound. By compactness and
uniqueness they must lie on these two patches. Orient both upwards.
Write $t>0$ for their common vertical displacement, $ut$ for their
horizontal displacement, and $p,q$ for the two mid-heights. All
of $p,q,u$ tend to zero, the last by the tangent directions.

For $f=l,r$ put
$$
 f_0(v,t)=\tfrac12(f(v+t/2)+f(v-t/2)),\qquad
 f_1(v,t)=\int_{-1/2}^{1/2} f'(v+tw)\,dw .
$$
The functions are $C^1$ including at $t=0$. Set
$X=D-l_0(p,t)-r_0(q,t)$. The two chords have the same vector and
their midpoints are separated perpendicularly exactly when
$$
             l_1(p,t)-u=0,\qquad r_1(q,t)+u=0,\qquad q-p+uX=0 .
$$
At zero the derivative in $(p,q,u)$ is invertible. A kernel
vector would have $\dot p=\dot u/a$, $\dot q=-\dot u/b$ and
$(D-1/a-1/b)\dot u=0$. Thus there is a unique local $C^1$ branch.
All three functions are even in $t$ by uniqueness, hence are
$o(t)$ with derivatives $o(1)$. Taylor expansion gives
$$
  X=D-(a+b)t^2/8+o(t^2),\qquad X'=-(a+b)t/4+o(t),
$$
where the derivative follows directly by differentiating the two
averages and using $l'(v)=av+o(v)$ and $r'(v)=bv+o(v)$.
The long side $X\sqrt{1+u^2}$ has the same expansions, so it is
strictly decreasing for small positive $t$. Inverting it and using
the short length $t\sqrt{1+u^2}$ proves (19) and uniqueness.

For example, on an ellipse of semiaxes $A>B>0$ one has $D=2A$
and $a=b=A/B^2$. The centered axis-parallel rectangle has
$Y=2B\sqrt{1-s^2/(4A^2)}$ near the diameter, in agreement with
(19). For a circle the strict Hessian condition fails and rotation
already precludes uniqueness.

## 10. Scope of the estimates

The absolute winding bound detects cancellation even when the
record contours cross themselves many times. The real jump in (8)
and the endpoint cancellation in (9) are the inputs that retain
geometric information. Neither an averaged lower bound nor a
fixed-side inequality supplies a connected branch running through
a square. For nonrectifiable limits, the two-clock measures and
the short-arc area control need not stay bounded along inscribed
polygon approximations.
