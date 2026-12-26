# Two opposite side orders on one interval far above every square

Status: Proof draft

## 1. A control for the prescribed-side approach

The [Paloviita polygons of L192](../../conformal/hub/README.md) give
a quantitative limitation on combining [L277](longside.md) with
[L286](chordrange.md). There is a fixed $\eta>0$ such that on every
sufficiently late 16-gon in that family, for **every**
$$
                       (6-\eta)m<s<(6+\eta)m,
$$
there are rectangles with side pairs $(s,y_-)$ and $(s,y_+)$ where
$$
                   2m<y_-<3m,\qquad 11m<y_+<12m.                \tag{1}
$$
Each can be selected continuously over this interval, including the
vertices, with opposite clock signs for the prescribed edges in
equal time per polygon edge. The interval lies below $A/D$, yet the
largest inscribed square has side less than $41$ for all these
polygons. In particular no square in this family can have a side
bounded below by any fixed positive proportion of the shared length
or of the invariant chord length of [L287](chordmedian.md), which is
at least $4m$ by the inscribed disk of L192.

## 2. Two strict brackets

Divide all coordinates by $m$ and write $\lambda=1/m$, $S=s/m$.
Use the [vertex table](../../conformal/hub/verify_hub.py) in its given
order starting at zero. At $\lambda=0$ several vertices coincide.
We use only individual nonparallel pairs of noncollapsed edges
with **interior** clock values there. The simple polygons are at
positive $\lambda$.

Use $e=(x,y)=((1-t^2)/(1+t^2),2t/(1+t^2))$. Prescribing the
start and end edges of a chord of vector $S e$ determines its
start smoothly in $t,S,\lambda$ near each of the following tests,
by solving two linear equations. At $\lambda=0,S=6$ the three
branches have the following starts.

| Edge pair | Start | Clock sign |
|---|---|---|
| $(3,0)$ | $(-6,-6y)$ | negative |
| $(4,5)$ | $(-6x,-6)$ | positive |
| $(14,13)$ | $(-7-2y,6-6y)$ | negative |

The first two are used on $2/5\le t\le3/7$, and the last two on
$1/20\le t\le1/16$. In each case the starts and ends are in the
relative interiors by substitution. For the last branch the start
runs along the segment from $(-7,6)$ to $(-8,3)$, and the end
has height $6$ and first coordinate strictly between $-7$ and zero.
The clock signs follow from the index differences.

Subtract the two record heights in row order on the respective
intervals. The results are
$$
 \begin{split}
 h_-&=6(x-y)(x+y-1),\\
 h_+&=(7+2y-6x)x+(6y-12)y .
 \end{split}
$$
The first vanishes simply at $t=\sqrt2-1$, giving companion
$6\sqrt2-6$. The values of the second at the two ends are
$13827/160801$ and $-7629/66049$. Its angular derivative is
$$
             -7y-12x+2(x^2-y^2)+24xy<0
$$
there and throughout the second interval, since $x>0.99$ and
$0.09<y<1/8$. At the root the difference of the starts has length
strictly between $11$ and $12$, by these same estimates applied to
its coordinates $7+2y-6x,6y-12$.

Thus both roots persist as smooth functions in a neighborhood of
$(S,\lambda)=(6,0)$ by the implicit function theorem. All the
interior, clock and companion bounds stay strict. At a root equality
of the heights gives perpendicular separation of the parallel chords
as in [L282](chordcylinder.md). Scaling back gives (1).
The limiting shoelace sum is $255$ and the maximum squared distance
of the limiting vertices is $365$ directly from the table. Hence
$A/(Dm)\to255/(2\sqrt{365})>6$, so one can shrink $\eta$ as stated.
The square bound comes from the independent exact verification in
L192.

## 3. What fails

Even two continuous choices of rectangles over the entire interval
can stay in disjoint regions on opposite sides of equality. This
example concerns a sequence of different curves. The normalized
limit is not a Jordan traversal. It does not decide the behavior
as $s\downarrow0$ on one fixed Jordan curve.
