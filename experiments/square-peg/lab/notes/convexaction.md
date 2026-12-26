# A convex formula for the action and the maximizing translations

Status: Proof draft

## 1. The two optimizations

Let $K$ be a planar compact convex body with interior, area $A$
and covariogram $b(u)=|K\cap(K+u)|$. For $k>0$ put
$$
   F_k(u)=b(u)+k|u|^2/2,\qquad
   r(e)=\arg\min_{s\ge0}F_k(se)\quad (|e|=1).
$$
The minimizing length is unique and positive. The actions
of [L322](sidetranslate.md) satisfy
$$
 \begin{gathered}
 \mu(v)=A-b(v),\\
 \boxed{\displaystyle
 \lambda(k)=\max_{|e|=1} F_k(r(e)e)
            = A-\min_{v\in\mathbb R^2} F_{1/k}(v).}             \tag{1}
 \end{gathered}
$$
Every minimizing $v$ on the right gives an inscribed rectangle
with consecutive side vectors $-iv/k,v$. Every maximizing
direction on the left gives one with vectors $u=r(e)e$ and
$v=iku$. This conclusion is about **all** such optimizers.

For comparison [L306](sideconvex.md) used the opposite order
of optimization on the left, minimizing in length after
maximizing in direction. That value can be strictly larger.
Section 5 exhibits an obstruction to using (1) for arbitrary
nonconvex domains.

## 2. Linear shifts

First take $K$ smooth with strictly positive boundary curvature.
For unit $e$ let $l(z)$ be the length of the slice of $K$
parallel to $e$ at height $z$ along $ie$, zero outside the
height range. Write $L_e=\max l$. As in L306 §2,
$$
 b(se)=\int (l(z)-s)_+\,dz,\qquad
 -\frac d{ds}b(se)=|\{z:l(z)>s\}|\qquad(0<s<L_e).               \tag{2}
$$
The width function is strictly concave between the extreme
heights. For $0<s<L_e$ the translated boundary intersection
$\partial K\cap(\partial K+se)$ consists of two right endpoints
at the heights solving $l(z)=s$. The spread perpendicular to
$e$ is therefore exactly the last expression in (2). For
$s>L_e$ the shift displaces $K$.

Apply L322 (2) along the ray from zero to any displacing shift
beyond $L_e$. The endpoint values of $\mu$ are zero and $A$,
and the integral of the spread is exactly $A$ by (2). The
inequalities on the two pieces of this path cut at any $s$
are thus equalities. This proves $\mu(se)=A-b(se)$.

## 3. An upper bound from a closed curve of displacements

For a fixed direction the ray function is strictly convex by
(2) and the positive quadratic. Its derivative at zero from the
right is negative and at $L_e$ positive. Thus $0<r(e)<L_e$.
The minimizers vary continuously in direction by uniqueness,
continuity of $b$ and a common compact bound. Set
$N=\max_e F_k(r(e)e)<A$. We show
$$
                            \lambda(k)\le N .                   \tag{3}
$$
Choose $N<c<A$. On the closed star
$0\le s\le r(e)$ the shift $c-ks^2/2$ is positive. On its
boundary that shift is strictly greater than $b(r(e)e)$.
By L306 §2, at each boundary displacement the vertical restriction
of $E$ is a single shifted half-open interval of length $b$.
Consequently the canonical variable translation there vanishes
as a morphism on the **entire boundary**. To check this last
step locally the two distinct chord sheets are regular graphs,
and between them $E$ is locally constant of rank one in a
single degree. The degree is locally constant along the contour,
hence constant by connectedness. Outside that degree all stalk
cohomology on the contour vanishes by the interval description.
Thus the restricted object and target are ordinary sheaves up
to the same shift, and disjoint nonzero stalk loci suffice.

The open–closed lifting argument of [L307 §2](sideextension.md)
now applies to this star in place of the disk. It constructs
a witness at $c$, giving (3).

## 4. A strip bounds the loss of overlap

For any unit $e$ let $r=r(e)$ and $y=kr$. By (2) the interval
$I=\{z:l(z)>r\}$ has length $y$. Hence
$$
                 \int_I l(z)\,dz=b(re)+ry.
$$
The area lost in translating by $v=iye$ is at least this much.
Indeed on each line parallel to $ie$ the lost length is the
minimum of the length of its slice and $y$, since the slice is
an interval. This dominates the part of the slice in the strip
of heights $I$. Integrating and subtracting $y^2/(2k)$ gives
$$
       F_k(re)\le A-b(ikre)-|ikre|^2/(2k).                       \tag{4}
$$
Take the maximum over $e$. By §2, L322 and (3),
$$
          N\le A-\min_v F_{1/k}(v)=M(k)\le\lambda(k)\le N .
$$
This proves (1) for smooth positively curved bodies.

For an arbitrary convex body take the area-normalized
approximations of L306 §3. Their covariograms converge uniformly
by the symmetric difference estimate there. Their levels for
each fixed shift converge by [L308](sidecharts.md) and L322 §2.
For every direction the slice integral in (2) still holds,
so strict convexity after adding the quadratic, and the negative
right derivative at zero, give a unique positive minimizer.
It may now be at $L_e$. The minimizers for each fixed direction
converge by uniqueness, so (4) passes to the limit too. All
the optimizations of values in (1) commute with uniform limits.
Undoing normalization preserves the formulas. Equality in L322
now gives the assertion at every minimizing $v$, and (4) takes
every maximizing $e$ to such a $v$.

## 5. A nonconvex obstruction to the ray formula

Take the closed polygon
$$
 K=\{(x,z):0\le x\le1,\ |z-f(x)|\le 1/100\},
$$
where $f$ is linear between the points
$(0,0),(1/4,1/4),(3/4,-1/4),(1,0)$.
Its diameter is at least one. In **every** direction there
is a shift of length at most $19/20$ with zero overlap.

To see this orient the direction with nonnegative horizontal
component. For slopes of modulus at most $1/4$ take the shift
with horizontal component $3/4$. Its vertical component has
modulus at most $3/16$, whereas
$f(x+3/4)-f(x)=-1/4$ on the common range. The thickness is
too small for any overlap. In the remaining directions write
$(h,w)$ for a possible difference of points with $h\ge0$.
If $h\le3/4$, its length is at most
$\sqrt{(3/4)^2+(52/100)^2}<19/20$. Otherwise
$h/4<|w|\le1-h+2/100$ by the first and last linear pieces.
Thus $h<0.816$ and $|w|<0.27$, again giving length below $19/20$.

The maximum of the ray minima is consequently bounded above by
$(19/20)^2 k/2$. But $\lambda(k)/k\to D^2/2$ as $k\downarrow0$
by [L309](sideratio.md). The ray formula fails for all sufficiently
small positive $k$ on this polygon. This example does not decide
equality in L322, whose $\mu$ is defined by a separate test.

## 6. Rational checks on convex polygons

Run from the lab directory.

```sh
python3 -B convexaction.py examples/box.json --k 1/2 --bits 16
python3 -B -m unittest test_convexaction.py
```

The [checker](../convexaction.py) takes a convex polygon under
`polygon` or `xy`, or an array of such records. It uses rational
arithmetic. On the unit box at $k=1/2$ it gives both bounds
$1/3$, with $u=(2/3,2/3)$ and $v=(-1/3,1/3)$. At $k=1$
on the $1.01$ by $1$ box in L306 the bounds coincide at
$51/100$ with $u=(1,0)$, giving the unit square.

* The program minimizes on sampled rays and uses their maximum
  as `lower`. The segment between the minimizing displacements
  on two consecutive rays meets every ray in the sector.
  The maximum of $F_k$ on this segment bounds all ray minima
  in that sector from above. Bisect on the unit diamond until
  the combined bounds have width at most $A/2^{\text{bits}}$.
  The minimizing displacements depend continuously on direction,
  so subdivision terminates by uniform continuity.
* On any nonconstant displacement segment $u+td$, use
  area-preserving coordinates in which $d$ is the first unit
  vector and height is $\det(d,p)$. At fixed height intersect
  the two horizontal intervals after shifting the second by
  $-t$. The length is the alternating sum of four positive
  parts of $t$ plus endpoint differences. These differences
  are affine between successive vertex heights of the two
  polygons. Integrating a positive part of $t+c(z)$ on each
  height interval yields a linear positive part for constant
  $c$, otherwise a difference of squared positive parts divided
  by twice its slope. This gives exact extrema by checking
  breakpoints and interior stationary values.
* For the displacement $u$ realizing `lower`, the score at
  $v=iku$ is computed independently by polygon clipping. By
  (4) and (1), `lower` is at most `translation_score`, which is
  at most `upper`. When the score reaches the upper bound, the
  program finds four corners by clipping each starting edge
  against the three shifted polygons and checking the endpoints
  of the retained segment. An interior point of the segment on
  a supporting line forces the entire segment onto that line.
  Thus endpoints suffice. Otherwise `corners` is null and the
  score alone makes no assertion about that particular rectangle.
