# Splitting the signed count by a projection

Status: Proof draft

## 1. A directional prescription

Assume exclusion of all-good squares on a positive period-one Jordan
traversal $\gamma$. Use a proper contact arc $I$ of nonzero value
$\mu(I)$ as in [L179](arcflux.md). For a unit normal $n$ set
$$
       h(Z)=n\cdot Z,\qquad
       W_n(p,g)=\max_K h-\min_K h,\qquad
       K=\gamma([p,p+g]).
$$
Write $V,R$ for the first and last points of $K$ and $w=R-V$.

There is $d_0>0$ **independent of $n$** with the following property.
For each $n$ discard the countable set of widths of intervals with
rational clock endpoints. For every remaining $0<d<d_0$ there is
a compact connected family of all-good configurations in clock
order $V,S,Q,R$ with $S\in I^\circ$,
$$
\begin{gathered}
 W_n(p,g)=d,\qquad
 S=V-\lambda e^{i\delta}w,\qquad Q=R+\lambda e^{-i\delta}w,\\
 0<\delta\le\pi/2,\qquad \lambda\ge1 .                            \tag{1}
\end{gathered}
$$
It meets both the elongated rectangles and the positive circular
progressions $\lambda=1$ of [L205](stepdiam.md). Throughout this
family **one fixed choice** of the following holds.

* The minimum of $h$ on $K$ occurs at a base end and
  $(in)\cdot w>0$.
* The maximum of $h$ on $K$ occurs at a base end and
  $(in)\cdot w<0$.

The opposite extremum is strictly internal in either case.
If $\mu(I)$ is odd the two choices have well-defined signed counts
of different parity. Reversing $n$ interchanges them.

Outside a countable set of directions the existence and fixed sign
conclusion extends to **every** $0<d<d_0$. For exceptional widths we
allow a weak sign for rectangles and an internal opposite extremum with
ties. We do not extend the signed splitting there.

## 2. A uniform gap band

Use exactly the homotopy in [L205 §3](stepdiam.md) replacing the
size output by $d-W_n(p,g)$. Choose the same short upper gap $g_0$
to protect both contact cuts. At this gap every ordered rectangle
hit has positive width in every direction. The four points span
the plane. In fact $|w|$ has a positive minimum at $g_0$ and the
rectangle contains a square of side $|w|$. Thus we can take
$$
                        d_0=\min_p |\gamma(p+g_0)-\gamma(p)|
$$
for the initial rectangle computation.

For the rest of the homotopy decrease $d_0$ if necessary. Consider
all ordered hits of (1) at $g_0$ allowing $\delta=0$, ignoring the
contact, goodness and width conditions. This set is compact since
$\lambda$ is bounded by size and the four points stay distinct.
The minimum over these hits and unit $n$ of the width of the
**span** is positive if there are hits. Indeed zero width would put
the entire span on one line, where an injective arc has strictly
monotone projection along that line. Even in the flat model $S,Q$
are outside the base in this projection. Take $d_0$ below this
minimum as well. Thus the upper gap face stays clear. At the
lower face use $W_n\le\operatorname{diam}K\to0$ uniformly.

## 3. The two signs

Suppose the prescribed width is outside the countable set in §1.
The height extrema cannot both be attained at interior clocks, since
a smaller interval with rational endpoints would then have the
same width. Hence one extremum occurs only at one or both base ends.
The flat model is impossible. If the common line projects
nontrivially, $S,Q$ project beyond the two ends. Otherwise both
ends share a height with both interior points, so neither extremum
can occur exclusively at the ends.

Let $e=w/|w|$, $A=n\cdot e$ and $B=n\cdot(-ie)=(in)\cdot e$.
If the minimum occurs at $V$, comparison to $R,S$ gives
$$
                A\ge0,\qquad B\sin\delta\ge A\cos\delta.
$$
At $R$ comparison to $V,Q$ gives $A\le0$ and
$B\sin\delta\ge -A\cos\delta$. Thus $B\ge0$, with equality possible
only for a rectangle with $\delta=\pi/2$. In that case $V,S$ have
the same height and so do $R,Q$, which would put both extrema at
interior clocks. Hence $B>0$. Apply the same argument with $-n$ to
a maximum at a base end. In particular the two extremes cannot both
occur at base ends. The progressions satisfy the quantitative bound
$$
                         |n\cdot e|\le\sin\delta.                 \tag{2}
$$

All other compactness and labeling arguments in L205 §3 now apply.
The degree is $\mu(I)$. Its two signed contributions are defined by
$B>0$ and $B<0$, each constant throughout the deformation. A nonzero
part yields the connected family by the same clopen partition
argument. By choosing a small odd gap in [L183](capchain.md) and
then decreasing $g_0$, all spans can be confined to any neighborhood
of its distinguished point, uniformly in the direction.

## 4. Countably many directions and a limit

Discard unit normals in which two distinct interior local maxima
of the height anywhere on the curve have equal height, and similarly
for local minima. There are at most countably many such directions.
Indeed in the maximum case take a union of two small disjoint closed
rational clock intervals, one about each maximum, on which the common
value is an upper bound. The convex hull of their images has a
nontrivial exposed segment for this normal. For a fixed compact
convex hull there are only countably many such directions. In the
planar case the relative interiors of the exposed segments are
disjoint open arcs of its boundary. A segment hull has just two such
normals. Apply the same reasoning to minima.

Fix any remaining direction. Approach any exceptional $0<d<d_0$ by
ordinary values, passing to a subsequence of one fixed sign. Take
a compact connected limit as in L205 §4. The chosen extremum still
occurs at a base end by closedness. A flat limit would put $S,Q$ on
the same supporting line as this end, since projection along the
common line of the four points would otherwise put the ends strictly
inside the height range. That gives two distinct interior local
extrema of equal height, excluded by the choice of direction.
Thus (1) persists and the sign remains strict for $\delta<\pi/2$ by
the inequalities in §3. At a rectangle with $B=0$ any extremum
at either base end is attained internally too, proving the stated
qualification about ties.

## 5. What the split cannot do

At an odd arc the two parities interchange under reversal of $n$.
To conclude a contradiction by rotation would require a continuous
comparison preserving the two parts. For example, a continuous
positive choice $d(n)<d_0$ on a half-turn, with equal values at the
ends and avoiding all exceptional widths throughout, would suffice.
The truncations in §2 would be uniform, so the two degrees could
not change. Avoidance at each fixed direction supplies no such
continuous choice. At a span with both extrema strictly inside,
the width can be locally constant in both clocks while varying with
the normal. [Two spirals](spiralcut.md) exhibit forced alignment on
an actual family of positive circular progressions. That example
contains a square.

[Exact signed width calculations on polygons](../STEPWIDTH.md)
