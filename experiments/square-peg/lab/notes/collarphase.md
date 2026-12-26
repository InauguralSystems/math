# A phase test on both sides of one arc

Status: Proof draft

## 1. What has to persist

In [L215](spiralgates.md), missing corners approach a square-free tip
on **both** sides, even along continuous paths with arbitrarily large
primitive excursions. There is a further necessary condition. A passage
through the collar has its own primitive. Some triple must hit the
passage with a specified difference from **that** primitive.

Let $\gamma$ be a positive Jordan traversal with trace $\Gamma$,
enclosed area $A$ and at least one open graph patch in the sense of
[L214](twogates.md). Assume square exclusion, hence trace area zero.
Write $\tau=\sigma A>0$ for the fixed value of [L209](squarephase.md),
$\lambda=(x\,dy-y\,dx)/2$, and $d_A$ for distance to $A\mathbb Z$.

Use the dense set $E$ of straight interior access points from
[L53](crosscuts.md). On this set anchor $f$ at a point of a graph
patch and take increments modulo $A$ along an arc $C$ from $a$ to $b$
by the rule
$$
 f(b)-f(a)=\tfrac12\det(a,b)+\int_{\mathbb R^2}n_C\,dA,
$$
where the winding uses the straight return chord. This is the symmetric
primitive version of L53. Absolute integrability and additivity are
proved there. The period is $A$ by the Jordan winding formula. Let
$L(x)$ be the fiber over $x$ of the closure of the graph of $f$ in
$\Gamma\times(\mathbb R/A\mathbb Z)$. On a graph patch all points
belong to $E$ and the fiber is a singleton. Indeed on a continuous
graph the chord formula agrees with integration by parts, by vertical
sections or by closing through a rectangle above the graph. In a
positively oriented graph frame the increment is
$[xy/2]_a^b-\int_a^b y\,dx$ with the integral in the horizontal variable,
plus $\det(O,b-a)/2$ when passing from coordinates $z'$ with
$z=O+Rz'$ to physical coordinates $z$ for a rotation $R$.

Fix finitely many disjoint proper closed clock intervals with ends
in graph patches, whose interiors cover the nongraph set. Use the
setup of L214 §§3–4, with gaps covered by finitely many graph charts.
On **both** sides of every base arc fix thin collar rectangles as there,
with straight transverse end segments in the end charts. Rectangles
over distinct arcs are disjoint. Use coordinates
$F:[0,1]\times[0,r_*]\to\overline U$ with bottom the base arc in
positive traversal order and left endpoint $c=F(0,0)$. Take conformal
quadrilateral coordinates, allowing orientation reversal. These exist
by the conformal mapping theorem for Jordan quadrilaterals. Reflection
gives a regular smooth chart up to the open straight ends. Only positive
depths strictly below $r_*$ are used for passages.

A passage $\eta$ is a simple smooth regular crosscut of a rectangle
from the left to the right end, at positive depth, normal to those
ends there. Its other points are interior. Require short straight
terminal pieces in physical coordinates, as the joining construction
in L214 may use these. Put
$$
 P_\eta(Q)=f(c)+\int_{[c,\eta(0)]}\lambda+
                    \int_{\eta(0)}^Q\lambda
$$
with the last integral along the passage. For a missing corner $Q$
write
$$
 \mathcal G(Q)=\{u+v-w:X,Y,Z\in\Gamma,\quad
 Z-Y=i(Y-X),\quad X+Z-Y=Q,\quad
 u\in L(X),\ v\in L(Z),\ w\in L(Y)\}.
$$
Away from the trace these triples are nonconstant. The relation is
closed by compactness. It allows **all** orders and all admissible
lifts at each of the three points.

**Claim.** For at least one of the fixed intervals, on **both** sides,
for every $\epsilon>0$ every sufficiently shallow passage has a point
$Q$ and $g\in\mathcal G(Q)$ with
$$
                  |d_A(g-P_\eta(Q))-\tau|<\epsilon.              \tag{1}
$$
Shallow means the maximum depth tends to zero. The interval works
for all tolerances. Which interval works can depend on the partition
and the chosen rectangles. The primitive error in (1) is relative to
the actual passage, no matter how much it winds.

## 2. Keeping the primitive information

We need smooth approximations $C_n$ as traversals of area exactly
$A$ with two properties.

* On the compact graph charts for the gaps and end switches use the
  local monotone projections and primitive convergence of L214 §5.
* Normalize their primitives $f_n$ at the common anchor clock.
  Whenever $x_n\in C_n$ tends to $x\in\Gamma$, every subsequential
  limit of $f_n(x_n)$ modulo $A$ belongs to $L(x)$.

For the second requirement start with the inner contours of
[L51 §§2–3](depth.md), timed as there. Each point $p$ has a bridge
to an access point $q(p)$ with uniformly vanishing clock error.
For any interval shorter than half a lap the **real** primitive
increment on the contour agrees up to uniform $o(1)$ with the
chord formula on the corresponding original arc between the two
bridge terminals, using the nearby lifted clocks. This follows from
the winding comparison L51 (2) and the vanishing change of the
determinant term. Split an anchored traversal into at most three
such intervals and use the same terminal at a shared endpoint.
The anchor terminal tends to the anchor in its graph chart. Thus the
real primitive from the contour anchor, reduced modulo the **original**
$A$, has distance $o(1)$ from $f(q(p))$ after matching constants.
No multiplication of a possibly unbounded real primitive by a
near-unit area ratio is involved. The mismatch at the end of one
lap is $o(1)$ since the contour areas tend to $A$.

Use the fine inscribed polygons of [L212 §2](localdefect.md) with
uniform primitive errors tending to zero on each contour. Replace
the portions required for the first property by the mollified graphs
of L214 §5, within slightly larger graph chart neighborhoods. This
leaves the second property intact. To check this, on a fixed compact
graph interval the previous comparison gives convergence of **all**
subarc increments to the graph increments, now in real values, by
subdivision into short intervals and continuity of the graph formula.
The replacements have this same property by integration by parts
and monotonicity. At the outer ends trim and join in shrinking windows
within the enlarged charts as in L212 §3 and [L213 §4](completiongate.md).
Discarded increments tend to zero there, and short added segments
have vanishing length. Use uniform primitive error below $1/n$ when
rounding the finitely many corners of the $n$-th approximation,
as in L209 §5. Finally adjust the enclosed area on a spare graph
interval by L214 §5. The real increment changes by $o(1)$ uniformly
over every portion of this bump. There are only finitely many fixed
replacement intervals, so the total change seen on retained portions
is $o(1)$ and all new points have the required limits in graph charts.
Normalize at a clock in a retained graph chart. A different choice of
anchor for $f$ there just shifts both sides of the phase comparison.

## 3. Forcing a hit on a passage

Suppose no interval works. For each interval select a failing side,
a positive error tolerance and a sequence of passages avoiding (1),
of maximum depths tending to zero. Use the minimum of the finitely
many tolerances, denoted by $\epsilon$. Link the passages at stage $j$
into one smooth equal-area curve $D_j$ by L214 §4. Keep the graph
switches fixed. Relative to $\Gamma$ the total area $B_j$ of all
faces added and removed tends to zero by nullity. The construction
uses only the side, end conditions, simplicity and shrinking collar
of each passage. No estimate of a primitive on its interior is
required to balance the areas.

For fixed $j$ take $n$ large. The crossings of $C_n$ with $D_j$
have the same cyclic pattern as in L214 §5, with total exchanged
area tending to $B_j$. Use the Hamiltonian lift of L214 §2 for the
primitive $f^*_{j,n}$ on $D_j$. At each crossing this differs from
the value of $f_n$ by at most a constant times the total exchanged
area modulo $A$. In particular on each fixed passage $\eta$ in $D_j$,
$$
 \limsup_{n\to\infty}\ \sup_{Q\in\eta}
     d_A(f^*_{j,n}(Q)-P_\eta(Q))\le e_j,\qquad e_j\longrightarrow0.
                                                               \tag{2}
$$
Indeed measure from the switch in the graph piece immediately
preceding the left end. Its crossing point tends to the fixed
boundary switch as $n\to\infty$. The primitive there converges on
$C_n$ by §2. The increment to the passage start along the connector
approaches the graph increment to $c$ up to an error vanishing
with $j$, by L214 §4. The straight end integral tends to zero too.
The difference of the two primitives is **constant** on the entire
passage. A long prefix causes no loss in (2).

Consider a spatial intersection of the rotated product of $C_n$
with $D_j\times C_n$. Name the first output $Q$ and the other $Y$,
and order the inputs as $X,Z$ for the triple equation in §1.
If $Q$ belongs to a passage then, for all sufficiently large $j$
and subsequently sufficiently large $n$ depending on $j$, we have
$$
 \left|d_A\big(f_n(X)+f_n(Z)-f_n(Y)-f^*_{j,n}(Q)\big)-\tau\right|
 \ \ge\ \epsilon/2.                                           \tag{3}
$$
Otherwise fix such a large $j$ with $e_j<\epsilon/4$ and take a
violating subsequence in $n$. The passage has positive distance
from $\Gamma$ for that fixed $j$. Pass to limits of the four points
and three primitive values on $C_n$. Section 2 gives an element of
$\mathcal G$ at the limiting passage point. By (2) and continuity
of $P_\eta$ on this one passage the error in (1) is at most
$\epsilon/2+e_j$, contrary to its choice.

Now choose $n(j)$ sufficiently large for (3), the crossing and area
estimates and convergence on the graph pieces. By L214 §2 and
L213 §5, using the **same** microsupport point as in L209, there are
intersections with the distance inside (3) tending to $\tau$.
Rescaling from area $\pi$ multiplies primitive differences and
periods by $A/\pi$. Such intersections must be on the connecting
pieces. Along a subsequence all corners converge to a common point
of a compact graph patch by square exclusion. As in the last
paragraph of L214 §5 all four primitive increments from the nearby
reference crossing converge to the same graph increment. The
distance tends to zero, contradicting $\tau>0$. This proves (1).

## 4. Marks independent of the passage

On any one of the rectangles define a reference primitive for $0<r<r_*$
by
$$
 H(F(s,r))=f(c)+\int_{F(0,[0,r])}\lambda+
                           \int_{F([0,s],r)}\lambda.
$$
Take a real representative at $c$ for the prefix calculations. At
tolerance $e>0$ mark the closed set, relative to the open depth range,
$$
 M_e=\{Q:\text{ some }g\in\mathcal G(Q)
                    \text{ has } |d_A(g-H(Q))-\tau|\le e\}.
$$
It is compact on every closed band $B=[0,1]\times[l,u]$ with
$0<l<u<r_*$, identifying points with their chart coordinates.
For a passage let $D(\eta)$ be the maximum **real** absolute difference
$|P_\eta-H|$ on its prefixes, with the same starting representative.

For the interval found in §1, on either side and for any $e>0$,
all sufficiently shallow passages missing $M_e$ must have
$D(\eta)>e/2$, by (1) with error $e/2$. In particular every
sufficiently shallow horizontal level meets $M_e$. For a horizontal
level the difference is zero. A level missing the marks can be straightened within its
positive clearance, with arbitrarily small discrepancy.

Write $J$ for the absolute Jacobian of $F$ and set
$$
 w(s)=\int_l^u J(s,r)\,dr,\qquad W=\int_0^1w(s)\,ds,\qquad
 N(s)=\#\{\text{components of }(M_e)_s\cap[l,u]\}.
$$
Here $W$ is the physical band area. Empty fibers have count zero
and infinite counts are allowed. Count measurability follows by
testing for $k$ nonempty pieces separated by $k-1$ rational cuts
missing the compact fiber. For each fixed closed height range the
set of columns meeting a mark in that range is compact.

**Alternative.** In every sufficiently shallow band on either side
of the selected interval, at least one of the following holds.

* A compact connected subset of the marks joins the levels $l,u$.
* The section counts satisfy
$$
        W+\int_0^1\left\lfloor N(s)/4\right\rfloor w(s)\,ds
                              \ \ge\ e/2.                     \tag{4}
$$

Thus a uniform bound on the counts, for example, forces actual
crossings on all sufficiently shallow bands, since their areas go
to zero. The same follows from any bound making the left side tend
uniformly to zero as $u\downarrow0$. For fixed $e$ in that case
the nested subcontinuum argument of L214 §3 gives a connected set
of marks off the trace with distance zero from it. The counts need
not be bounded for general curves. The conclusion holds also for
any larger relatively closed mark set, with **its own** counts,
for example the threshold $d_A(g-H)\ge\tau-e$ when $e<\tau$.

## 5. Prefix cost from the number of passes

We prove (4) using just planar separation and the area form. On the
band define $G(s,r)$ by using the reference path to $(s,l)$ and then
integrating vertically to $(s,r)$. Write
$$
 F^*\lambda=dG+b(s,r)\,ds.
$$
Then $b(s,l)=0$ and $-\partial_r b=\det DF$. For a prefix ending
at $(s_*,v)$,
the discrepancy is the integral of $b\,ds$ on that prefix minus its
integral along the horizontal reference from $(0,v)$ to $(s_*,v)$.
The values at the two starting heights cancel via the left edge.

Take a simple polygonal crosscut in the coordinates. At a generic
vertical line the full path crosses $k$ times. In **height order**
the signs of horizontal motion alternate $+,-,+,\ldots,+$. Close
the path below the band by the two sides and the bottom edge and
apply the Jordan theorem on that line. For the prefix, keep the
corresponding subset of these signed crossings. Its signed sum
is $h=\mathbf1_{s<s_*}$. Subtract $h$ times the reference value
$b(s,v)$. Expand every $b$ by integrating $\partial_r b$ from
$l$. At almost every integration height the coefficient has absolute
value the magnitude of the prefix signed sum on the half-line
**not** containing the endpoint height. Indeed subtracting $h$
on the upper half-line replaces its sum by minus the lower sum.

A magnitude $m\ge1$ requires $k\ge4m-3$. For sum $+m$ the chosen
half-line needs at least $2m-1$ full crossings since its signs start
with $+$ from its outer end. The complementary half needs at least
$2(m-1)$ to supply at least $m-1$ negative terms. For sum $-m$ the
two bounds are $2m$ and $2m-1$. Consequently if $k\le n+1$ the
prefix contribution in absolute value at this $s$ is bounded by
$(1+\lfloor n/4\rfloor)w(s)$. This holds simultaneously for all
prefixes after integrating in $s$. For an abscissa-monotone path
it gives $D(\eta)\le W$.

## 6. Building the passage

Suppose there is no marked continuum joining the two levels in $B$.
By the rectangle separation argument of L213 §6 there is an avoiding
left-to-right path. By compactness it has positive clearance from
the marks. It can be pushed away from the horizontal sides. Fix
$\delta>0$ much smaller than this clearance. Partition $[0,1]$
into equal closed columns with mesh tending to zero. In column $I$
project all its marks onto the height interval, take the closed
$\delta$-neighborhood there, and block these heights over the whole
column. For fine meshes the original path remains free. The number
$n_I$ of blocked intervals is bounded by $1+(u-l)/(2\delta)$.

Use the open free height intervals in each column as vertices of a
graph. Join free intervals in neighboring columns when their overlap
has positive length. A path through this graph exists since we can
approximate the original clear path by a polygonal one transverse
to the interfaces, avoiding the enlarged closed obstacles. Choose a
shortest chain between the left and right columns. No free interval
is used twice.

Realize the chain by a simple polygonal crosscut. At each transition
choose a height in the open overlap. An interval used from left to
right or right to left takes two horizontal pieces and a vertical
one in the middle of its column. A return to the same face uses
the same construction inset an arbitrarily small distance from that
face. The two transition heights there are distinct because the two
neighbors are different free intervals of the adjacent column.
Different visits in a column lie in disjoint free intervals.
Choose the initial and final heights freely in the end intervals.
This drawing avoids even the enlarged obstacles, with endpoints
strictly between $l$ and $u$. Away from the thin return strips,
almost every vertical line in $I$ sees at most $n_I+1$ passes.
For each fixed partition the strips can be made to cost arbitrarily
little in §5, since the total number of segments is finite and $w$
is integrable. Smooth corners and straighten the ends within the
clearance. For a fixed finite drawing this changes the maximum prefix
discrepancy by arbitrarily little, by continuity of $H$ and vanishing
lengths of the altered pieces. Reflection at the ends gives the
required normal directions after applying $F$.

For almost every $s$, letting the mesh tend to zero with $\delta$
fixed gives
$$
                  \limsup n_{I(s)}\le N(s).
$$
Indeed compactness implies that eventually the projected marks
in the column are all within $\delta/2$ of the exact fiber at $s$,
or are absent if that fiber is empty. The exact fiber is included
in every projection. So each thickened component contains a point
of the exact fiber and no component of that fiber can be split.
Apply reverse Fatou with the fixed uniform bound on $n_I$ and
weight $w$. By §5, if (4) fails, a sufficiently fine partition and
sufficiently small smoothing errors give an avoiding passage of cost
less than $e/2$. This contradicts §4 and proves the alternative.

A simple path can wind inward and then outward in an interleaved
spiral. The small area of its band controls the integral around the
whole closed strip but need not control a prefix. This is why (4)
retains a multiplicity term. Neither connectedness of a collection of
missing corners nor a finite polygonal clearance settles the existence
of a passage satisfying (1) on a limiting Jordan curve.

[First hits on finitely many rays and a limit of the horizontal test](collar-rays.md)

[Polygonal clearance and exact barrier thresholds](../COLLARPHASE.md)
