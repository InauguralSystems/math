# Testing a whole path of angles and diameters

Status: Proof draft

## 1. A test in two variables

Let $\Gamma$ be square-free and let $C_n$ be smooth or polygonal
Jordan approximations converging as traversals. Use the notation
of [L224](diamphase.md). Write $A_n$ for the open area, $b_n$
for the largest square half-diagonal and $\sigma>0$ for the
selected normalized phase of [L209](squarephase.md). Write
$\Theta=\pi/2$. A rectangle at $(J,\beta)$ means four points
of $C_n$ of the form
$$
 X=m+v,\quad Z=m-v,\quad W=m+e^{-i\beta}v,\quad Y=m-e^{-i\beta}v,
 \qquad |v|^2=J.
$$
We use clockwise angles. Write
$$
   B=f_n(W)+f_n(Y)-f_n(X)-f_n(Z),\qquad
   g=d_{A_n}(B)/A_n
$$
for the signed primitive difference and its normalized distance.

**Claim.** For each $\epsilon>0$ there exist $c_0>0$ and $n_0$
such that for all $n\ge n_0$ and $b_n^2<c<c_0$ the following
test holds. Draw a simple smooth regular arc $\gamma$ from
$\beta=0$ to $\beta=\Theta$ in
$$
                   0<J<c,\qquad 0\le\beta\le\Theta .
$$
Require the open arc to be between the angle faces, with short
straight ends perpendicular to those faces, and the final
$J$ to exceed $b_n^2$. The scale can double back, and so can
the angle. At some interior point $x=(J,\beta)$ on the arc
there is a nondegenerate rectangle with
$$
 \left|\frac{d_{A_n}\left(B+\int_{\gamma[\mathrm{start},x]}
                                J\,d\beta\right)}{A_n}
                 -\sigma\right|<\epsilon .                       \tag{1}
$$
The sign here uses the specified clockwise ordering.

In particular **any** continuous choice $J=j(\beta)$ strictly
in this scale interval and with $j(\Theta)>b_n^2$ meets the
rectangle set with $|g-\sigma|<\epsilon$, after reducing $c_0$
if needed. Indeed on graphs the integral is bounded by $c\Theta$.
Approximate by smooth graphs constant near the ends and pass to
a limit at fixed $n$ with a smaller tolerance. The bottom angle
is excluded by $g=0$ there, the top by the square bound. This
includes the prescribed diameter result of L224. On a general
arc the **partial** integral in (1) can be large even when $c$
is small, so we retain it.

## 2. An exact loop tracing the test

It suffices to work with $A_n=\pi$ by individual similarities.
They multiply $J,c,B$ and the integral by the same area factor,
bounded above and below uniformly. It is enough to prove the
claim on arbitrary sequences of tests with $c\to0$ and $n\to
\infty$. A failure of the uniform thresholds gives such a
sequence. We can assume $0<\epsilon<\sigma/2$.

Use an auxiliary cotangent circle with coordinates $(t,p)$,
form $dp\wedge dt$. Let $h(t)$ be a fixed smooth function of
period $2\pi$ equal to $t$ on an open neighborhood of
$[-\Theta,0]$. Put $M=1+\max|h'|$ and $P=4Mc$. In the
auxiliary plane draw the arc
$$
                         (t,p)=(\beta-\Theta,J).
$$
Extend it at the initial end along $t=-\Theta$ down to $p=0$
and at the final end along $t=0$ up to $p=c$. At the two joins
one now has right angles. These added vertical portions are
disjoint from the open test because it lies strictly between
the angle faces.

We need an analytic regular embedded loop $L$ in the cylinder
with the following properties, in the limit of an arbitrarily
thin neighborhood at **fixed** test.

* It is essential and $\int_L p\,dt=0$ in one lap.
* In $|p|\le 2Mc$ it consists of two nearby copies of this
  extended arc, continued vertically below zero and above $c$.
  The copies converge as parametrized arcs including their
  $p\,dt$ integrals on all prefixes.
* There are only two points at $p=0$. Normalize the primitive
  there at one of them to zero. Its value at the other is
  $O(c)$ with a constant independent of the test.

Here are construction details. Start with the horizontal
circle $p=-P$. Replace a very short interval near $t=-\Theta$
by the boundary detour of a thin tube going vertically up,
following the indicated path, and continuing vertically to
$p=P$ near $t=0$. At the upper end attach a chamber of angular
width one and height $D P$ above $P$, centered on $t=0$,
where $5\le D\le8$. The chamber lies above the rest of the
tube. For a sufficiently thin tube this is embedded, since
the core is a fixed simple piecewise smooth arc with regular
ends and ordinary corners. The added area is $DP+o(1)$ as
tube width goes to zero at fixed $c$. Since the initial integral
was $-2\pi P$, choose $D$ by continuity to obtain zero. One
can round all the corners first, with the same area bracketing.
The two long sides follow normal parallels of the smooth
pieces joined by arcs of vanishing length. They converge with
their primitive increments, directly by $C^1$ convergence on
the smooth pieces away from joins and the length bound near
joins. Between the two crossings of $p=0$ the lower part
consists of a segment of $p=-P$ and the two nearly vertical
entrances. Its integral has magnitude at most $2\pi P+o(1)$.
This proves the last bullet independently of length above zero.
Finally approximate the smooth loop in $C^1$ by analytic regular
loops using periodic trigonometric approximation of its angular
lift minus one lap and of its height. Translate height by a
vanishing constant to restore zero integral. Choose the errors
small enough for each tube to preserve the two transverse zero
crossings and all indicated convergences.

## 3. The angular Hamiltonian and the lifted coordinate

Use the same conventions as [L228](annular.md) and choose the
canonical simple quantization $G_L$ of the exact loop in §2 with
the indicated normalization. In the product with the two plane
factors take
$$
                         H=h(t)K(J),
$$
where $K(J)=J$ on $[0,c]$, $0\le K'\le1$, $K'=0$ on
$[2c,\infty)$ and $K(J)>c$ for $J>c$. Thus $0\le K\le2c$.
Start the plane factors on the **clockwise quarter turn** of
the original product. The variable $J=|v|^2$ generates clockwise
rotation of the relative vector at unit speed by AI (1.1).
The motion fixes $t,m,J$ and gives
$$
              p'=p-h'(t)K(J),\qquad
              v'=e^{-i(\Theta+h(t)K'(J))}v,                     \tag{2}
$$
where $v$ denotes the original relative vector before both
rotations. Use compact cutoffs equal to one on neighborhoods of
the swept compact sets, as in L228. The cost is $O(c)$.

In the symmetric gauge of L209 the translation coordinate of
the input at positive covectors is, up to a common constant,
$$
                   f_n(X)+f_n(Z)-\int^x_L p\,dt .
$$
Indeed the canonical planar one-form $\xi\,dx$ differs from
the **negative** of the symmetric primitive by an exact form,
and the translation coordinate is minus a primitive. The
auxiliary form is $p\,dt$. The first quarter turn adds zero in
this gauge. The increment for $H$ is
$$
                        h(t)(K(J)-JK'(J))=O(c) .               \tag{3}
$$
This follows by integrating the Hamiltonian minus the canonical
one-form on its vector field, as in [Asano and Ike,
(3.22)](https://arxiv.org/pdf/2201.02598v4). The angular base
velocity is zero, and the symmetric relative one-form in this
convention is $-J\,d\arg v$. The bound is uniform, including
where $J>2c$.

## 4. Why the prescribed phase persists

Let $F_n$ quantize the smooth base product, starting with smooth
approximations. Form the external convolution of the wrapped
$G_L$ with $\mathcal R_\Theta F_n$, act by the kernel of $H$,
then project away the auxiliary angle. Call the resulting object
$D_n$. Before the action, this projection would give
$$
               (\ell_! P_L)\star\mathcal R_\Theta F_n ,
$$
where $P_L$ is the projection of $G_L$ to the real translation
line. We use the full coordinate in the microsupport computations
of L228 §4. In the external convolution the translation coordinates
add, the Hamiltonian adds (3), and the proper projection retains
only points with $p'=0$ without changing translation. The closed
cutoff on the constant tail described in L228 justifies this
calculation also after wrapping.

By [L228 §2](annular.md) the only possible breaks of $P_L$
are at the negatives of the primitive values at $p=0$. Both
have magnitude $O(c)$ by §2. The left tail is zero and the
right tail is $H^*(S^1;\mathbf k)$. Hence $P_L$ is at distance
$O(c)$ from $\mathbf k_{[0,\infty)}\otimes H^*(S^1;\mathbf k)$.
Indeed split off the infinite intervals by the line diagram of
L228, once per right-tail generator. Their starting points are
$O(c)$ from zero. On the remaining diagram, supported within
the break interval, translation by more than its length acts by
zero. This uses the arrows toward the left in that diagram,
which compute the natural maps to translates. No primitive bound
in the middle of a long excursion is needed for this step.

The comparison estimate of L228 §4 now gives
$$
              d(D_n,\mathcal R_\Theta F_n\otimes
                              H^*(S^1;\mathbf k))=O(c).
$$
Thus the translated internal Hom on the line of $F_n$ against
$D_n$ converges to $V(F)\otimes H^*(S^1;\mathbf k)$, using the
notation and the interleaving argument of L209. Common translations
of $F_n$ cancel. The positive microsupport point of $V(F)$ at
$\sigma\pi$ persists on this direct sum. Exactly as in L209
§§3–4, the microsupport estimate for a limit and the half-line
test of AI Lemma 2.6 force a spatial intersection with translation
difference approaching $\sigma\pi$ up to sign modulo $\pi$.
The inputs of that intersection satisfy (2), $p'=0$, and
$$
 \left|\pi^{-1}d_\pi\left(B+\int_L^x p\,dt\right)-\sigma\right|
                                      \longrightarrow0 .       \tag{4}
$$
Here (3) changes the expression by only $O(c)$. In (4), before
taking tube limits, the four points have the output rotation of
(2), which need not yet lie between zero and $\Theta$.

The assertion holds uniformly over the sufficiently thin tubes
of §2. Choose each thin enough that the two crossings, the stated
bounds on the lower integral and the location in $h'=1$ for
$|p|\le2Mc$ hold. Any failing subsequence with arbitrarily chosen
such tubes would give the convergence just proved. Polygonal
approximations follow by smoothing at each fixed test and tube
as in [L211 §2](defect.md). Use area-normalized smoothings tending
to the fixed polygon, with uniform primitive convergence, and
use the same auxiliary data. The spatial equations, projected
condition and closed phase window pass by compactness. A failure
for the polygons at fixed tolerance would therefore give failing
smoothings on a subsequence at half that tolerance.

## 5. Shrinking the tube at fixed approximation

At $p'=0$ we have $|p|\le2Mc$, hence $h'=1$ and $p=K(J)$.
Hold $n$ and the test fixed and let the tube widths tend to zero,
using a smaller closed window in (4) first. Pass to a convergent
subsequence of the four points and auxiliary parameters on
one of the two sides. Read the primitive from that side's own
crossing of $p=0$, adding at most $O(c)$ by §2. Even on the
return side this uses the integral **from bottom to top** on
the core, by reversing the direction of integration as needed.

* On the initial vertical extension in auxiliary coordinates
  one has $p\le c$, $J=p$, $h=-\Theta$ and $K'=1$.
  Thus the output agrees with the input. Both $B$ and the
  corresponding prefix integral are zero modulo the period,
  contradicting (4) for small $c$.
* On the final extension $h=0$ and $J\ge p_{\rm end}>b_n^2$,
  so the output would give an actual square larger than allowed.
* Elsewhere $0<p<c$, hence $J=p$, $K'=1$ and the total angle
  is the specified $\beta$. The limiting integral along the
  core is precisely the prefix in (1), since $dt=d\beta$ and
  the initial extension contributes zero.

The two excluded cases also rule out the endpoints. This proves
(1), using (4) with a smaller tolerance to absorb the $O(c)$
term. The same conclusion holds for piecewise smooth simple
tests with ordinary corners by rounding at fixed $n$ and passing
both points and prefix integrals to the limit.

The test also works on a null Jordan limit without square
exclusion if we instead require that no square of squared
half-diagonal at least the final $J$ has $|g-\sigma|\le\epsilon$
on the particular approximation. Indeed the **full** integral
of the arc is between zero and $c\Theta$ by closing along the
angle faces and $J=0$ and using Green's formula. This controls
the final extension in (4). The only use of square exclusion on
the limit in §§1–5 was to make the original size restriction
applicable at arbitrarily small fixed scales.

## 6. Connecting a selected square to a selected rectangle

For every $0<\epsilon<\sigma/2$ there are $c_0>0,n_0$ such that
for each $n\ge n_0$ and **every**
$$
                         b_n^2<r<c_0
$$
there is a compact connected set of rectangle parameters in
$(0,r]\times(0,\Theta]$ meeting the square edge $\beta=\Theta$
and the scale edge $J=r$ at parameters of rectangles with
$|g-\sigma|\le\epsilon$. All its points represent genuine
rectangles on $C_n$. This is connectedness in the two parameters,
with no continuous choice of the four vertices. The phase
condition is at the two ends. We have no such bound throughout
the connected set.

There is also a version confined to **any** interval
$b_n^2<l<r<c_0$. In this case there is a compact connected set
in $[l,r]\times(0,\Theta)$ meeting **both scale edges** at
parameters satisfying the phase condition.

Reduce $c_0$ so that §1 applies with $c=2c_0$ at tolerance
$\epsilon/3$, and $10c_0\Theta/A_n<\epsilon/3$ for $n\ge n_0$.
Fix $n,r$. Choose any $0<l<r$. For this fixed curve take
$\eta>0$ small enough that all rectangles with
$0\le\beta\le\eta$ have $g<\sigma-\epsilon$. Indeed the matched
endpoints coalesce uniformly and the primitive is uniformly
continuous modulo the period. Set
$$
        Q=[l,r]\times[\eta,\Theta],\qquad
        K=\{(J,\beta)\in Q:\text{a rectangle exists}\}.
$$
The set $K$ is compact. Call a parameter selected if at least
one rectangle there satisfies $|g-\sigma|\le\epsilon$.
Split the boundary of $Q$ into two closed paths from lower left
to upper right. Let $E_-$ be the selected parameters on the
left and top edges, $E_+$ those on the bottom and right edges.
They are compact and disjoint, since the bottom has no selected
points and the upper right corner is beyond the square bound.

We show some component of $K$ meets both sets. This suffices.
For the first conclusion choose $l$ so small at fixed $n$ that
no selected rectangle can occur on the left, by uniform
continuity at collapse. For the second use the given $l>b_n^2$,
so the top is empty of rectangles.

Suppose no component meets both sets. Split $K=K_-\sqcup K_+$
into disjoint compact pieces containing the respective sets.
This uses equality of components and quasicomponents of a compact
metric space, then finite covers of the two compact sets.
Either part may be empty.

We first construct a simple polygonal path in $Q$ from lower
left to upper right meeting $K$ **only on the boundary**, away
from both $E_\pm$. Take a continuous function on $Q$ equal
to $-1$ on $K_-$ and $+1$ on $K_+$. Interpolate on a sufficiently
fine rectangular grid divided into triangles, perturbing vertex
values slightly to be nonzero. The interpolant is negative on
$K_-$, positive on $K_+$, and both vertices of each boundary
edge touching $E_\pm$ have the corresponding sign. These
properties follow by uniform continuity and compactness.

Extend the grid one cell past each side, putting $-1$ on the
new outer boundary vertices along the left and top and $+1$
along the bottom and right. At the two conflicting outer
corners choose either sign. The boundary has exactly two sign
changes, each on an edge projecting to one of the two desired
corners under coordinatewise clipping to $Q$. Hence a polygonal
zero line joins them, since no zero line branches or ends in
the interior. Clip this path back to $Q$. A projected zero
cannot meet $E_\pm$, since an added cell projecting onto an
edge touching one of these sets has all vertex values of that
sign. At a corner where the sign changes, neither selected set
is present. Inside $Q$ zeros miss $K$. Subdivision and loop
erasure now give the desired simple path.

Extend the lower end vertically to $\beta=0$. To apply §1 even
if the path touches the upper edge earlier, first compress the
part in $Q$ affinely in angle toward $\eta$ by factors tending
up to one, then append a vertical segment at $J=r$ to the
original upper corner. This gives simple tests. Use the
piecewise smooth version and pass to a subsequential limit of
the hits and the corresponding prefixes at fixed $n$. The
paths have finitely many straight segments, with uniform
convergence of their prefix integrals. The limiting hit obeys
(1) with non-strict tolerance $\epsilon/3$.

At every possible hit the absolute prefix integral on the
original path is at most $10c_0\Theta$. Indeed it is bounded
on the initial vertical segment by $l\eta$. A later hit must
be on the boundary of $Q$. Close the part of its simple prefix
in $Q$ from the lower left corner by an arc just outside $Q$.
Such an arc can run along a slightly enlarged rectangular
boundary, with short end links meeting $Q$ only at the two
endpoints. The closing integral has magnitude at most
$2r\Theta+o(1)$ and the absolute area enclosed is at most
$(r-l)\Theta+o(1)$. Green's formula gives the bound even after
many earlier boundary visits.

The distance triangle inequality therefore gives
$|g-\sigma|<\epsilon$ at the limiting hit. This is impossible on
the initial segment by the choice of $\eta$ and impossible
on the remaining path by construction. This proves the two
connected crossing statements. The lower angle $\eta$ can
still tend to zero with $n$.
