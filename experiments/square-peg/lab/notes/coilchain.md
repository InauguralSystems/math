# A302 · Joining the two branches into a barrier of missing corners

Status: Proof draft

## 1. Arbitrary crosscuts

Here is a stronger control for [L217](tipcircle.md). Choose the
parameters in [A301](twincoils.md) more carefully and use **both**
solutions near the fold. The same square-free tip, smooth and regular
off zero, then has the following properties. Center the area form
$\lambda$ at zero. Use a real primitive $f$ on the punctured traversal
of the closed example, with an arbitrary additive constant.

* Take any sufficiently small rectifiable Jordan crosscut $\alpha$
  joining opposite arms, disjoint from the original trace in its
  interior. Write $a$ for its initial endpoint on the incoming arm
  and $r=\max_\alpha|z|$. For each fixed period $A>0$ and every
  $\xi\in\mathbb R/A\mathbb Z$, there are three old points with
  $Z-Y=i(Y-X)$ and $W=X+Z-Y$ in the open crosscut, satisfying
  $$
   \operatorname{dist}\left(
     f(X)+f(Z)-f(Y)-f(a)-\int_{\alpha[a,W]}\lambda-\xi,
     A\mathbb Z\right)=O(r^2).
  $$
  This works on either side with no bound on the length of the
  crosscut. In particular one can use the actual area of the closing
  curve as period. The three old points can be on discarded pieces.
* Now take any simple replacement tail as in [A298](calmtails.md)
  with maximum radius $r$ and minimum radius at least $r/5$. It can
  meet the discarded arms. The hit can be obtained with **all three
  old corners retained**, using the real primitive on the capped
  patch in the alternating sum. These sums approach every residue
  with the same error bound and can simultaneously be taken to
  diverge in absolute value as $r\to0$.

In particular every calm sequence for this patch eventually enters
the disk of radius one fifth its own maximum radius. The calm
truncations of A301 pass through zero. This is a local control.
The closing curve has a square elsewhere.

## 2. The two branches

Keep the notation $P,F,u,q,R,H,L_X,L_Z$ of A301 §2. Work at
$\omega=\omega_0+\epsilon^2$ for small $\epsilon>0$. At a pivot
$Y=P(e^a)e^{ib}$ write $Z=-P(e^t)$, $X=(1-i)Y+iZ$, $W=X+Z-Y$.
The two solutions of $F(X)=\pi$ near the fold give maps of the form
$$
       (a,b)\longmapsto (\log|W|,F(W))
              =(a+R_\pm(b), H_\pm(b))
$$
by equivariance. Here the argument $b$ means $Y=e^{ib}$, and the
same convention applies to $L_X,L_Z$. We use a real phase chart
containing the fold value in $(-\pi,-\pi/2)$.

For a variable point $V$ write $dA_V=dV_1\wedge dV_2$. Expanding the
two linear formulas for $X,W$ gives
$$
                dA_X+dA_Z=dA_Y+dA_W .
$$
Both $X$ and $Z$ move on one-dimensional arcs. Thus $dA_W=-dA_Y$.
In the input and output coordinates the area densities are the
squared radii. Consequently
$$
                    H_\pm'(b)=-e^{-2R_\pm(b)} .                 \tag{1}
$$
The two derivatives have the **same** nonzero limit. The derivatives
of the log radii have opposite signs.

For details put $b=\epsilon^2 d$, $t=t_0+\epsilon v$ at $a=0$.
Divide the residual $E$ of A301 by $\epsilon^2$. By Taylor expansion
the quotient extends analytically at $\epsilon=0$ with value
$$
          E_\omega+E_b d+\tfrac12 E_{tt}v^2 .
$$
Here $E_b\ne0$ since $D_Y E$ is nonzero and annihilates the
logarithmic spiral tangent there. Indeed varying $a$ amounts to
translating $t$ with $E_t=0$ at the fold. The two roots at $d=0$
are nonzero, simple and opposite. Thus $v_\pm(d,\epsilon)$ are
analytic near $(0,0)$ and their $d$ derivatives there are opposite
and nonzero. Since the partial $R_t\ne0$ at the fold, after labeling
the branches and for $|b|=o(\epsilon^2)$ we have uniformly
$$
 R_\pm'(b)=(\pm c+o(1))/\epsilon,\qquad
 H_\pm'(b)=-|W_0|^{-2}+o(1),\qquad c>0,
$$
where $W_0=i(2u-1)$. Also
$$
                    H_+(0)-H_-(0)=O(\epsilon^3).               \tag{2}
$$
Indeed the partial $H_t$ vanishes at the fold. In the Taylor expansion
of $H$ at fixed pivot the order-two terms involve only $\epsilon^2$
and $(t-t_0)^2$, with the same coefficients on both branches.

## 3. Room for both sets of old vertices

Let $M$ be the Euclidean norm of the derivative of the plus branch
log radius with respect to $Y$ at $1$. With $D_0=\sqrt{1+\omega_0^2}$
we have $M\sim cD_0/\epsilon$, since the phase differential at $1$
has norm $\sqrt{1+\omega^2}$. Choose
$$
        \epsilon^{3/2}\le h\le2\epsilon^{3/2},\qquad
        \kappa=\frac{h}{1.45M}.
$$
For **each** of the four center values $L_X^\pm(0),L_Z^\pm(0)$
require distance greater than $.11h$ from $h\mathbb Z$. This is
possible. In the interval for $1/h$ each exclusion takes fraction
$.22+o(1)$ by periodicity, uniformly since these values stay bounded
away from zero. The four fractions sum to less than one.

Use the flattened arms and rounded modules of A301 §§4–5 with this
spacing and size. On either branch for $|Y-1|\le1.01\kappa$ the
norms of the two old log-radius derivatives divided by $M$ stay
below $.11$. Indeed the ratios in A301 §2 hold uniformly by the
analytic substitution in §2 above, since $\kappa=O(\epsilon^{5/2})$.
The old log radii move by less than $.08h$ and $21\kappa<.03h$
eventually. Hence $X,Z$ are between the windows throughout, even
with both branches used. The ratios $|X|,|Z|,|W|$ in pivot-center
units stay in the respective open intervals of A301, in particular
$|X|,|Z|>.63$ and $.08<|W|<.09$.

## 4. Square exclusion with the changing rate

The fixed-rate compactness step in A301 §6 needs a uniform version.
Suppose there are squares as $\epsilon\downarrow0$, allowing arbitrary
subsets of the insertions. Normalize by the spiral similarity at the
largest radius. Each vertex is within $O(\kappa)$ of its model point.
If the limit collapses, the tangent and protected-ball argument in
A301 §6 applies unchanged. The tangent estimates are uniform for
rates in a compact neighborhood of $\omega_0$, and $h/\kappa\to\infty$
keeps other modules out of the protected ball.

A positive limiting square at $\omega_0$ avoids zero and has distinct
radii by the antipode argument of A301 §3. Its circumcircle cannot
contain zero. Otherwise the squared radii after division by one
vertex are distinct integer powers of $q$, as there. Equality of
the sums on opposite pairs, followed by division by the lowest
power, gives a monic integer polynomial vanishing at $q$ after
choosing the overall sign. But $2q^3-2q-1=0$ by substitution, and
this primitive cubic is irreducible by the rational root test.
Thus $q$ is not an algebraic integer.

The three residuals in A301 §3 therefore have invertible derivative
in the two shape coordinates and the rate. On the normalized actual
squares, after division by the first vertex, the residuals with the
same local lifts are $O(\kappa)$, since the radii stay away from
zero. The local inverse gives $|\omega-\omega_0|=O(\kappa)$, impossible
since $\kappa=o(\epsilon^2)$. This proves uniform exclusion and in
particular protects the calm truncations. The straight-bridge proof
also still works. On the plus branch the center-to-extreme log sweep
is $(1+o(1))h/1.45$ or larger, exceeding $h/2$, and the phase error
is $O(\kappa)=o(h)$.

## 5. Opposite slopes force intersections

On the positive arm at window $j$, use the preserved turns
$Y/P(s_j)=1+\kappa v V(t)$ of A301 §5, with $s_j=e^{-jh}$,
$v=(1+i\omega)/|1+i\omega|$ and $V(t)$ of modulus between $1$ and
$1.01$, argument $t$. The parameter $t$ here runs along the coil.
Put $x(t)=\operatorname{Im}V(t)$. The input phase change is
$\kappa\sqrt{1+\omega^2}\,x(t)+O(\kappa^2)$ and the log radius
change is $O(\kappa)$. Thus with
$$
   C_{j,\pm}=-jh+R_\pm(0),\qquad H_*=H_+(0),\qquad
   D=D_0/|W_0|^2
$$
the completed points on **every** preserved turn satisfy
$$
 \left(\frac{\log|W|-C_{j,\pm}}h,\frac{F(W)-H_*}{\kappa}\right)
       =(\pm x(t)/1.45,-D x(t))+o(1).                          \tag{3}
$$
The error is uniform in the window and turn. This uses (2) and
$\epsilon^3=o(\kappa)$. The two branches thus tilt in opposite
directions in these coordinates.

Take any plus and minus centers at distance at most $h$ in log
radius, with one preserved turn chosen arbitrarily at each. Their
completed images intersect. Indeed subtract (3) for the two turns,
including the center offset in the first coordinate. The limiting
linear part on the two variables $x,x'$ is
$$
                 ((x+x')/1.45,-D(x-x')) .
$$
Apply its inverse. The required two equations become $x=x_0+o(1)$
and $x'=x_0+o(1)$ with $|x_0|\le1.45/2$. On each turn take the
interval from phase $\pi/2$ to $3\pi/2$ modulo $2\pi$ inside that
turn. The endpoint values of $x$ are at least $1$ and at most
$-1$, and likewise for $x'$. Poincaré–Miranda gives equality of
both coordinates, hence an actual intersection. This argument
does not require a whole ellipse or a monotone parametrization.

Fix sufficiently small $\epsilon$ from now on. Interlace the two
lattices $C_{j,+},C_{j,-}$ toward $-\infty$, breaking ties in a
fixed order, starting far enough down that both are present.
Consecutive centers are of opposite type and at distance at most
$h$. Consequently picking **one turn per center** gives a connected
chain of completed images tending to zero. It lies strictly between
the arms in phase, away from both, and negation gives another chain
in the opposite strip. The part from a center at log radius $l$
inward has total length $O(e^l)$. Indeed the pivot moves a distance
$O(\kappa s_j)$ in one turn, the completion derivative is $O(M)$
in the normalized chart, and the resulting $O(hs_j)$ lengths sum
geometrically. Constants may depend on the fixed model.

## 6. Selecting the primitive before joining the chain

Use the primitive $f$ on the punctured example. For any target
$\zeta$ modulo $A$ and any real baseline $b_0$, choose one turn at each sufficiently deep center
so that **throughout** its selected half-turn
$$
      G=f(X)+f(Z)-f(Y)=\zeta+O(s_j^2)\pmod A,\qquad
      |G-b_0|\longrightarrow\infty.                              \tag{4}
$$
Here the first relation means distance to the target residue.
As in A301 §8, $X,Z$ each remain in a single unchanged gap for that
branch and center. Their primitive variations are $O(s_j^2)$.
Over a turn the same is true for $Y$, while over the preserved
turns its net change has magnitude at least $\pi j-O(s_j^2)$.
Sampling at the start of the selected half of every turn gives
steps $O(s_j^2)$ spanning that range up to $O(s_j^2)$. One end of
the range has distance from $b_0$ at least half its length. Choose a target
representative within one period of that end inside the range
and use the first step crossing it. This proves (4) independently
for both branches and also on negating the construction. The depth
required is uniform in the residue and the baseline.

This is a chain of **missing points**. At intersections we can change
triples. The proof makes no assertion of a connected family in
triple space at a prescribed phase.

## 7. Even a long crosscut has a controlled prefix at a hit

Choose a clean radius $2r<B<3r$ halfway between successive centers
in the log spacing of the **arm** modules. Each arm meets this
circle once. Earlier parts in the direction toward zero are outside
and later parts inside by A301 §9. Write $c,d$ for these two
points, incoming first. The portions of the arms from the initial
and final endpoints of the test back out to $c,d$ are available
in both cases of §1. Indeed all points of radius at most $r$ are
on the inner side of the clean cuts.

Make the choices (4) with $b_0=f(c)$ and $\zeta=b_0+\xi$ on both chains. For small
$r$ they both reach beyond $B$. Each contains a simple arc from
zero to the circle of radius $B$ after including its limit zero,
with interior in the disk and length $O(B)$. To see this, start at
a center just beyond $2B$ in radius and concatenate the subpaths
between successive intersections toward zero. Equation (3) keeps
the starting turn outside $B$, and the length bound gives a
continuous endpoint at zero. Traverse back to the first hit of $B$.
Erase loops, for instance by minimizing length among paths in this
compact image with those endpoints. Constant-speed parametrization,
Arzelà–Ascoli and lower semicontinuity give a minimizer, simple after
removing pauses.

The two arcs meet only at zero and together cross the disk. Their
outer ends alternate with $c,d$ on the circle, by the two phase
strips and the clean radius. The original arm portions from $c,d$
to the test endpoints miss both arcs. Therefore every test path
in §1 meets their union, by separation in the disk. Neither test
can meet zero. Let $W$ be the first hit from $a$. It is in the
open test and comes from one of the chosen turns.

Follow the incoming arm from $c$ to $a$, the test to $W$, the
simple barrier arc from $W$ out to the circle and a circular arc
back to $c$. This is a rectifiable Jordan curve. The prefix misses
both barrier arcs before the hit, the original arm misses them
entirely and the prefix is disjoint from the retained arm except
at $a$. Its signed area is bounded by $\pi B^2$. The last two
pieces have total length $O(B)$ and hence primitive $O(B^2)$.
It follows that
$$
             f(a)+\int_{\alpha[a,W]}\lambda=f(c)+O(r^2).
$$
Since $s_j\le |W|/.08$, (4) proves the first assertion. This
first-hit argument is the reason that many turns of the test
path cause no loss.

## 8. Which corners survive replacement?

In the second assertion $|W|\ge r/5$. The three old radii exceed
$(.63/.09)|W|\ge1.4r$. They are retained, since every point
discarded after a cut of radius at most $r$ has radius at most
$(1+O(\kappa))r$ by the position estimate in A301 §5. Also all
three radii are $O(r)$.

Normalize the real primitive on the capped patch to equal $f$ at
$c$. On the incoming arm it agrees with $f$. On the outgoing arm
it differs from $f$ by a single bounded constant, equal modulo
the **enclosed area** of the original curve to $O(r^2)$. Indeed the
replacement between $c,d$ has integral $O(B^2)$ by closing it along
the clean circle. The original primitive difference $f(d)-f(c)$
is the negative of the integral over the outside arc from $d$ to
$c$. Closing that arc along the clean circle gives a Jordan loop
whose signed area differs from the original signed area by
$O(B^2)$, by winding invariance outside the disk. This proves the
comparison without integrating through zero.

For an **arbitrary** period $A$ in §1 simply include this real
constant in the turn selection. On each of the two chains the
allocation of $X,Z$ to one arm and $Y$ to the other is fixed.
Subtract from both $b_0$ and $\zeta$ the corresponding correction to $G$ before
applying (4) on that chain. This is known from the full test path
before choosing a first hit. The distance from the corrected baseline in (4) controls the
absolute alternating sum up to $O(r^2)$, even if the baseline varies. The prefix estimate now gives the second assertion
with the capped primitive.

At deeper penetrations the first hit can have all three partners
inside the cuts. The comparison with retained vertices then fails.
A301 §9 exhibits actual calm tails in that range.
