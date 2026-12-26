# Near-squares with large signed areas on the original trace

Status: Proof draft

## 1. A simultaneous geometric requirement

Suppose a Jordan curve $\Gamma$ of diameter $D$ and enclosed area $A$
has no square of positive side. Then $\Gamma$ has area zero by continuity
of translations in area. Let $\sigma>0$ be as in [L209](squarephase.md).

For every sufficiently small $\rho>0$ there are a square of side
$b>0$ and four **distinct points of the original curve** within
$2\rho$ of its respective vertices. Label the points $P,Q,R,S$ by
the counterclockwise geometric order of the square. The clock order
is unrestricted. They can be chosen with $b\to0$ and with a single
short clock interval of image diameter $d\to0$ containing all four.
Moreover
$$
                         \rho/b\longrightarrow0 .               \tag{1}
$$

For any pair $U,V$ of these points use the subarc $C_{UV}$ between
them in this short interval, oriented from $U$ to $V$. Close it by
the straight chord back to $U$. Its winding is absolutely integrable.
Write $H(U,V)$ for its signed integral over the plane, and
$\|x\|_T=\operatorname{dist}(x,T\mathbb Z)$. Use as period
$T$ the area of the inner contour chosen in §2, so $T\to A$.
The same number $\sigma$ works for both sums
$$
 \frac1T\|H(P,Q)+H(R,S)\|_T,\qquad
 \frac1T\|H(Q,R)+H(S,P)\|_T
                      \ \longrightarrow\ \sigma .             \tag{2}
$$

In fact for $h=\sigma A/16$ one of the following holds.

* For one vertex all three pairs joining it to the other vertices
  have $|H(U,V)|\ge h$.
* All four side pairs have $|H(U,V)|\ge h$.

Call these the indicated pairs. For each of them, writing
$K_{UV}=\operatorname{conv} C_{UV}$, one has
$$
 \#\big((U,V)\cap C_{UV}\big)\ \ge\ h/|K_{UV}|-1 ,             \tag{3}
$$
where $(U,V)$ denotes the open straight segment and $|K|$ denotes
planar area. Both the interior and exterior intrinsic distances
between these same points diverge. More quantitatively, in the
notation of [L61](gates.md) they satisfy
$$
       w(C_{UV})\min(D_+(U,V),D_-(U,V))\ \ge\ h                \tag{4}
$$
for sufficiently small $\rho$, where $w$ is minimum width and
the distances use limits from within each domain. These statements
do not require that the compared arcs be disjoint.

## 2. A packing bound on the approximating curve

Use [L51 §2](depth.md) with a maximal $\rho/2$-separated subset
of $\Gamma$ as the finite net. The interiors of disks of any common
radius $r\in(\rho,2\rho)$ about the net cover $\Gamma$. Avoid the
finite tangency and triple-point exceptions of L51. Use the positively
oriented piecewise circular contour $P_r$ of the uncovered component
at a fixed interior point. We use lower case $r$ for disk radius,
reserving $R$ for a corner. These contours converge as traversals by
L51, and transversality gives the corner condition of L209.

Take a square on $P_r$ as in L209 with phase distance approaching
$\sigma A$. This works throughout the limit $\rho\downarrow0$
by the sequential criterion. If the closest attainable phase stayed
away on a sequence, that sequence would contradict L209. All squares
on these contours must shrink by compactness and square exclusion
on $\Gamma$. Their four clocks cluster by uniform convergence to an
embedding. Let $d'$ be the diameter of the image of a shortest clock
interval containing the four clocks on the contour, so $d'\to0$.

Here is an elementary bound used on both curves. A simple subarc
with chord-closed integrable winding and $k$ distinct intersections
of its interior with the open closing segment has absolute signed
area at most
$$
                 (k+1)|\operatorname{conv}(\text{arc})|.         \tag{5}
$$
For finite $k$ split at all those points in traversal order. Each
piece closed by its own chord is a simple loop, since its open arc
misses the original segment. All return chords lie on that segment,
and the windings add off the traces. The constant unit index in
absolute value on each bounded domain gives (5) for the null traces
used here. Infinite intersection gives no bound. An arc with zero
hull area has zero winding.

For a square side of length $b$ on $P_r$ only circles centered in
the $r$-neighborhood of that side can meet it. The disjoint open
disks of radius $\rho/4$ about their centers lie in a tube of radius
$9\rho/4$. The number of such circles is at most
$$
           \frac{2(9\rho/4)b+\pi(9\rho/4)^2}{\pi(\rho/4)^2}
                   \le 24b/\rho+81 .
$$
Each circle cuts the segment at most twice. By L209 §6 a side has
absolute signed chord area at least $\sigma A/4$ on its short clock
arc. Its hull has area at most $(d')^2$. Thus (5) gives
$$
            \sigma A/4\ \le\ (48b/\rho+163)(d')^2 .             \tag{6}
$$
This proves (1) before passing to the original curve. In particular
for all sufficiently small $\rho$,
$$
               \rho/b\le 384(d')^2/(\sigma A).
$$
The rate is in terms of the containing arc on the approximant.

## 3. Moving all four endpoints back

Use the four bridges in L51 §§2–3, each going from a contour vertex
toward a generating disk center up to the first contact with $\Gamma$.
Each has length at most $r<2\rho$. By (1) the terminals are distinct,
and by the clock comparison of L51 all four lie in an interval of
clock length tending to zero. The short arcs between them have
absolutely integrable chord windings. For each of the six pairs
the winding comparison L51 (2) gives
$$
       |H(U,V)-H_r(U',V')|\le A-T+rD=o(1),                      \tag{7}
$$
where primes denote the corresponding square vertices and $H_r$
uses the short path on $P_r$. The same bound holds when reversing
a path. Equation (2) now follows from L209 (4), (7) and $b\to0$.
One must keep period $T$ in this step. If the signed areas are
unbounded, replacing $T$ by $A$ could magnify their small difference
by an unbounded integer.

Choose a base clock in the common short interval on $P_r$. Let $f_U$
be the real primitive increment from that clock to $U'$ after
subtracting the position of the first square vertex from all
coordinates. Its differences span the six short paths, with
$$
            H(U,V)=f_V-f_U+o(1).
$$
Indeed (7) holds and the determinant correction in L209 §6 is
$O(b^2)$ in these coordinates. The alternating sum of the four
$f$'s has distance to $T\mathbb Z$ tending to $\sigma A$.

Join vertices by a graph edge if $|H(U,V)|<h$. Each such edge
has $|f_V-f_U|<2h$ eventually. If the graph is connected its
diameter in edges is at most three, putting the alternating sum
within $12h<\sigma A$ of zero, impossible for late contours.
An isolated vertex gives the first alternative of §1. Otherwise
there must be two components of two vertices each. If they were
two side pairs the alternating sum would have magnitude at most
$4h$, again impossible. They are the two diagonals, giving the
second alternative. Formula (5) gives (3).

## 4. Separating the same pairs in both domains

Fix any indicated pair. Join $U$ to $V$ by the two bridges and
the short contour path. This is a simple interior crosscut, since
the open bridges miss the contour and one another. Its diameter
tends to zero. Its chord-closed signed area differs from $H_r$
by $O(rD)$ from the two bridge triangles. Approximate this crosscut
at each fixed stage by a simple polygonal interior crosscut $\beta$
with the same endpoints and arbitrarily small error in diameter
and integral as in [L61 §1](gates.md). In particular the magnitude
of the chord-closed area is at least $h-o(1)$.

In the notation of L61 (4), this gives
$|\int_{K_{UV}} S_+|\ge h-o(1)$, since $|K_{UV}|\le d^2$.
Equation (8) there gives (4) here on both sides, including when
a distance is infinite. Reversing the chosen boundary arc to run
positively if needed does not change the estimates in absolute
value. The width is positive by nonzero chord area, and tends
to zero.

## 5. A test on the original curve

For any four points on a sufficiently short arc, form the six numbers
$$
    B(U,V)=\min\left\{
        (1+\#((U,V)\cap C_{UV})) |K_{UV}|,
        \ w(C_{UV})\min(D_+(U,V),D_-(U,V))
                  \right\}.
$$
Use zero for a segment hull and allow $+\infty$ for a term with
infinite count or distance and positive factor. Any square-free
curve must admit four points approaching a square in relative error
with a common positive lower bound on these numbers on all three
pairs at a vertex or on all four sides.

Consequently it suffices, on every sequence approaching a square
in relative error with all four clocks coalescing, that the graph
of pairs of vanishing cost connect all four vertices or include two
opposite sides. A more flexible test asks whether the minimum, over
spanning trees and opposite-side matchings, of the maximum cost
on the chosen edges tends to zero. The minimizing choice may change
along the sequence. This last test is only sufficient. Neither a
uniform bound on these costs nor an exclusion of the two patterns
has been proved for general Jordan curves.

[Exact chord data on polygons](../CHORDPHASE.md)
