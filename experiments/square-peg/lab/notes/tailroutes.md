# A304 · A test of every route using only the kept arms

Status: Proof draft

## 1. Erasing even the turns about the tip

Take the square-free patch of [A298](calmtails.md) with tip zero,
locally rectifiable elsewhere. At any sufficiently small radius
$r>0$ take the first contacts $a,b$ from **outside** on the two
arms. The retained compact arcs $K_1,K_2$ meet the closed disk
$D=\overline B(0,r)$ just at these endpoints. Orient the traversal
from $K_1$ to $K_2$ and put $K=K_1\cup K_2$. On each retained arc
integrate $\lambda=(x\,dy-y\,dx)/2$ from its cut, giving the real
function $J$ with $J(a)=J(b)=0$.

Choose any compact connected $E\subset D$ containing $a,b$. For
example take the [shortened arms](skipreturns.md) with their join,
or project the discarded original into $D$ by nearest-point
projection. We only ask to stay close to this route. We can skip
points or change the order of visits.

**Grid estimate.** Given $0<d\le r$ there is a simple polygonal tail
$T$ with open part in the open disk, every point within $d$ of
$E$, and
$$
       \operatorname{length}(T)\le 40r^2/d,\qquad
       \sup_{w\in T}\left|\int_{T[a,w]}\lambda\right|
                       \le 20r^3/d.                            \tag{1}
$$

Take all closed grid cells of side $d/2$ meeting $E$. There are
at most $(4r/d+2)^2\le36r^2/d^2$. Their intersection graph **on
$E$** is connected, since a partition without a common point of
$E$ would separate a finite closed cover. Take a nonrepeating chain
from a cell containing $a$ to one containing $b$. Mark a point of
$E$ on each consecutive intersection. Connect the marks in order
from $a$ to $b$. Consecutive points lie in a common cell, so each
segment has length at most $d/\sqrt2$. Move internal marks into
the open disk by less than $d/20$. Each segment has length less
than $d$, stays within $d$ of $E$ and has open part in the open
disk by strict convexity. Split the walk into a finite planar graph,
splitting at overlaps too, and take a simple path in its image.
This proves the length bound. The primitive bound follows from
$|\lambda|\le r/2$ on unit vectors.

Choosing $d=r^2$ in fixed units gives relative error $o(1)$ and
$|\Phi|\le80r$ on every internal square. There is no angular
hypothesis. We have given up the lift preserved by the circular
shortcuts. The new path can have quite different mixed squares.

## 2. A quantitative obstruction involving only old data

Consider squares with some vertices in $K$ and all other vertices
in $\operatorname{int}D$. Require both kinds. Extend $J$ by zero
in $\operatorname{int}D$ and write in geometric order
$$
      J_\square=J(Q)-J(P)+J(S)-J(R).
$$
No candidate tail or primitive on a tail enters this test.

**Claim.** If this patch admits no calm tails, there is $\eta>0$
such that for every sufficiently small $r$ and **every** route
$E$ from §1 there is such a square with
$$
  |J_\square|\ge\eta/2,\qquad
  \operatorname{dist}(w,E)\le160r^3/\eta
        \quad\text{for every vertex }w\text{ in }\operatorname{int}D.
                                                               \tag{2}
$$
For a hypothetical square-free closed loop with just this exceptional
point one can take $\eta=8h$ with the $h$ of L212.

Indeed failure of calmness gives a single $\eta>0$ so that every
sufficiently small tail has a new square of absolute sum at least
$\eta$. Otherwise choose tails and suprema tending to zero together.
For the closed loop use [L327](calmtails.md). Put $d=160r^3/\eta$,
which is at most $r$ eventually, and use (1). With the capped
primitive zero at $a$, its difference from $J$ is zero on $K_1$,
the integral to $b$ on $K_2$, and a prefix integral on the open
tail. Thus the alternating sums differ by at most $80r^3/d=\eta/2$.
An internal square cannot reach the threshold, and all old squares
are excluded by hypothesis. This proves (2).

Conversely, finding routes with $r_j\to0$, $d_j\le r_j$,
$r_j^3/d_j\to0$ and $\sup |J_\square|\to0$ for the indicated mixed
configurations within $d_j$ gives calm tails. A large $J_\square$
near a particular route does not by itself give a square on it.

## 3. A barrier on disks with small nearby increments

Here is a consequence on any sequence of these cuts satisfying
$$
        \sup_{x\in K,\ |x|\le4r}|J(x)|<\eta/8.                  \tag{3}
$$
If two or more vertices are in the open disk, the side is at most
$2r$ and every vertex is within $(1+2\sqrt2)r<4r$ of zero. Thus
(2) must use **exactly one** disk vertex. Let $F_r$ consist of the
missing corners $W\in D$ of triples $X,Y,Z\in K$ with
$$
 Z-Y=i(Y-X),\qquad W=X+Z-Y,\qquad
            |J(X)+J(Z)-J(Y)|\ge\eta/2 .
$$
This set is compact. At a degenerate triple in the defining closed
conditions all points would agree at $a$ or $b$, where the sum
is zero. It misses the entire original patch by square exclusion.

Yet the closed $160r^3/\eta$ neighborhood of $F_r$ inside $D$
meets **every** compact connected route joining $a,b$. This is a
barrier from three *retained* points with a specified absolute
sum. It is the neighborhood that blocks passage. A claim about
$F_r$ itself would not follow by sending $r$ to zero, since the
sets and cuts change. If the discarded subarc stays in $D$, it
gives a specific route missing $F_r$ and forced within $160r^3/\eta$
of it.

For instance, if (3) holds with the left side tending to zero and
all right isosceles triples on the original patch with fourth corner
$W\to0$ have old radii at most $4|W|$ for all sufficiently small
nonzero $W$, a calm sequence follows. This last bound can be relaxed
to any fixed $C$ by using $\max(4,C)r$ in (3). The quantification
over **retained** triples alone suffices at the selected cuts. In
fact one may simply use the chord here. Every new square on it
either has two points on the open chord or is covered by the
triple bound.

## 4. Limits

There is a precise difference between (2) and the connected families
of [L329](triplegate.md). The old positions in (2) must survive
the cut, but the square and the choice of which vertices are old
may change with the route. Even in §3 the argument gives neither a
single connected family of triples nor exact intersection on each
route. Without (3) two or three new vertices can cooperate, so a
barrier of single missing points has not been obtained in general.
The example in [A303 §6](skipreturns.md#6-a-control-for-the-one-sided-estimate)
also shows why one cannot assume (3) from square exclusion.

Thus shortening enough to bound every internal primitive increment
is possible unconditionally. The open step is simultaneous control
of the retained contributions on the squares created by that
shortening, or a tip forcing a large actual sum even on tails that
do not obey the small prefix bound.
