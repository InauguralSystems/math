# Equality in the circle bounds determines a rectangle side

Status: Proof draft

## 1. Two equality tests

Let $\Gamma$ be a Jordan curve of trace area zero, diameter $D$ and
enclosed area $A$. Write $B$ for the chord lifetime and $\lambda(k)$
for the directed level of [L309](sideratio.md). Fix $k>0$ and put
$q(t)=kt^2/2$. At any $0<r\le D$, either equality
$$
  \lambda(k)=B(r)+q(r)
   \qquad\text{or}\qquad
  \lambda(k)=\min\{B(r),q(r)\}                                 \tag{1}
$$
forces a rectangle on $\Gamma$ of sides **$r,kr$**. In particular
the upper equality at $k=1$ forces a square of side exactly $r$.
The upper test works separately at each length attaining the bound,
even when the minimum has several minimizers. It requires no
multiplicity hypothesis at a death in [L305](sidemin.md).

For the lower equality the only possible length is the unique
crossing $r_*$ of $B$ and $q$. Indeed $B$ is continuous and strictly
decreasing from $A$ to zero by [L313](sidestrict.md). The minimum
of those two functions increases strictly up to the crossing and
decreases strictly thereafter. Apply the lower bound of L309 at
$r_*$ to see that equality anywhere requires $r=r_*$.

## 2. A radial change at a missing length

Suppose a rectangle with those sides is absent at $r$. There is a
closed interval $I$ about $r$ in $(0,\infty)$ on which the same
absence holds at ratio $k$. Otherwise a sequence of rectangles
with first side tending to $r$ would have a convergent subsequence
giving the excluded rectangle. Choose a smooth bump $0\le\chi\le1$
supported in the interior of $I$, with $\chi(r)=1$. For sufficiently
small $\epsilon>0$ both profiles
$$
                     g_\pm(t)=q(t)\pm\epsilon\chi(t)
$$
are nonnegative and increasing. For example it suffices to take
$\epsilon\|\chi'\|_\infty<k\min I$ for monotonicity.

Both changes leave the directed level fixed. For $k=1$ this is
[L311](sidevariation.md). Here is the argument at any $k$. Interpolate
with $g_v=q\pm v\epsilon\chi$ for $0\le v\le1$. On smooth models,
a matched displacement of length $t\in I$ would give a rectangle
of sides $t,g_v'(t)$ by [L314 §2](dualshort.md). Such matches are
absent uniformly for small $\epsilon$ on late models. Failure would
give $\epsilon_j\downarrow0$, models tending to the curve and a
subsequence with $t_j\to t\in I$ and $g_{v_j}'(t_j)\to kt>0$,
contradicting the choice of $I$. The model level is Lipschitz in
$v$ and its derivative almost everywhere is zero. Indeed the
parameter derivative at a match outside $I$ is zero, and endpoint
levels have derivative zero wherever differentiable in the open
parameter interval. Integrate on each model before passing to the
limit. No selection of a continuous path of rectangles is used.

Both profiles satisfy the disk and circle comparisons below.
$$
              \min\{B(s),g_\pm(s)\}\le \lambda[g_\pm]
                                 \le B(s)+g_\pm(s).              \tag{2}
$$
For the first use [L314 (4)](dualshort.md). For the second,
on the disk of radius $s$ one has $g_\pm(t)\le g_\pm(s)$.
Any shift $c>B_j(s)+g_\pm(s)$ below the model area therefore
gives a nonnegative translation on the disk vanishing as a
morphism on its boundary. Lift from the open disk as in
[L307 §2](sideextension.md). The bound is automatic if the right
side reaches the area. Pass to the limit as in [L308](sidecharts.md).

At the upper equality, (2) for the negative bump gives
$$
            \lambda(k)=\lambda[g_-]\le\lambda(k)-\epsilon .
$$
At the lower equality $g_+(r)>\lambda(k)$. At $s<r$ sufficiently
close, $g_+(s)>\lambda(k)$ by continuity and $B(s)>\lambda(k)$
by strict decrease. This contradicts the other half of (2).

The upper proof also applies to the exterior sequence of
[L302 §2](exteriorchord.md) for traces of positive area, using
**that sequence's** limiting shear level and lifetime. The levels
are Cauchy by the interleaving comparison of L307 §2, which only
uses time translation and the central test on the smooth models.
The compactness and speed proofs apply unchanged. The strict decrease
used for the lower equality has only been invoked for null traces.

## 3. Controls

On the unit circle $B(s)=2\arccos(s/2)-(s/2)\sqrt{4-s^2}$ by
[L306](sideconvex.md). Every rectangle of ratio $k$ has first
side $r=2/\sqrt{1+k^2}$. Its two forward arcs on that side
each subtend $2\arctan(1/k)$, so the directed level is
$2\arctan k$ by the smooth selection in L309. Substitution gives
$B(r)+q(r)=2\arctan k$. At $k=1$ the contact is at $\sqrt2$.

In contrast, take the $1$ by $a$ box of L306 with
$1<a\le109/100$. Horizontal overlap gives
$$
       B(s)+s^2/2\ge a-1/2+(s-1)^2/2.
$$
At $s=1$ diagonal overlap is $(a-1/\sqrt2)(1-1/\sqrt2)>a-1$,
since $2(a+1)^2<9$. Compactness therefore puts the minimum
strictly above $a-1/2$. Yet [L307 §4](sideextension.md) and
[L308 §5](sidecharts.md) give only $1/2$ and $a-1/2$ as possible
square readings. The box has squares. Equality is a sufficient
test and cannot simply be assumed for every curve.

[sidebounds.py](../sidebounds.py) evaluates the two bounds for exact
rational inputs. [The regressions](../test_circleequality.py) compare the circle law
with the disk overlap, check the strict box gap against the polygon
action solver, and distinguish the two bump signs. They test the
scalar comparisons and examples. They do not compute a sheaf morphism.
