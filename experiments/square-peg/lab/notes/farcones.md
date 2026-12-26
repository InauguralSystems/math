# A rotating direction and the two far corners

Status: Proof draft

## 1. A square test inside the actual domain

Let $\Gamma$ be a positive Jordan curve with bounded open domain
$\Omega$. Take a continuous loop
$$
             z\longmapsto (O_z,d_z)\in \Omega\times S^1
$$
such that the unit direction $d_z$ has nonzero winding. The point
$O_z$ can stay fixed. Write $r_z=\operatorname{dist}(O_z,\Gamma)$
and $r=\min_z r_z>0$. Use either $E=\Omega$ or $E=\Gamma$.

For each $z$ keep the points $P\in E$ satisfying
$$
 \left|P-O_z\right|>(1+\sqrt2)r_z,\qquad
 \angle(P-O_z,d_z)<\pi/8.                                        \tag{1}
$$
Here the angle is the smaller unsigned angle.

**If at every $z$ the span of these points in the direction $i d_z$
is at most $(1+1/\sqrt2)r_z$, there is an inscribed square of side
at least $\sqrt2 r$ in positive cyclic order, with all four corners
good.** Take span zero for an empty set. It even suffices to test
the transverse separation of pairs on rays making equal angles
on opposite sides of $d_z$.

This permits long, thin parts of the domain in many directions.
It also permits a different viewpoint in each direction. The
clearance $r_z$ is measured in the actual domain. As in
[L175](fourgood.md), good means that the three directions at a
corner lift through the punctured closed Jordan disk into an
interval shorter than $\pi$. The four tests persist locally on
genuine inscribed rectangles and give the positive order by
[L174 §6](sidefan.md).

## 2. Appending a direction to the observer degree

Suppose there is no such square. Use positive period-one clocks
and signed distance $\delta$ positive inside. Put
$$
 \begin{gathered}
 V=\gamma(b),\qquad R=\gamma(b+g),\qquad R-V=y e,\qquad n=-i e,\\
 x=(1+t)y,\qquad S=V+xn,\qquad Q=R+xn,
              \qquad 0<g<1,\quad t>0 .
 \end{gathered}
$$
Start with a constant observer $O$ on the given loop of observers.
On the all-good selection the degree of
$$
      \left(\delta(S),\delta(Q),
                   \arg\frac{V-O}{R-O}\right)
         \quad\text{at }(0,0,\pi)\text{ in }(b,g,t)               \tag{2}
$$
is odd. The last output is a circle coordinate. Indeed no all-good
square can contain $O$ even on its boundary, since a point in a
square has some vertex within half a diagonal. Apply
[L176 §1](observerbase.md). In its incidence equation
$(1-u)R+uV=O$, the coordinate along $e$ solves uniquely for $u$
with derivative $-y$, and the perpendicular coordinate is zero.
Near a hit with $0<u<1$ the latter equation is equivalent to the
angle in (2) being $\pi$, up to a fixed local sign. This also
follows by taking the determinant of $R-O,V-O$. Thus the degree
is the same up to sign by elimination.

Move the target angle continuously to $5\pi/4$. Throughout the move,
writing $v=|V-O|$, $w=|R-O|$, one has
$$
                 y^2\ge v^2+w^2+\sqrt2 vw\ge(2+\sqrt2)r^2 .      \tag{3}
$$
There is no all-good square on the $t=0$ face. This lower bound
also keeps $g$ off its ends, and on the distance zeros the diameter
bounds $t$ above. Thus continuation preserves the degree, using
isolation by the four good tests.

At this final angle let $B$ be the unit vector bisecting the
directions from $O$ to $S,Q$ on their shorter angular arc. Section 3
verifies that both vectors are nonzero and separated by less than
$\pi/4$, even without the first two distance equations. Append $z$
as a variable and the output $d_z/B$ with target $1$. For a constant
observer the signed degree is multiplied by the winding of $d$
up to sign. Indeed near each isolated regularized solution of (2)
the factor in $z$ is a rotation of $d_z$. One may regularize (2)
in its isolating neighborhood first, and freeze $B$ locally at
each root for the product calculation. Thus the degree is nonzero,
including for even nonzero winding.

Now move $O$ to $O_z$. Choose $r'<r$ so close that
$\sqrt{2+\sqrt2}\,r'>\sqrt2 r$. The loop contracts to our starting
point inside its component of $\{\delta>r'\}$ by
[L177 §4](movingdisk.md). Indeed each Jordan loop there fills
inside the component. A point in its interior too close to the
trace would have a short segment to the trace crossing the loop.
Along the reversed contraction, (3) with $r'$ in place of $r$
gives the same compactness and square exclusion. The nonzero
degree persists.

For $E=\Gamma$ take an actual hit. For $E=\Omega$ perturb the
first two target values to the same sufficiently small positive
number in an isolating neighborhood compactly contained in the
open parameter range. A hit still exists with the two angular
conditions unchanged. Now $S,Q$ belong to $\Omega$. No good
tests at the perturbed target are required.

## 3. The separation in the cone

At a hit with angle $5\pi/4$ use coordinates relative to $O_z$
and write
$$
               V=pn-ae,\qquad R=pn+be,\qquad a+b=y .
$$
The determinant and dot product of $R,V$ are $-py,-ab+p^2$.
The angle gives $p>0$ and $ab-p^2=py$, hence $a,b>0$.
Using (3) at equality in its first comparison and $py=vw/\sqrt2$
as in [L178 (5)](contactlift.md), we obtain
$$
    |S|^2=v^2+x^2+2px>(\sqrt2 v+w)^2,\qquad
    |Q|>\sqrt2 w+v .
$$
In particular both distances exceed $(1+\sqrt2)r_z$. Their
directions straddle $n$. The dot product exceeds the magnitude
of the determinant since
$$
        (p+x)^2-ab-y(p+x)=(x-y)(x+2p)>0 .
$$
Thus the angle is strictly less than $\pi/4$ as asserted. The
bisector is $d_z$, so both points pass (1) with equal angular
offsets, and $\angle(n,d_z)<\pi/8$. Their transverse separation is
$$
       |(Q-S)\cdot i d_z|>y\cos(\pi/8)
                              \ge(1+1/\sqrt2)r_z .
$$
This contradicts the proposed bound. The strict inequality uses
$x>y$ and the fact that $n$ is between the two rays.

The same argument allows another test using **parallel sections**.
In §2 keep the target angle $\pi$ and use $n$ in place of $B$.
Then for some $z$ and some $a,b\ge r_z$, $x>a+b$, both points
$$
               O_z+x d_z-a i d_z,\qquad O_z+x d_z+b i d_z         \tag{4}
$$
belong to $E$. For this version $V-O_z=-ae$ and $R-O_z=be$.
Excluding (4) for all $z$ therefore also certifies a square of
the stated size. The two tests can give different obstructions
to a proposed loop.

## 4. A disk with seven narrow arms

Take the closed unit disk together with seven closed strips
$$
 \{t u_j+v i u_j:0\le t\le20,\ |v|\le1/20\},
               \qquad u_j=\exp(2\pi i j/7),\quad 0\le j<7 .
$$
The strips outside the disk are disjoint and each replaces a
single boundary arc by a polygonal excursion. This is a closed
Jordan disk. Take $O=0$, $r=1$, and rotate $d$ once.

Beyond radius $1+\sqrt2$ each strip has directions within
$\eta=\arctan(1/40)$ of its axis, since the axial coordinate
exceeds two. Distinct strips have angular gap at least
$2\pi/7-2\eta>\pi/4$. Hence a proposed symmetric pair from §1
must lie in a single strip, and its bisector $d$ lies within
$\eta$ of that axis. Each ray is within $\eta$ of the bisector.
The transverse separation relative to $d$ is therefore at most
$2\sqrt{20^2+1/400}\sin\eta<1.01$, less than $1+1/\sqrt2$.
The square bound is $\sqrt2$.

The directional width of [L294](hullwidth.md) is strictly below
one here. The convex hull contains the regular heptagon of
circumradius $20$, hence a disk of radius $20\cos(\pi/7)$.
Its square-vector body therefore contains the disk of radius
$20\sqrt2\cos(\pi/7)>10\sqrt6$. Every invariant continuum of
ordered pairs projects onto the entire boundary, since otherwise
one could cut the clock at an omitted point and use the strict
order there to split the continuum. It has a pair with one point
at radius one, and its other point has radius less than $21$.
Thus $w_H\le22/(10\sqrt6)<1$.

For a general domain there is no construction here of an observer
loop that avoids all the indicated pairs. A failure of either test
does not exclude squares.
