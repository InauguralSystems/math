# Which lengths must occur in both roles?

Status: Proof draft

## 1. The interval

Use the notation $D,A,B,S,Y_-,L_a,\ell$ of
[L314](dualshort.md) and [L315](longprofile.md) for a
null-trace Jordan curve $\Gamma$. Write
$$
 U(s)=\min\{y\ge s:\Gamma\text{ carries a rectangle of sides }s,y\},
             \qquad 0<s\le D ,
$$
using $+\infty$ for an empty set. Compactness of vertices makes
$U$ lower semicontinuous and gives the minimum when finite.
On $(S,D]$ one has $Y_-(s)<s<U(s)$.

For $S\le a<D$ define
$$
                  R(a)=B^{-1}(\ell(a)).
$$
The inverse exists by [L313](sidestrict.md). Then $a\le R(a)<D$
and for every $a<b\le D$,
$$
 \boxed{\displaystyle
 \min\left\{B(b),\int_a^b U(s)\,ds\right\}
       \le\ell(a)\le B(b)+\int_a^b Y_-(s)\,ds .}                 \tag{1}
$$
In particular if $R(a)>a$, then
$$
 \frac{R(a)^2-a^2}{2}<\int_a^{R(a)} U(s)\,ds\le\ell(a).           \tag{2}
$$
**Every** $s\in(a,R(a)]$ occurs as the strictly shorter side
of a rectangle, including the right endpoint. If $a>S$ the
left endpoint occurs as well. By L315, every open subinterval
of $(a,R(a))$ contains a positive measure of lengths that
also occur as the strictly longer side of some other rectangle.

For example, if there is no square, take $a=0$. With
$\lambda=\lambda[|u|^2/2]$ and $m$ the least hull width,
$$
       0<\frac{A-\lambda}{m}\le R(0)<\sqrt{2\lambda}.
                                                                    \tag{3}
$$
Thus the two tests at the crossing of $B(s)$ and $s^2/2$ cannot
be sharp together in that case. More generally, at any
$a>S$ admitting no strictly longer companion we have
$\ell(a)=B(a)$. In particular this identity holds beyond
$D/\sqrt2$ by the diagonal bound.

## 2. Changing the radial derivative

Work in fixed area units as in L314. Choose a smooth function
$p(s)$ for $s>a$, equal to $s$ near $a$ and outside a compact
subset of $(a,D)$, with
$$
                        Y_-(s)<p(s)<U(s)
                         \qquad (a<s<D).
$$
Set $g(s)=0$ for $0\le s\le a$, and
$g(s)=\int_a^s p(v)\,dv$ for $s>a$. We claim
$$
                         \lambda[g]=\ell(a).                    \tag{4}
$$
The point here is that the change in value can persist all
the way to the end of the displacement range.

Choose a closed interval $I\subset(a,D)$ containing the
support of $p(s)-s$ in its interior, with left endpoint $d$.
On a fixed smooth approximation replace $L_a$ by its smooth
version $f_w$ in L314 §3, taking the smoothing so narrow that
it agrees with $L_a$ above a neighborhood of $a$ lying below
$d$. When $a=0$ use $f_w=L_0$ itself. Consider the path
$$
                 f_w+v(g-L_a),\qquad 0\le v\le1 .
$$
These are smooth nonnegative nondecreasing radial shears,
zero at the origin. At $s\in I$ their radial derivative lies
between $s$ and $p(s)$. On all sufficiently late models there
are no matches with such a derivative there. Otherwise pass
to limits of $s,v$ and the vertices. The positive derivative
would yield a forbidden companion strictly between $Y_-(s)$
and $U(s)$. At $s>\max I$ the derivative is $s$. Such a match
is also impossible on late models by the upper limit bound
$S$ on their largest square sides.

Hence all interior levels on this path on a fixed late smooth
model are attained at matches with $s<d$, by
[L311 §2](sidevariation.md). The shear is fixed there. By the
same differential relation and null-value argument as in L311 §3,
with $f_w$ in place of the quadratic, those levels lie in one
fixed null set. Adjoining $0,A$ preserves nullity. Continuity
makes the level constant. First remove the smoothing by uniform
comparison, then take the model limit as in L314 §2. This proves
(4), including the case $a=S$.

## 3. Approaching the edges of the gap

For each such $p$ the circle lower test and disk upper test
of L314 §2 and [L307 §2](sideextension.md) give
$$
              \min\{B(b),g(b)\}\le\ell(a)\le B(b)+g(b).
$$
For clarity one can approximate both extremes of the allowed
integral by smooth functions despite the possible jumps.

On $(a,D)$ take all nonnegative smooth bumps with compact
support there which are strictly below $U(s)-s$. Their pointwise
supremum is $U(s)-s$ by lower semicontinuity. A countable
family suffices by applying second countability to the open
sets where a bump exceeds a given positive rational. The
successive finite maxima increase to the claimed supremum.
Each maximum is continuous with compact support and has a
strict positive margin on a compact neighborhood of its support.
Nonnegative smoothing sufficiently close uniformly preserves
the strict bound and compact support there. Adding these smooth
functions to $s$ realizes integrals arbitrarily close to
$\int_a^b U$, or arbitrarily large in the infinite case,
by monotone convergence before smoothing. Apply the same
argument to $s-Y_-(s)$ and subtract the resulting functions
from $s$ for the other edge. This proves (1).

## 4. Endpoints and strictness

L315 (4) gives $a\le R(a)<D$ for $a>0$. At $a=0$ use the
interior bounds of [L309](sideratio.md). If $a<b<R(a)$ then
$B(b)>\ell(a)$, so (1) gives $\int_a^b U\le\ell(a)$.
Let $b$ increase to $R(a)$. The strict inequality in (2)
follows from $U(s)>s$ on this entire open interval.

Finiteness of this integral gives longer companions almost
everywhere in the interval. Approach any positive point of
its closure by such lengths. The limiting shorter side stays
positive, the longer side is at least as large, and compactness
gives a rectangle. Strict inequality of the sides holds above
$S$. This proves the stated endpoint claims. Finally
$B(s)\ge A-ms$ by L309 (6), giving (3).

No continuity of a family of these rectangles is asserted.
The inequalities leave room for distinct rectangles on the two
sides of the missing square ratio.
