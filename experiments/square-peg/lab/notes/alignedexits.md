# A329 · Following all four bends at once

Status: Proof draft

## 1. When the exits are aligned

Take a sequence as in [A325 §1](balancedcaps.md) with centers
within $o(1)$ of a square in the slot units, square sides
tending to infinity in those units, lap counts tending to
infinity and rounding diameters tending to zero in the same
units. The four bare straight slots contain no square.
Use the orientation of [A326](exitclash.md), in which the
**positive** exit attaches to $V$. Assume a common hand.
Suppose the limiting radii are the moduli of an offset square
$$
     p_j=M+i^j v,\qquad
     \min(|M|,|v|)\le .24\max(|M|,|v|).
$$
If the positive exits converge in direction to the corresponding
$p_j$ after a common rotation, the four original decorated
slots contain an old square eventually.

We first prove an intermediate sign test allowing limiting
exit directions within $10^{-30}$ radians of the stated ones.
This includes perturbations that need not tend to zero.
The resulting necessary condition is in §5.
The last step for exact alignment uses real analytic germs
only on intact turns. The unspecified smooth roundings can
be different in all four slots.

Use common rotation and scaling so that $p_j=1+i^j w$,
$|w|\le .24$. If $v$ is dominant, first apply
$P_j\mapsto i^j\overline{P_j}$ to all four sites. This
preserves the space $S$ of labeled squares including constant
tuples and interchanges the two coefficients up to conjugation.
It reverses all hands together. We may do this after subtracting
a nearby center square from the four positions. Adding it back
after undoing the transformation gives a positive square
by separation. Write $Q$ for orthogonal projection to $S^\perp$
as in [A312](limitdegree.md). In these coordinates write the
actual positions, relative to that reference square, as
$$
                       e_j+a_j g(t_j).
$$
Here $e_j$ is a center error, $a_j$ is the actual radius times
the unit direction of the positive exit and $g$ is the unit
profile on each unrounded part. At sufficiently late stages
$|e_j|, |a_j-p_j|<10^{-28}$. Take $\epsilon_j=(-1)^j$.

## 2. A signed residual on regular pieces

On the synchronized ideal profile $p_j g(t)$ the four tangent
columns of the square residual have rank three. Their kernel
is common motion and a continuous unit cokernel is
$$
             n(t)=(\epsilon_j p_j i g'(t))_j/(\|p\|\,|g'(t)|).
$$
Indeed multiplying by the alternating signs takes $S$ to
$S^\perp$, and each tangent is perpendicular to its component
of $n$. Here are inverse estimates. For real $h_j$ with
Fourier coefficients $u_k$ in the basis $(i^{jk})_j$, put
$E=\|Q((p_jh_j)_j)\|$ in Euclidean norm. The coefficients
$u_2+w u_1$ and $u_3+w u_2$ have absolute values at most
$E/2$. Since $u_3=\overline{u_1}$,
$$
              |u_2|+|u_1|\le E/.76,\qquad
              |h_j-h_k|\le 6 E.
$$
Thus after fixing $h_0=0$ the three-column inverse has norm
below 7 from Euclidean to maximum norm when $|g'|\ge .99$.

At a smooth test time prescribe $t_0=t$ and solve for
$t_1,t_2,t_3$ after projecting the residual off $n(t)$.
The remaining scalar along $n(t)$ is nonzero in the absence
of old squares. Call its sign the **reading**. On the bare
lines use $g(t)=t$. On the spirals use angular time,
with either common hand $\sigma=\pm1$. Here
$.99\le|g'|\le1.01$ and $|g''|\le 2$ by the L72 formulas.
For later use set $b=10^{-11}$. On any compact initial range
of a spiral beginning $b$ in angular time after the bend,
the projected equations have a unique solution with
$\max |t_j-t|<b/10$ at all late stages. Indeed the error
at synchronization is below $10^{-26}$, and throughout
this box the derivative differs from the ideal central
derivative by less than $10^{-8}$ in operator norm from
maximum to Euclidean norm. Subtracting the residual times
the central inverse gives a contraction into the box. The
same estimates apply to straight pieces with this margin
from a bend and to the bare segments, with $|t|\le1.05$.
The solution is continuous by uniqueness. Along each of these
intervals the reading is therefore constant under square
exclusion.

## 3. An estimate at a right angle

Transfer of this sign through a bend uses degree. First use
a unit right angle, with rays $[0,\infty)$ and
$i\sigma[0,\infty)$, travelled inward then outward.
Write $d_j$ for a position on the angle with signed time
$h_j$ from the bend at unit speed. We claim
$$
 \max |h_j|=1,\quad
 \|Q((p_jd_j)_j)\|\le10^{-6}
             \quad\Longrightarrow\quad
             \max_{j,k}|h_j-h_k|<.1 .                         \tag{1}
$$
Indeed the following sums have absolute values below
$3\cdot10^{-6}$ by orthogonality to $\epsilon p$ and
$(\epsilon_j i^j)_j$,
$$
 \sum\epsilon_j |p_j|^2d_j,\qquad
 \sum\epsilon_j |p_j|^2 R_j d_j,\qquad
                 R_j=\overline{i^j/p_j}.
$$
If both rays have points of modulus at least $.001$, the
first sum requires two adjacent indices on each ray,
one of each sign, with weights $|p_j|^2|d_j|$ equal within
$3\cdot10^{-6}$ on each pair. In cyclic order call these
pairs $X,Y$ and $Z,W$, taking the pair with a point of
modulus one first. Replace the weights at $Y,W$ by
those of $X,Z$ respectively. The second sum then has
modulus below $12\cdot10^{-6}$ since $|R_j|\le1/.76$.
But
$$
          \frac{R_Z-R_W}{R_X-R_Y}
          =-\overline{\frac{p_Xp_Y}{p_Zp_W}} .
$$
The argument of this ratio is within $4\arcsin(.24)<1$
of $\pi$. After multiplication by a quarter turn the
absolute sine exceeds $.5$. Also $|R_X-R_Y|\ge
\sqrt2/1.24^2>.9$. Projecting perpendicular to the second
pair's contribution therefore gives modulus at least
$.5\cdot .9(.76^2\cdot .001-3\cdot10^{-6})$, a contradiction.
If one ray has no point of modulus at least $.001$, set
those small entries to zero. The projected norm increases
by at most $.00248$. Apply the real estimate of §2 on the
other ray and change the entries back. This proves (1).

## 4. Passage through a bend

Use time from one bend, inward on the exit and then increasing
in angle parameter on the spiral. The two readings at times
$-b,b$ agree under square exclusion.

To prove this take a box in **rescaled** times with $h_0$
between $-1,1$ and the other three times between $-2,2$.
Physical profile times are $b h_j$. Translate out the ideal
bend $p_j g(0)$, divide by $b$, and remove the common rotation
so the entry ray is positive real. These operations preserve
the residual zero set. The ideal two-ray problem of §3 is
the resulting tangent approximation, with outward direction
replaced by the exact quarter turn.

The actual residual differs from this two-ray residual by
less than $10^{-8}$ uniformly in the box for late groups.
Indeed the center and frame errors cost at most
$10^{-26}/b$. Taylor expansion costs at most $4b$ per
unit profile by the second derivative bound. The angular
velocity vector at the bend after rotation differs from
$i\sigma$ by less than $10^{-100}$ since the radial clocks
are at least 2. The rounding errors are $o(1)/b$. The fixed
number $b$ does not change with the group. One can parametrize
each rounding inside its shrinking chart, leaving the rest
of the times unchanged. The same estimates hold in $C^1$
away from the shrinking charts with derivative errors below
$10^{-8}$, by the same Taylor bounds.

By (1) there is no zero on a lateral face even after any
perturbation of norm at most $10^{-8}$. Indeed there some
time has modulus 2 while the anchor has modulus at most 1.
On an end slice $h_0=\pm1$, any such zero must have
$|h_j-h_0|<.2$ after applying (1) with normalization by the
maximum modulus. These pieces are regular. The three
projected equations have only the solution of §2 in
this neighborhood, since the derivative bounds for the
contraction apply on this larger box as well.

Add to the actual residual $10^{-8}$ times a continuous vector
of norm at most one depending on $h_0$, equal at each end to
the rotated unit cokernel times its reading. The degree does
not change. The side faces stay clear, and at either end the
projected solution is unchanged while its scalar moves farther
from zero. Next deform the arcs linearly to the ideal right
angle, moving the two endpoint normals with the tangent vectors
of the synchronized ideal profiles in the interpolation.
For precision, the ideal profiles being interpolated here are
the unrounded L72 profiles and the two rays. At the end slices
the actual profiles differ from their synchronized ideals only
by center and frame errors. The interpolated ideal profiles
are smooth on the $.2$ neighborhoods with tangent norm above
$.99$ and second derivatives smaller than $3b$. The same
three-column estimate therefore gives a unique projected
solution there within $10^{-12}$ of synchronization, since
the rescaled center and frame errors cost less than
$10^{-26}/b$. Its scalar before adding the perturbation
has absolute value below $10^{-10}$, so the perturbed
boundary is clear. The vector field between the two ends
can always be chosen by linear interpolation.

Continue the deformation by reducing $w$ to zero, keeping
the perturbation with the two prescribed signs at the ends.
The estimates of §3 are uniform throughout. In the end slices
the unperturbed projected solution is now exactly synchronized
and has residual zero. Thus this preserves the degree too.

At $w=0$ we have the ordinary square condition on four
copies of one right angle. Smooth this common angle near
zero by a regular arc monotone in both coordinates, fixed
off a tiny neighborhood of the bend, with uniform residual
change below $10^{-8}$. For instance smooth its time
parametrization by a nonnegative symmetric mollifier of
sufficiently small support. The same boundary argument works
during interpolation. Only synchronized zeros of the
unperturbed problem remain. Indeed after reflection if
necessary, the points are totally ordered coordinatewise.
In a positive square, orient both diagonals in the direction
of this order. Their perpendicularity would force them
onto the two coordinate axes in direction. Then their common
midpoint makes two of the endpoints incomparable.

Take a perturbation along the continuously rotating normal
of the smooth profile, with scalar interpolating linearly
between the two signs. One can decrease the positive
amplitude as much as needed, since the end normals are
unchanged. Near the synchronized diagonal the projected
equations using the anchor normal give just this diagonal
by local uniqueness and compactness. The smoothed profile
is regular, so the three projected columns remain independent.
Off that neighborhood the unperturbed residual has a positive minimum. If the two
signs differed, the perturbed map for small amplitude would
therefore have just one simple zero. The three transverse
columns have rank three there and the perturbation crosses
zero with nonzero derivative along the diagonal. This gives
degree $\pm1$, contradicting degree zero in the original
box with no old square. This proves the passage assertion.

## 5. The opposite signs at equal radial clocks

Use the bare segments, from radius $1.04$ on the negative
side along them to radius $1.04$ on the positive side.
The ideal profile is straight with derivative $+1$. The
actual bare slots have no square and the projected solution
exists uniformly on that compact interval. Consequently when
the readings at the two exits are both taken **inward**, they
are opposite. Apply §§2–4 on the old modules, taking the
negative exit to the increasing-angle strand $U$ and the
positive one to $V$ read backward from its outer endpoint.
Their readings must stay opposite and each must be constant
for arbitrarily long fixed initial pieces. Extract a subsequence
fixing the two signs.

Here is the test explicitly, still allowing up to $10^{-30}$
radians of limiting angular mismatch. For any fixed radial
clock $c\ge10$ test the two initial pieces at times $c$ on
$U$ and $c-2$ on $V$. At late stages the two scalar residuals
must be strictly opposite in the fixed order above. Their
limits, taken on a subsequence with converging frames,
must vanish. Indeed in the nominally rotated frames of §6,
the testing equations differ only in the rotation of the
center errors $e_j\to0$. At zero center errors both are
identical, and the projected solution is unique and
continuous by §2. This holds for every fixed $c\ge10$.

## 6. Excluding exact limiting alignment

Return to exact limiting alignment. We show the sign test
is impossible even when the first-order separation
in these readings vanishes. Let $\sigma=\pm1$ be the common
hand. In module units after subtracting the nearby square
of reference centers write the actual centers as $e_j$ and
the radius times the unit positive-exit direction as $a_j$.
Collect the real and imaginary parts of $e_j,a_j-p_j$ into
a finite vector $\delta\to0$. For any fixed radial clock
$c\ge10$ and $|z|=1$, consider the positions
$$
      z e_j+a_j(1+f(c+u_j))\exp(i\sigma u_j),\qquad u_0=0.
$$
At $z=\exp(-i\sigma c)$ and $z=\exp(-i\sigma(c-2))$
these are respectively old $U$ and $V$ positions, after
rotating back by their nominal angles. All the arcs used
are available for late groups because the lap counts diverge.
Project off the normal with direction
$(\epsilon_j p_j i D)_j$ where
$D=f'(c)+i\sigma(1+f(c))$. Solve the three projected equations
near $u=0$ and pair the residual with this unnormalized normal.
Call the resulting real analytic germ in $\delta$ at zero
$H(c,z;\delta)$. Its sign gives exactly the reading in §2.
Real analyticity is only required on the intact turns.

Every finite Taylor coefficient in $\delta$ is a finite Laurent
polynomial in $z$ with rational functions of
$x=e^c,\ y=\exp(-100x)$ as coefficients. Indeed to impose
the projection solve the four real equations that the residual
equal a multiple of this normal, with unknowns the three angles
and that multiple. At $\delta=0$ the invertible Jacobian
has polynomial entries in $x,y$ independent of $z$. Derivatives
of $f$ are polynomials in $x,y$. Implicit differentiation
proves the assertion recursively, using $\bar z=z^{-1}$.

To control **arbitrarily high cancellations**, take in the
Noetherian local ring $A$ of real analytic germs at zero in
$\delta$ the ideal $I$ generated by all these $H$ for the two
listed choices of $z$ and all fixed $c\ge10$. Write
$\mathfrak m$ for the maximal ideal. A finite subset of
the actual evaluations generates $I$. At late stages none
of those fixed evaluations vanish. Divide by the maximum
absolute value of those generators at each stage. Pass to
a subsequence on which their normalized values converge,
at least one to a nonzero value.

Every element of $I$ now has a limiting normalized value by
writing it as an analytic combination of the generators.
This defines a nonzero real linear functional on
$I/\mathfrak m I$. It factors through a finite Taylor jet.
Indeed the descending subspaces
$$
   (I\cap(\mathfrak m^d+\mathfrak m I))/\mathfrak m I
$$
of this finite-dimensional space stabilize, and their
intersection is zero by Krull intersection in the Noetherian
local ring $A/\mathfrak m I$. Thus the functional vanishes
on $I\cap\mathfrak m^d$ for some $d$. Extend it linearly
to the whole finite jet space. Here we use the standard
Noetherianity theorem for convergent real power series
from Weierstrass division and the Krull intersection theorem.
The argument only compares finitely many derivatives and
requires no common neighborhood of convergence for the
infinitely many germs.

The limiting readings after normalization therefore have
the form
$$
   L(x,y,e^{-i\sigma c}),\qquad
   L(x,y,e^{-i\sigma(c-2)})
$$
for the **same** finite Laurent polynomial in the last
variable with rational coefficients in $x,y$. Their signs
must be weakly opposite in a fixed order for all $c\ge10$.
At least one value is nonzero. Clear denominators by
multiplying by a common positive squared denominator. The
Jacobian denominators are nonzero at every $c$. The result
is a nonzero polynomial in $x,y$ with trigonometric-polynomial
coefficients on the circle. Take its least power of $y$
and at that power its highest power of $x$. The corresponding
trigonometric polynomial is nonzero at some $z_*$. As
$c\to\infty$ along each of the two sequences making the
respective phases exactly $z_*$, that coefficient determines
the sign because $y$ decays faster than any negative power
of $x$. Thus both readings take the same strict sign, a
contradiction.

## 7. A coefficient bound from the dual pattern

Suppose $p_j=1+i^j w$ up to common multiplication,
$|w|=\rho<1$, and $\beta_j=\arg(p_{j+1}/p_j)$ satisfies
$|\beta_j-\pi/4|\le\pi/2$. Assume exact limiting alignment with $p$. If the dual-pattern clock gaps
are at most 2 then $|\pi/2-2\beta_j|\le2$, so
$\beta_j\ge-(1-\pi/4)$. Put
$L=|\Re w|+|\Im w|\ge\rho$. At an index minimizing
$\Re(i^jw)-\Im(i^jw)$ the dot and cross products on the
edge are $1-L$ and $\rho^2-L$. The cross product is
nonpositive, so the angle bound forces a positive dot product
and
$$
       (1+t)L\le \rho^2+t,\qquad t=\tan(1-\pi/4)<.23 .
$$
Thus $(1-\rho)(\rho-t)\le0$, proving $\rho\le .23$.
For $v$ dominant replace the tuple by $i^j\bar p_j$.
The edge angles are then $\pi/2-\beta_j$ and obey the
same conditions.
