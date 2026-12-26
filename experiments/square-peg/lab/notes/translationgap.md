# The translation bound can be strict at the square ratio

Status: Proof draft

## 1. A polygon with two long arms

Take the closed disk $K$ with the following positively oriented
polygonal boundary, in the order written.
$$
 (0,0),\ (8,0),\ (8,1),\ (3,1),\ (1,19/20),\ (1,8),\ (0,8).
$$
Let $A=299/20$ be its area. For the actions of
[L322](sidetranslate.md),
$$
        M(1)=A-1<\lambda(1).                                    \tag{1}
$$
Strict inequality holds also for all sufficiently close positive
traversals by null-trace Jordan curves, including smooth ones.
Thus even at the square ratio the convex equality of
[L323](convexaction.md) cannot be universal.

The proof of (1) needs no enumeration. A separate rational
calculation in §4 gives
$$
              \lambda(1)=1091/78,\qquad
              \lambda(1)-M(1)=29/780.                           \tag{2}
$$
There are many inscribed squares. For example the whole unit
square at either far end has its corners on the boundary.

## 2. The optimizing translations

Minimize
$$
 T(v)= A-\mu_K(v)+|v|^2/2,\qquad v=(x,y).
$$
By [L324](sidenested.md) the first term $A-\mu_K(v)$ is
nonnegative and vanishes for $v=(1,1)$. Indeed the open
domain has positive coordinates and lies in the union of
$x<1$ and $y<1$, whereas its translate lies in $x>1,y>1$.
So the minimum is at most one.

Suppose $T(v)\le1$. Then $|v|\le\sqrt2$. Write
$$
               q=\max\{0,1-|x|,1-|y|\}.
$$
The domain contains the open rectangles $(3,8)\times(0,1)$
and $(0,1)\times(0,8)$. Intersect either with its translate.
Each nonempty intersection belongs to a single component of
the open overlap. Thus by L324 (2),
$$
 \begin{aligned}
 A-\mu_K(v)
 &\ge\max\{(5-|x|)(1-|y|)_+,\ (8-|y|)(1-|x|)_+\}\\
 &\ge(5-\sqrt2)q.
 \end{aligned}
$$
Also $|v|^2/2\ge(1-q)^2$. Consequently
$$
                   T(v)\ge1+(3-\sqrt2)q+q^2 .
$$
We need $q=0$ and $|x|=|y|=1$. The mixed signs are impossible
at a minimum. For $(1,-1)$ the intersection contains
$(1,2)\times(0,1/2)$, and for the opposite vector simply
translate this overlap back. Thus the only minimizers are
$(1,1)$ and $(-1,-1)$, both with value one.

## 3. The missing square orientation

A square with one of those vectors as a side has, starting
from the lowest corner, vertices
$$
          (p,q),\ (p+1,q+1),\ (p,q+2),\ (p-1,q+1).
$$
Containment of the four points in $K$ implies $p\ge1$ and
$q\ge0$. The top point requires $p\le1$, and the right point
requires $q\le0$. Thus $p=1$, $q=0$. But the right point
$(2,1)$ lies strictly above the sloping edge. Such a square
cannot even have all four corners in the closed disk.
Equality in L322 would require this square, proving (1).

For a sequence of null-trace Jordan traversals converging to
this one, the quadratic and fixed linear levels converge by
[L308](sidecharts.md) and L322 §2. One can also see this by
choosing for each traversal a smooth approximation with
arbitrarily small traversal and level errors for the fixed
test. The limiting area is the polygon area. The linear levels
are uniformly Lipschitz with the diameter bound, so convergence
is uniform on compact sets of translations. All maximizing
translations stay in a common compact set since the areas are
bounded and $\mu(0)=0$. Thus $M(1)$ converges too, and the
strict gap persists.

## 4. Measuring the gap by rational enumeration

Run the [directed action checker](../directed.py) and its test
on the [seven vertices](../examples/translation-gap.json) in
the lab directory.

```sh
python3 -B directed.py examples/translation-gap.json
python3 -B -m unittest test_directed.DirectedTest.test_translation_gap
```

L308 §§5–6 gives an exact real action on the polygon. The
checker enumerates the connected families and isolated squares
by the linear edge equations of [L209](squarephase.md) and
reports both readings for each. All five rows have one positive
clock lap, so taking area minus the reading exchanges the two
readings. The rows, with sample squared side for identification,
are as follows.

| Squared side at sample | Smaller reading | Larger reading |
| ---: | ---: | ---: |
| $1444/1521$ | $361/780$ | $565/39$ |
| $1$ | $149/20$ | $15/2$ |
| $2965/1521$ | $751/780$ | $1091/78$ |
| $1$ (family) | $1/2$ | $289/20$ |
| $1$ (family) | $1/2$ | $289/20$ |

A disk centered at $(r,r)$ of radius $r=57/100$ lies in $K$.
In fact it misses the quadrant $x\ge1,y\ge19/20$, since
$(1-r)^2+(19/20-r)^2>r^2$. Within the disk's bounding box
the only possible missing points above the sloped edge are
in this quadrant. L324 (4) and $\pi>31/10$ therefore give
$$
                  1/2 < \pi r^2/2\le A-\lambda(1)\le1 .
$$
Only $751/780$ is available, giving (2). The numerical
identification uses the enumeration. The obstruction in §§2–3
is independent of that calculation.
