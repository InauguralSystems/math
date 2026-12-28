# A324 · A circle of possible fourth corners

Status: Proof draft

## 1. A classification with fixed sites

Suppose a moving corner $W$ is constrained to a circle. Of
the other three, two are on prescribed circles and the third
is on another prescribed circle or straight line. All circles
have positive radii. Assume that **infinitely many distinct**
$W$ are possible. We include collapsed squares in the algebra.
This also works for offsets from any reference square, since
the two square equations are linear.

Then the following description works except at finitely many
positions of $W$. There can be two families. Parametrize its circle as $W=c_W+r_W z$,
$|z|=1$. At every **moving** circle site the point has the form
$$
                     p_j=c_j+q_j z,\qquad |q_j|=r_j.            \tag{1}
$$
Here $c_j,r_j$ are the prescribed center and radius. At most
one site can be fixed. It can lie on a circle or a line, and
a line site is always fixed. Use the fixed point itself for
$c_j$ and put $q_j=0$ there. Both tuples $(c_j)$ and $(q_j)$
are themselves oriented squares, allowing constant tuples.

In particular four moving sites require the center equations
**and** $r_X^2+r_Z^2=r_Y^2+r_W^2$. The offset square can either
translate the four centers by the same amount or rotate with
the parameter. With a fixed site the other three radii in order
from it must be $r,\sqrt2 r,r$. The orientation of the line
plays no role in this necessity. Conversely any such pair
of square tuples in (1) gives completions around the entire
circle, subject to the actual pieces of the tracks available.
Radii alone do not specify those tuples.

## 2. Solve for the side vector

In counterclockwise order $X,Y,Z,W$ put
$$
 X=W+u,\qquad Y=W+(1+i)u,\qquad Z=W+iu .
$$
Denote the three coefficients of $u$ by $v_j$. Each circle
constraint becomes
$$
                 |u-A_j(z)|=\rho_j,\qquad
 A_j(z)=\frac{c_j-c_W}{v_j}-\frac{r_W}{v_j}z,\qquad
 \rho_j=\frac{r_j}{|v_j|}.                                    \tag{2}
$$
On the parameter circle, conjugation replaces $z$ by $1/z$.
Subtracting two squared constraints gives a real linear
equation in $u$, with Laurent polynomial coefficients. With
three circles in (2) there are two differences. With two,
the line supplies the second equation, with fixed nonzero
normal. Its determinant with the first equation cannot vanish
identically, as the difference of centers describes a genuine
circle. Thus except for the case treated next, the determinant
has only finitely many zeros. Cramer's rule gives a rational
$u(z)$ at every other solution.

**Identically collinear centers.** This case is essential.
The first attempt assumed the three coefficients $-r_W/v_j$
were noncollinear. In fact, after division by $r_W$, they are
$-1,(-1+i)/2,i$. The middle one is exactly the midpoint.
In particular $A_Y-(A_X+A_Z)/2$ is constant. If the three
centers are collinear at all angles, this constant is parallel
to $A_X-A_Z$ whenever the latter is nonzero. Since that
difference ranges over a genuine circle, the constant is zero.

The parallelogram identity in (2) now gives
$$
    \rho_X^2+\rho_Z^2-2\rho_Y^2=\tfrac12|A_X-A_Z|^2 .
$$
For this to hold at infinitely many angles, the circle
described by $A_X-A_Z$ must be centered at zero. Thus all
$A_j$ have the same constant term $a$. Substituting
$u=a+bz$ reduces (2) to three fixed circles for $b$ with
distinct centers $-r_W/v_j$. There are at most two choices.
Each gives (1) since $c_j=c_W+v_j a$. Both choices really
occur for equal unit radii and all centers zero. Take $a=0$,
$W=z$ and either $b=0$ or $b=i-1$, giving respectively
translation and rotation. One can add a fixed large square to
make the actual squares positive throughout on both branches.

## 3. The rational solution rotates

Each rational point $p_j=W+v_j u$ satisfies its track equation
identically on the unit circle because it does so infinitely
often. For a circle put $F_j=p_j-c_j$. As rational identities,
$$
                  F_j(z)\overline{F_j(1/\bar z)}=r_j^2 .
$$
Consequently a pole forces a zero of the same order at its
reflected point. In particular there are no poles on the unit
circle. A line-valued rational function, after a fixed change
of coordinates taking the line to the real axis, equals its
reflected conjugate. Its poles come in reflected pairs.

At a nonzero finite pole of $u$, all three positions have the
same pole order, since $W$ is regular. In the line case this
would force poles at the reflected point as well, impossible
for the two circle positions. For three circles, suppose
there is such a pole and write $z_*$ for its reflected point.
Then $X,Y,Z$ all equal their centers at $z_*$. In particular
the triple equation
$$
             X-(1-i)Y-iZ=0
$$
holds for the centers and so for the three $F_j$. Any quotient
of two $F_j$ has neither zeros nor poles away from zero and
infinity, by the common poles and the reflection identity.
Each quotient is therefore a constant times a power of $z$.
In the triple equation divide by one of the $F_j$. The three
nonzero monomials can sum identically to zero only if their
exponents agree. So all three $F_j$ are constant multiples
of one another. But then $W-W(z_*)=F_X+F_Z-F_Y$ is a nonzero
multiple of one of them and has a finite pole, impossible.

Thus every circle function $F_j$ is itself a single monomial
by reflection. Use any two circle sites among $X,Y,Z$.
The point $W$ is a linear combination of them with both
coefficients nonzero, by eliminating $u$. Comparison with
$c_W+r_Wz$ forces each exponent to be zero or one, with
at least one equal to one. All remaining positions are then
affine in $z$, and an affine function on the circle with
values in a line is constant. Two fixed sites would determine
the entire square. Comparing coefficients proves (1) and
the two square conditions. If one offset vanishes then the
other three form a square with zero, giving the stated ratio.

## 4. A shallow third strand cannot follow continuously

Keep the $W$ circle and two of the other circle sites. Let
the remaining position $p$ lie on a fixed intact L72 spiral,
translated, rotated, rescaled and possibly reflected. If
uncountably many $W$ are possible, one **fixed** point of
this spiral works for infinitely many of them. Apply §1 with
a line through that point. The family with that point fixed
must be of the three-radius type.

Here is why the spiral cannot supply uncountably many different
positions. The two equations (2) give $u$ by intersection of
two circles. Their centers agree for at most one $z$. Else,
with $D=A_2-A_1$, write
$$
 u=A_1+(h+i k)D,\qquad
 h=\frac{\rho_1^2-\rho_2^2+|D|^2}{2|D|^2},\qquad
 k^2=\rho_1^2/|D|^2-h^2.
$$
Use a rational parameter for the unit circle omitting one
point. The two real coordinates of $p$ are each of the form
$L+Mk$ with $L,M,k^2$ rational in that parameter. They satisfy
one nonzero polynomial relation over the reals. Indeed after
reducing powers of $k$, the monomials of degree at most $n$
in the two coordinates have, over a common denominator, two
polynomial coefficients of degrees $O(n)$. One can take the
product of the fixed denominators to power $2n$. The number of
monomials grows quadratically, hence they are linearly dependent
for large $n$.

No nonzero polynomial vanishes identically on an interval of
the spiral. Undo the similarity. Analytic continuation in the
real time $t$ would give vanishing for all large $t$. At each
fixed direction the infinitely many distinct radii at times
separated by $2\pi$ would force vanishing along the entire
ray, hence on the plane. The intersection with the polynomial
zero set is therefore countable by isolated zeros. This proves
the assertion, also for a countable union of such pieces.

## 5. Applying the classification to deep caps

In [A320](capbarrier.md) one can move the start of the test
strip out by a whole number of turns increasing to infinity.
At each stage the menu and interval are still finite. Choose
the threshold last, with at least two turns of reserve beyond
the strip and its two banks. All estimates and the choice of
an obstructed slot in §3 of that note still apply. In units of
its own radius, after removal of its frame angle, the cap hits
now limit to the **unit circle**. For example include successively
finer meshes of radial caps over one whole turn. Under failure
of turn-calm tails the very same slot has witnesses for all
those choices at a given stage. Every direction occurs in
subsequential limits along the sequence of these slots.

Here is one precise use. Suppose the witnesses have the
two partners of [A319 §5](strandcaps.md), and, on one common
subsequence, their limits can be read in a **countable list**
of the following charts.

* Subtract a reference square and use the cap scale at every
  corner. The cap and the two deep positions have fixed limiting
  circles of positive finite radius. This holds for fixed
  converging center and radius data on intact deep turns, also
  at terminal roundings of relative diameter tending to zero.
* The remaining position is on a fixed circle, line, intact
  spiral or at a fixed point in the chart. Keep the first
  direction coordinate common, or use a fixed rotation or
  reflection for each chart.

Then some chart carries uncountably many first directions.
The only possibilities there are four moving circular sites
with square centers and balanced squared radii, or three
rotating about a fixed fourth point. This inference allows
switches between triples. In the latter case, if the three
moving sites are distinct coils as in [A322 §2](fixedcornercaps.md)
and the fixed position is approached on the old patch, the
fourth parameter must be $o(\mu)$ by §4 there. Here $\mu$
is the smaller rotating radius in physical units.

The chart hypothesis matters. In the size ordering the deep
radii exceed the cap radius but their ratios to it need not
be bounded above. Nor have we confined the partners to bounded
offsets from countably many reference squares along a common
subsequence. Arbitrary smoothed joins at a fixed relative scale
are another issue. This calculation does not turn a continuum
of limiting positions into one triple of actual strands.
