# A convex formula and a missed square at every minimum

Status: Proof draft

## 1. What the minimum can miss

Let $K$ be a compact convex body in the plane, with nonempty
interior. There is a choice of [L298](chordtime.md) charts for
$\partial K$ for which
$$
       \boxed{\displaystyle
       B(s)=\max_{|e|=1}|K\cap(K-se)|.}                          \tag{1}
$$
On the right is the maximum of the covariogram on a circle of
displacements. This gives a control for the square test of
[L305](sidemin.md).

**Example.** Take a rectangle with sides $1,a$, where
$1<a\le109/100$. Its only square side is $1$. Yet for (1)
**every** minimizer of $B(s)+s^2/2$ lies strictly below $1$.
Thus the two independent deaths in L305 can actually occur,
even for a convex polygon. An argument trying to rule them out
must use an additional hypothesis such as the absence of squares
at **other** lengths. No example here is square-free.

## 2. Smooth strictly convex curves

Assume first smooth boundary of positive curvature. Work in the
normalization of L298, with area $\pi$. The smooth displacement
object has the microsupport and real action of L298 §§3, 6.
Fix a direction $e$ and slice $K$ by lines of height $z$ measured
along $ie$. Write $\ell(z)$ for the width of the horizontal slice
in direction $e$ and $L_e$ for its maximum. Between the extreme
heights the width is smooth and strictly concave, with limit zero
at both ends. This follows by writing the two boundary graphs
in the $e$ coordinate and using positive curvature.

For $0<s<L_e$ exactly two ordered chords have displacement $se$.
They go from the left to the right endpoint at the heights
$z_-<z_+$ where $\ell=s$. Both are regular points of the
displacement map, since $\ell'$ is nonzero there, so their
endpoint tangents are not parallel. The two real actions agree
when the chords merge at $s=L_e$. At a fixed angle the derivative
of either action is $-z$ by [L296 (7)](chordoverlap.md). Hence
the action of the upper chord minus that of the lower one is
$$
   \int_s^{L_e}(z_+(v)-z_-(v))\,dv
      =\int (\ell(z)-s)_+\,dz
      =|K\cap(K-se)|.                                          \tag{2}
$$
This is strictly positive. At and beyond $L_e$ there is no
positive action difference for that displacement.

By L298 §6 the angular lifetime at $s$ in $(0,D)$ is attained
by some pair with common displacement and angular momentum.
In particular it is at most the maximum in (1), by (2). For the
reverse bound, at any $0<s<L_e$ restrict further to the single
angle. Its time line has exactly the two simple sheets just
computed. Here is the stalk argument. The lifted smooth object
is simple at all off-diagonal pairs by GKS §1.10 as in
[L301 §4](sideslope.md), using continuation along the connected
smooth Lagrangian of distinct round pairs at the original
antipodal pairs as well. The parametrization by two endpoints
is smooth and embedded in phase space there, even at a critical
point of the displacement projection. At either of the regular
chords in question the sheet is locally a smooth graph, with
time separated from the other sheet. Straightening as in L301
shows that the vertical restriction has normal Morse group a
single shifted copy of the field. It is zero below the lower
sheet and above the upper by compact time support, locally
constant between them, and agrees with its right stalk at both
endpoints. Thus it is a shifted half-open interval sheaf of
length (2). Its lifetime equals that length. Restricting to a
single angle preserves structural maps, so the angular lifetime
is at least (2).

This proves (1) in the smooth case, with endpoints given by
[L300 §2](sideintegral.md). Scaling lengths multiplies both
sides by the square of the scale factor at corresponding arguments.


## 3. Charts through convex approximations

Place zero in the interior and normalize area to $\pi$.
Approximate $K$ by smooth bodies of positive curvature $K_j$
of the same area, with uniform convergence of their positive
radial functions $R_j\to R$. For instance convolve the support
function in the angle with a smooth approximate identity, add
a small positive constant and renormalize area. Convolution
is a Minkowski average of rotations, and the added disk gives
positive radius of curvature since $h+h''\ge0$ for a support
function $h$ in distributions. Uniform support convergence gives
inclusions between $(1\pm\epsilon)K$ for late approximants
because $K$ contains a ball about zero. This gives both area
convergence and the radial convergence.

We give the chart construction to ensure that the smooth
lifetimes here really converge to a function covered by L305.
Use polar area coordinate $I=r^2/2$ and let
$$
        a_j(\theta)=\int_0^\theta R_j(v)^2\,dv .
$$
These are increasing angular lifts of degree one. Their derivatives
are bounded between fixed positive constants $m,M$ with $m<1<M$.
Choose a smooth compactly supported function $\rho$ in $(0,\infty)$
equal to $I$ near $1/2$, with
$-\epsilon\le\rho'\le1+\epsilon$, for $\epsilon>0$ so small that
$$
     1+\rho'(I)(x-1)\ge c>0\qquad (m\le x\le M).
$$
For existence use a continuous piecewise linear cutoff, starting
at a sufficiently small positive $I$ with slope $1+\epsilon$,
meeting the identity before $1/2$, and decreasing slowly to zero
after the identity segment. Smooth with an even mollifier of
small support.

With old coordinates $(I,\alpha)$ and new $(J,\theta)$ use
$$
 \alpha=\theta+\rho'(I)(a_j(\theta)-\theta),\qquad
 J=I+\rho(I)(R_j(\theta)^2-1).
$$
The first equation determines $\theta$ uniquely on the circle.
At fixed $\theta$ the second is strictly increasing onto the
positive ray by the same lower bound. The map preserves area
since $dI\wedge d\alpha=dJ\wedge d\theta$. It carries $I=1/2$
to the prescribed radial graph. It is the identity near zero
and outside a fixed ball. Interpolating $a_j$ with the identity
and $R_j^2$ with one by the same weights gives a smooth compact
symplectic isotopy, hence Hamiltonian in the plane.

These charts and their inverses converge uniformly. The defining
functions converge uniformly on the common support and the two
scalar inversions have the fixed lower slope $c$. The limiting
formulas using $R$ still define mutually inverse continuous
maps, preserving area by convergence against compactly supported
continuous functions. Thus L298 applies. At every displacement
the change of overlap area is at most twice
$|K_j\mathbin{\triangle}K|$, tending uniformly to zero.
Taking maxima proves (1).

## 4. An exact comparison for the rectangle

Write $a=1+\delta$ with $0<\delta\le9/100$. By (1),
$$
 B(s)=\max_{x,y\ge0,\ x^2+y^2=1}
                     (a-sx)_+(1-sy)_+ .
$$
Let $F(s)=B(s)+s^2/2$. At $s=4/5$ the product exceeds the
corresponding unit box product by at most $\delta$. The box
product is
$$
       1-sv+s^2(v^2-1)/2,\qquad v=x+y\in[1,\sqrt2].
$$
It is convex in $v$, so its maximum is at an endpoint. Here
$1-s=1/5$ is larger than $(1-s/\sqrt2)^2$. Hence
$$
                     F(4/5)\le 13/25+\delta .
$$
For $1\le s\le\sqrt2$ use the diagonal direction to get
$$
              F(s)\ge a-(a+1)s/\sqrt2+s^2 .
$$
This polynomial is increasing on the indicated interval. Its
value at $1$ exceeds $13/25+\delta$ precisely when
$(2+\delta)/\sqrt2<37/25$, which holds even at $\delta=9/100$
by squaring. For $s\ge\sqrt2$, $F(s)\ge1$. Thus every global
minimum has $s<1$.

Finally a square with a pair of vertices on the same box edge
has a side on that edge. Opposite vertices there would put the
other two on different sides of its supporting line. Such a square
is axis aligned and must span at least one full box dimension,
so its side is $1$. If no edge contains a pair then each edge
contains one vertex. The square's axis-aligned bounding box would
be the given rectangle, impossible because the two projection
widths of a square on perpendicular axes are equal. Squares of
side $1$ do occur by using the full short dimension.
