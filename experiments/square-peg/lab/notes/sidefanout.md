# A connected set of side pairs reaching a zero side

Status: Proof draft

## 1. Statement

Assume square exclusion and either regularity hypothesis of
[L276](sidetraverse.md). There are $\eta>0$ and $s_0>0$ such that
for $0<s<s_0$ outside the same null set $N$ of exceptional distances
there is a **connected set of genuine rectangle side pairs** $(x,y)$
on the curve satisfying
$$
              x>y>0,\qquad -\infty<(x-s)/y\le 1+\eta .
$$
It meets every line $x=s+ky$ for $k\in(-\infty,1+\eta]$.
Its closure has a point $(x_0,0)$ with $0\le x_0\le s$.

In particular a single connected set meets $x+y=s$, $x=s$ and
$x-y=s$. It includes a point with $x<s$ and one with $x>s$.
On a set of density one of such $s$, [L277](longside.md) also
gives a rectangle with shorter side $s$ and a nearly maximal partner.
That second rectangle is outside the part specified here.
The connectedness is in the two lengths, with no claim of a
continuous choice of vertices or even a path of lengths.

For negative $k$ the diagonal length may run backwards along a
prescribed line. We use angle as the second parameter. Normalize
to enclosed area $\pi$.

## 2. The parameter region

Write $\Theta=\pi/2$ and use the clockwise convention of
[L272](sideoffset.md). At full diagonal $2\sqrt J$ and opening
$\beta\in[0,\Theta]$ let
$$
           x=2\sqrt J\cos(\beta/2),\quad y=2\sqrt J\sin(\beta/2).
$$
Fix $J_{\max}$ larger with slack than every possible $J$ on the
curve or the late normalized approximations of L276 §2.
Fix a finite $M>0$ and consider the closed parameter rectangle
$$
                    [-M,1+\eta]\times[0,\Theta]
$$
in $(k,\beta)$. The solution to $x-ky=s$ is
$$
   J=\frac{s^2}{4(\cos(\beta/2)-k\sin(\beta/2))^2}                \tag{1}
$$
where the parenthesis is positive. The working region is where the
parenthesis is at least $s/(2\sqrt{J_{\max}})$. It contains the
entire bottom edge at $J_0=s^2/4$. For positive $\beta$ the change
$(k,\beta)\mapsto(J,\beta)$ is injective there.

Test simple polygonal paths from bottom to top with vertical segments
at the ends and interiors away from the two horizontal faces. Stop
the path if it first reaches $J_{\max}$, then continue there straight
up to $\Theta$. This gives a simple piecewise regular path in
$(J,\beta)$ starting at $(J_0,0)$. At the bottom $\beta$ is a
coordinate on the initial segment. The added piece meets the earlier
path only at its starting point. Avoid tangencies by stopping at a
slightly smaller regular value still above all possible diagonals,
using smoothness on the finitely many pieces.

Throughout the resulting path one has
$$
         0\le\Theta-\beta\le C\left(\eta+
                            \frac{s}{\sqrt{s^2+J}}\right).       \tag{2}
$$
Indeed $x-y=s+(k-1)y\le s+\eta y$ and
$x-y=2\sqrt{2J}\sin((\Theta-\beta)/2)$. Use the trivial bound
$\Theta$ for $J<s^2$. The deficit only decreases on an added
vertical piece. The constant is independent of $M$.

## 3. A rescaling of the auxiliary cylinder

Use a fixed $R>J_{\max}$ and a smooth increasing function of $J$
on $[0,R]$ defined by
$$
 K(0)=0,\qquad
 K'(J)=C_1\left(\eta+\frac{s}{\sqrt{s^2+J}}\right).
$$
Choose $C_1$ sufficiently large for (2), also so $K'(J)\ge\Theta$
on $[0,J_0]$. Then $c=K(R)=O_R(\eta+s)$ and
$0\le JK'(J)\le K(J)$ by monotonicity of $K'$.
In the auxiliary cotangent cylinder of [L229](angledetour.md)
use the path
$$
              p=K(J),\qquad t=(\beta-\Theta)/K'(J).              \tag{3}
$$
This is an injective change of coordinates with $-1\le t\le0$.
Prepend the piece with $\beta=0$ from $J=0$ to $J_0$, and append
$\beta=\Theta$ from the upper endpoint to $J=R$. They introduce no
self-intersections. Even at $J=0$ the path is regular since $K'>0$.

As in L229 §§2–4 and L276 §4 take the thin exact auxiliary loop
following this core twice. Continue the bottom end down to negative
$p$ and the upper end above $c$ by vertical segments, and use the
same balancing chamber and analytic approximation. At the bottom
the tangent on the core has strictly positive $p$ component, so
the corner with the negative extension is ordinary or smooth. The loop
can be taken with two transverse crossings of $p=0$ and difference
of primitive values $O(c)$ there. The lower piece and the balancing
chamber give this bound independently of the core length. The
entrance corners are rounded at fixed path, with the same convergence
of prefix integrals on both copies as in L229.

Start with the **quarter turn** of the physical product. Couple the
auxiliary loop using $h(t)K(J)$, where $h$ is a smooth periodic
function agreeing with $t$ on a neighborhood of $[-1,0]$. Take
cutoffs as in L229, with the physical working range strictly inside
$J<R$, and extend $K$ beyond $R$ with size $O_R(\eta+s)$ before
cutting off. The cost tends uniformly to zero with $s+\eta$. The
post-motion momentum is $p'=p-h'(t)K(J)$. A projected match needs
$p'=0$, so $|p|\le c\max|h'|$. The two thin copies and their vertical
extensions are the only parts there, using the construction of L229
with the corresponding fixed derivative bound. Thus $h'=1$ there
and $p=K(J)$. After passage to the core the angle is exactly
$\Theta+tK'(J)=\beta$.

## 4. The initial phase

Apply the comparison of L229 §§4–5, or L276 §4, with this function
$K$. Before coupling, projection of the wrapped auxiliary object costs
$O(c)$ relative to the direct sum given by the cohomology of the
circle. This uses only the two crossing values at $p=0$. After
coupling the additional cost is $O_R(\eta+s)$. Thus for sufficiently
small $s,\eta$ and late smooth approximations a match occurs with
level modulo $\pi$ within $d_\pi(a,0)/4$ of the positive quarter-turn
action $a$ in [L234](selector.md). These thresholds are uniform
by the same contradiction sequence as in L276. Take the thin-loop
limit first at each fixed approximation and path. Up to the
$O(c)$ crossing normalization error, the level is $-B_n$ plus
$$
 t(K-JK')-\int p\,dt
       = \int(\beta-\Theta)\,dJ-J(\beta-\Theta)
       =-\int J\,d\beta .                                      \tag{4}
$$
Here $B_n$ is as in L276 (1), and integration starts at $J=0$
on the corresponding copy. The first term at left is the symmetric
contact increment, as in L229 (3), and the identity follows by
integration by parts using (3).

On the prepended piece (4) is zero and the match would be an identical
pair, impossible at this level. On the initial straight segment of
the parameter path $\beta$ increases, and the absolute value of (4)
is bounded by $J_{\max}\beta$. Thus there exist fixed $b,\beta_0>0$
such that any such hit before $\beta_0$ has
$d_\pi(B_n,0)\ge b$. This estimate is independent of $M$.
The added piece at the stopping height cannot have a match by size.
For a fixed path the final extension is all squares at $J$ bounded
away from zero. These are excluded on sufficiently late approximations
by compactness. This last threshold can depend on $M$ and $s$.

## 5. One connected set for the entire range

Fix sufficiently small $s,\eta$ with $s\notin N$. On every bounded
slab $-m\le k\le 1+\eta$ ($m$ a positive integer) there is
$0<d_m<\beta_0$ such that, on all late approximations, no hit
satisfying the phase bound of §4 occurs for $0\le\beta\le d_m$.
Otherwise (1) gives $x\to s$, $y\to0$ along a subsequence, contrary
to [L276 §2](sidetraverse.md). Choose the $d_m$ decreasing, small
enough that this entire bottom strip lies in the working region.

Use **one** continuous piecewise linear lower boundary $\delta(k)>0$
for all the slabs. For example take $\delta(-j)=d_{j+1}/2$ for
integers $j\ge0$, interpolate, and keep it constant to the right
of zero. On each unit strip $[-m,-m+1]$ the boundary lies below
$d_m$, as it does below $d_1$ to the right of zero. Thus the
region under it in each finite slab satisfies the exclusion on
late approximations, by taking finitely many thresholds.

In the band $\delta(k)\le\beta\le\Theta$ of the $m$th slab
take the set $H_m$ of parameters in the working region giving
actual rectangles on the limit curve. This is compact since both
sides are bounded away from zero there. A component meets both
vertical faces. Indeed otherwise the crossing alternative of L276
§5 gives a simple polygonal path from the lower boundary to the top
missing $H_m$. Apply it after straightening the band by a piecewise
linear homeomorphism, and use the open complement to arrange vertical
ends, with the open path in the interior. Extend down at constant
$k$ to zero angle and apply §§2–4. The initial segment below the
band cannot supply the required hit. The fixed part in the band
cannot supply one on late approximations by compactness, including
if we stop at the height cutoff. This proves the assertion.

For each $m$ choose a crossing continuum and cut it successively
down to crossing subcontinua for slabs $m-1,\ldots,1$. For this
step a continuum with points on both sides of a closed interval
of $k$ has a component in that interval meeting both endpoints.
Otherwise split its restriction into disjoint compact sets containing
the respective endpoint fibers, by equality of components and
quasicomponents in compact spaces. Adjoining the parts strictly
to the left and right respectively would disconnect the continuum.
This proof allows equality on either side.

Take a diagonal Hausdorff subsequence as $m\to\infty$ in the fixed
compact sets $H_j$ for each $j$. The limits are nested connected
compact sets still meeting both faces of their respective slabs.
Their union is connected. Map it to $(x,y)$ by (1). There is no
square, so $x>y$ everywhere. At $k=-m$ we have $x+my=s$, hence
$y\le s/m$ and $x\le s$. Compactness in the closed length square
now gives the asserted limit. This argument does not decide whether
$x_0$ is positive.
