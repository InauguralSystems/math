# Measuring chords by squares that fit in the convex hull

Status: Proof draft

## 1. A directional width test

Let $\gamma$ be a positive period-one Jordan traversal with trace
$\Gamma$, bounded domain $\Omega$, convex hull $H=\operatorname{conv}\Gamma$
and diameter $D$. Define a set of vectors
$$
 B_H=\{u:\text{some translate of }\{0,u,iu,u+iu\}
                        \text{ is contained in }H\}.
$$
This is a compact convex body by projection of the convex constraints
on the vector and translate. It contains a neighborhood of zero since
$H$ contains a disk. It is invariant under quarter turns by relabeling
the vertices. In particular its gauge $\|\,\cdot\,\|_H$ is a norm.
Using $-i$ in place of $i$ gives the same body by translation.

On the open cylinder $X$ of ordered pairs of distinct points of
$\Gamma$, let $\mathcal C$ consist of the nonempty compact connected
sets invariant under exchange of endpoints. Put
$$
 w_H=\max_{C\in\mathcal C}\min_{(V,R)\in C}\|R-V\|_H .
$$
The proof of [L287 §2](chordmedian.md) applies verbatim. The function
is even under exchange, continuous and positive on $X$, and extends
by zero at both poles. Thus some $C\in\mathcal C$ lies entirely on
the level $w_H$, and it separates the ends of $X$.

**Claim.** If $w_H\ge1$, there is an inscribed square in positive
cyclic order with all four corners good. Moreover one such square
has the following property. **Every closed boundary arc containing
its four vertices has diameter at least $w_H$ in the norm
$\|\,\cdot\,\|_H$.**

As in [L175](fourgood.md), a corner is good if the directions to
the other three, lifted through the closed Jordan disk punctured
at that corner, have range less than $\pi$. The tests are locally
constant on inscribed rectangles, also along continuous families of
Jordan traversals. When all four pass, the geometric positive order
is the positive clock order by [L174 §6](sidefan.md).

Since a square in $H$ has diagonal at most $D$, we have
$B_H\subset (D/\sqrt2)\mathbb B$ for the closed Euclidean unit disk
$\mathbb B$. Thus $w_H\ge\sqrt2\,w/D$ for the Euclidean invariant
length $w$ of L287. This includes the test of
[L290](widthfan.md). For an $L$ by $d$ rectangle with $L>d$,
in coordinates along the sides,
$$
                    B_H=\{u:|u_x|+|u_y|\le d\}.
$$
Indeed the square has that same span $|u_x|+|u_y|$ in both axes.
On the rectangular boundary $w_H=1$ and $w=d$. Antipodal pairs
through the center give the lower bounds, and on every invariant
continuum the horizontal difference vanishes somewhere by oddness.
Here $d<D/\sqrt2$.

## 2. A separator with weak inequalities

Write $V=\gamma(p)$, $R=\gamma(p+g)$ for $p\in\mathbb R/\mathbb Z$
and $0<g<1$. Use
$$
 u=R-V,\quad y=|u|,\quad n=-iu/y,\quad x=(1+t)y,\quad
 S=V+xn,\quad Q=R+xn,\qquad t\ge0 .
$$
Let $\delta$ be signed distance to $\Gamma$, positive in $\Omega$,
and $F=(\delta(S),\delta(Q))$.

We use the following stronger statement. Suppose a compact set
$K\subset X$ separates the ends and at each $(V,R)\in K$ at least
one of
$$
                         V-iu,\qquad R-iu                         \tag{1}
$$
lies outside $\operatorname{int}H$. Then some all-good inscribed
square has the property that every closed boundary arc containing
its vertices contains **both endpoints of a pair in $K$**.

First note the effect of perturbing $F$ to $(\epsilon,\epsilon)$
for $\epsilon>0$. Then $S,Q\in\Omega$, and the closed disks of
radius $\epsilon$ about them are in $H$. By convexity this holds
on $[S,Q]$ as well. For any subsegment $[A,B]\subset[V,R]$ of
length $l>0$ oriented like $[V,R]$, the two points
$$
                         A+ln,\qquad B+ln                         \tag{2}
$$
have closed disks of radius $(l/x)\epsilon$ in $H$. Indeed each is
the fraction $l/x$ along a segment from the base to the opposite
side. Taking $l=y$ puts both points of (1) strictly inside $H$.
Their displacement $u$ then belongs to $\operatorname{int} B_H$.
To see the last assertion, shift the whole square a sufficiently
small positive distance in direction $n$. Its two original base
vertices move towards interior points, and its other two vertices
stay interior. One may now vary $u$ slightly with the new base
point fixed. This step allows equality on supporting faces, even
when the base itself lies on a face of $H$.

For the degree argument compactify the clock cylinder by the circles
$g=0,1$. Let $\phi$ be distance to $K$ with negative sign on the
component of its complement containing $g=0$, positive sign on
the other components, and zero on $K$. This is continuous and is
positive in an entire band near $g=1$.

Suppose every all-good inscribed square has its four vertices on
some closed arc containing no pair in $K$. Of its four labelings
in order $V,S,Q,R$, exactly one has $\phi<0$, the other three
have $\phi>0$. Indeed start at the first vertex along this arc.
The resulting forward arc $V\to R$ stays in it, so the base can
be contracted to $g=0$ without meeting $K$. For each other
labeling the complementary arc $R\to V$ stays in it, allowing
contraction to $g=1$. In particular no selected square has
$\phi=0$.

Consider the mod-two degree of
$$
                     (F,\phi)\quad\text{in }(p,t,g),\qquad t>0,  \tag{3}
$$
on the all-good zeros. These form a compact isolated selection.
Indeed $\phi=0$ confines $g$ to a compact subinterval of $(0,1)$,
so $y$ is bounded below, $t$ is bounded above by size, and a
selected limit at $t=0$ would be the excluded square on $K$.
All these assertions hold uniformly along a sufficiently short
tail of the continuous smooth approximations in L175 §4, keeping
$K,\phi$ fixed **in clock coordinates**. On this tail the sign
pattern of square labelings also persists. For a noncollapsed
limit this follows from continuity and persistence of the good
tests. In a collapsed limit all four clocks coalesce by injectivity
of the limit traversal, and a sufficiently small arc of clocks
contains no pair of $K$. Thus (3) has the same degree as on a
smooth approximant. The geometric condition (1) is needed only
on the original curve.

On the smooth approximant count the negative third axis as in
L175 §3. Truncate to $a\le g\le1-a$, $0\le t\le T$.
For sufficiently small $a$ there are no all-good zeros of $F$
at $g\le a$, since the four vertices would occur in order on a
strictly monotone projection arc, contradicting $V+Q=S+R$.
At $g\ge1-a$ we have $\phi>0$. Choose $T$ by base separation
on the truncated band. The only contributing face is $t=0$,
with $\phi<0$. This boundary computation can be made on an
isolating neighborhood of the all-good $F$-zeros in the box,
since its relative boundary misses $F=0$. The negative axis on
the boundary counts exactly the two-output degree on the indicated
square labelings, modulo two. There is one such labeling per orbit.
The tubular elimination and orbit calculation of L175 §§3–4 give
degree one.

Back on $\Gamma$, perturb the target of (3) to
$(\epsilon,\epsilon,0)$ within an isolating neighborhood compactly
contained in the open parameter range. The degree remains one for
all sufficiently small positive $\epsilon$. A solution has its
base in $K$, contradicting the strict interior conclusion for (1).
No good test at a perturbed target is required. This proves the
separator statement. Taking $K$ to be the invariant component at
$w_H\ge1$ proves §1, since two interior completions would imply
$\|u\|_H<1$ by the shift above.

## 3. A size bound and the scope of the gauge

Let $b=\min_{\|u\|_H=1}|u|$. As in L287, let $\Delta(l)$ be the
largest smaller intervening arc diameter among pairs at Euclidean
distance at most $l$, with all diameters Euclidean. The square
of §1 has side $l$ satisfying
$$
                         2\Delta(l)+l\ \ge\ b w_H .               \tag{4}
$$
Of the four successive arcs omit the interior of one of largest
diameter. Each of the three retained arcs has diameter at most
$\Delta(l)$, since the complementary arc contains the omitted one.
Their union has diameter at most $2\Delta(l)+l$. For points on
the two outer arcs use the chord of the middle arc, of length
$l$, between them. This proves (4) since the union contains a
pair at norm distance $w_H$. In particular bounded turning
$\Delta(l)\le M l$ gives $l\ge b w_H/(2M+1)$.

The gauge records the sharp constraint from the base vector alone
when the only geometric information used is containment in $H$.
The closure of the shorter-side vectors of strictly elongated
rectangles in $H$ is exactly $B_H$. One inclusion follows by
shortening the long sides to make a square. Conversely shrink
any nondegenerate square in $H$ slightly towards an interior point
and then lengthen one pair of sides slightly. Zero follows by
scaling. This does not assert sharpness among tests that keep
track of the base position.

## 4. Observers and convex subsets of the Jordan disk

There are two useful localized consequences. Write
$\rho_B(e)=\max\{l\ge0:le\in B\}$ for the radial function of a
convex body containing zero in its interior, with $|e|=1$.

**Fixed observer.** Suppose $O\in\Omega$ and on every ordered
boundary chord $[V,R]$ through $O$ at least one point of (1)
lies outside $\operatorname{int}H$. Then an all-good inscribed
square contains $O$ in its closed hull and has side at least
$\sqrt2\,\operatorname{dist}(O,\Gamma)$. A sufficient condition
is that each such chord have length at least
$\rho_{B_H}((R-V)/|R-V|)$.

Indeed suppose no all-good square contains $O$. The incidence degree
of [L176 §§1–3](observerbase.md) is then odd. It uses $F$ and the planar
output $(1-v)R+vV-O$ in $(p,g,t,v)$, $0<v<1$, $t>0$.
The selected square face is empty and the containment correction
vanishes. Perturb only $F$ to
$(\epsilon,\epsilon)$ on the compact isolated selection. A forced
incidence contradicts (1) by §2. The length condition suffices
by the same interior shift, and the side bound follows since every
point of a square lies within half a diagonal of some vertex.

**Convex subset.** Suppose a compact convex body
$E\subset\overline\Omega$ contains $O+r\mathbb B$ with $r>0$.
Then
$$
 B_H\subset E-E
 \quad\Longrightarrow\quad
 \text{an all-good inscribed square of side at least }\sqrt2\,r.   \tag{5}
$$
If $E$ is centrally symmetric about $O$, the fixed observer already
gives a square containing $O$, since $E-E=2(E-O)$ and the open
interior of $E$ misses $\Gamma$.

Here is a proof allowing $E$ to be asymmetric. Set
$s=\sqrt2\,r$ and suppose no all-good square has side at least
$s$. Choose $0<a<s$ so close to $s$ that none has side at least
$a$, by compactness of all-good squares away from collapse.
At $O$ the incidence degree is odd since
$\operatorname{dist}(O,\Gamma)\ge r$ and a square containing
$O$ would have side at least $s$.

Put $L(e)=\rho_{E-E}(e)\ge2r$. For each $0<\lambda<1$ choose
continuous midpoints $m_\lambda(e)$ with
$$
                 m_\lambda(e)\ \pm\ \tfrac12\lambda L(e)e
                            \ \in\ \operatorname{int}E .
$$
At each direction start with a longest chord of $E$ in that
direction and shrink it towards $O$ by the factor $\lambda$.
Its new midpoint works on a neighborhood of the direction by
continuity of $L$. Average these local choices using a partition
of unity. The endpoint requirements are convex. No limiting
continuous choice of longest chords is assumed.

For $\lambda$ sufficiently near one, move the observer by linear
interpolation from $O$ to $m_\lambda(e)$, evaluating $e=u/y$
at the base. At interpolation fraction $h$, the observer is the
midpoint of a segment in $E$ parallel to $e$ of length
$$
                     (1-h)2r+h\lambda L(e)>a .
$$
This follows by interpolating the endpoints, and its relative
interior lies in $\operatorname{int}E$. At any incidence the
base contains this segment because $V,R\in\Gamma$ are outside
$\operatorname{int}E$ and straddle the observer. Thus $y>a$,
and no selected square is met. For fixed $\lambda$ the observer
image throughout the homotopy is compact in $\Omega$, so $v$
stays off its ends at incidences. L176 §1 gives odd degree at
the final observer.

One can perturb $F$ by the **same** positive $\epsilon$ for all
these $\lambda$. To see this work first in the compact box
$y\ge a,\ 0\le t\le T$ of $(p,g,t)$, with $T>D/a$. Take a
relatively open isolating neighborhood of the all-good $F$-zeros
in that box with closure missing $t=0,T$. Its relative boundary
misses $F=0$, so a common small perturbation works there.
Use the part with $y>a$ times $0<v<1$ for incidence degree.
The additional faces $y=a$ and $v=0,1$ miss the planar incidence
equation independently of the perturbation. This argument needs
no uniform clearance of the observers as $\lambda\uparrow1$.

At a perturbed incidence for the final observer we have
$y\ge\lambda L(e)$. Let $\lambda\uparrow1$ along a subsequence
with convergent base and extension in the compact box. In the
limit $y\ge L(e)\ge\rho_{B_H}(e)$ by the inclusion in (5), while
$F=(\epsilon,\epsilon)$ still gives $u\in\operatorname{int}B_H$
by §2. This proves (5).

For example, in a horizontal strip of width $d$, a convex $E$
as above having both a horizontal and a vertical chord of length
$d$ suffices. The strip forces $B_H$ into the diamond
$|u_x|+|u_y|\le d$, and convexity puts that diamond in $E-E$.

**A test retaining the position of the segment.** One can replace
the inclusion in (5) by a continuous choice, for each unit $e$,
of an oriented segment $[A(e),B(e)]\subset E$ in direction $e$
of length $l(e)\ge\sqrt2\,r$ such that at least one of
$A(e)-il(e)e,B(e)-il(e)e$ lies outside $\operatorname{int}H$.
Shrink the chosen segments towards $O$ by the factor $\lambda$
and use their midpoints in the same homotopy. The interpolated
lengths still exceed $a$ for $\lambda$ near one. At the final
perturbed incidences the shrunken segments are contained in the
bases. Passing to a convergent subsequence as above gives a limiting
base containing the full chosen segment in the limiting direction.
Now (2) puts both completed points strictly inside $H$.

## 5. Exact polygon comparison

The [checker](../hullwidth.py) uses the graph of [L287 §4](chordmedian.md)
with edge weight the minimum of $\|R-V\|_H$ during a move.
The proof there applies since each discarded strict sublevel in
an edge-pair cell is convex. Thus $w_H$ is the largest threshold
at which an ordered vertex pair can reach its reversal. All
weights are rational on rational polygons.

In detail, write $H$ by inequalities $n_j\cdot z\le h_j$.
A center $z$ of a square with side vector $u$ must satisfy
$$
 n_j\cdot z+\tfrac12\bigl(|n_j\cdot u|+|n_j\cdot iu|\bigr)\le h_j .
$$
By Farkas' lemma eliminate $z$ using nonnegative balances
$\sum_j c_j n_j=0$. Extreme rays have at most three nonzero
coefficients since there are two equations. For each such balance
put $a_j=c_j n_j$, $d=\sum_j c_j h_j>0$, where strict positivity
follows by testing an interior point. For at most three reals
summing to zero, half the sum of absolute values is their largest
absolute value. Thus the resulting test is
$$
                 \max_j|a_j\cdot u|+\max_j|a_j\cdot iu|\le d .
$$
These are rational linear inequalities after expanding the signs
and indices. They give the polar polygon $B_H^\circ$ by taking the
convex hull of their normals normalized to right side one. On
a move with displacement varying over $[u_0,u_1]$ the minimum
norm is
$$
             \max_{p\in B_H^\circ}\min(p\cdot u_0,p\cdot u_1)
$$
by bilinear minimax. Cut the polar by $p\cdot(u_1-u_0)=0$
and check the vertices of both parts.

A value below one is inconclusive. For instance the notched
polygon of L287 §4 has rectangular hull of dimensions $6$ by $3$.
There $\|u\|_H\le\sqrt2\,|u|/3$ and $w=\sqrt2$, so $w_H\le2/3$
even though the polygon has a square. The checker gives equality
with the path of zero-based index pairs
$(7,3),(7,2),(7,1),(7,0),(6,0),(5,0),(5,7),(4,7),(3,7)$.

Run from the lab directory.

~~~sh
python3 -B hullwidth.py examples/box.json
python3 -B hullwidth.py ../observer/curves.json
python3 -B -m unittest -v test_hullwidth test_chordwidth
~~~

The input uses `polygon` or `xy` with rational coordinates. The
reported `width` is dimensionless. The path achieves this width and
`replay(data, path)` checks its minimum without optimizing over paths.
For the [20 observer polygons](../../observer/curves.json), 17 meet
the criterion. The three inconclusive cases are koch-3-12, hook
and inlet. Only smooth-2-32 and distorted-1-32 meet the Euclidean
criterion. These are the same polygons used in the
[whole-hull walk comparison](../HULLWALK.md).
