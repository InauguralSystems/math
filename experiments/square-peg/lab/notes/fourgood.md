# A152 · Separating the four good corners

Status: Proof draft

There is a part of the rectangle count in [L174](sidefan.md) whose parity can be computed **without assuming either value of the good side count**. It uses four good corners. The other part, in which only the two base tests are imposed and at least one opposite test fails, recovers the bad diagonal parity. We give a correction by square orbits even on curves with squares.

## 1. One count for each part

Keep a positive Jordan traversal $\gamma$ of period one. Use $V=\gamma(p)$, $R=\gamma(p+g)$, $w=R-V$ and the signed distance $\delta$ positive inside. A corner of a strictly convex inscribed quadrilateral is good if the lifted directions from that corner to the other three through the closed Jordan disk minus the corner have range less than $\pi$. Equivalently the lifted changes between those directions are principal. The four tests are locally constant at such quadrilaterals. For all boundary targets one can compute them along boundary arcs avoiding the respective pole, so they also persist locally through continuous families of Jordan traversals.

Choose
$$
  0<A<A_*=\min_p|\gamma(p+1/2)-\gamma(p)|^2,\qquad
  S=V-iA\,w/|w|^2,\qquad Q=S+w .
$$
Consider the degree of $(\delta(S),\delta(Q))$ in $(p,g)$ at zero with $0<g<1/2$, $|w|^2<A$. Retain the following two classes separately.
$$
 \begin{array}{c|l}
   Y_A & V,R,S,Q\text{ all good}\\
   Z_A & V,R\text{ good and at least one of }S,Q\text{ bad}
 \end{array}
$$
All four vertices lie on the curve at a zero. Their geometric order is $V,S,Q,R$. In the first class this is also their positive clock order by L174 §6.

**Under square exclusion** the signed good side reading $X$ of L174 and the two parities of [L104](route.md) satisfy
$$
          X=Y_A+Z_A,\qquad Y_A\equiv1,\qquad
          Z_A\equiv D_{104}\pmod 2 .                              \tag{1}
$$
In particular the first class is forced even when $S_{104}=0$. In that case the second class also has odd degree. For $S_{104}=1$ the second class has even degree, which allows nonempty canceling sets.

## 2. A correction using only square orbits

Call a square **short in time** if all four times are in some open half-lap. This is equivalent to a successive time gap strictly greater than $1/2$. Such a gap is unique. Otherwise call the square spread. Count an orbit just once under cyclic relabeling, using geometric positive order.

Suppose only that **no square with all four corners good has area exactly $A$**. Let $C_A$ be the mod-two local degree of the following set of positive cyclic square orbits, requiring all four corners good throughout.

* Include every orbit of area greater than $A$.
* Of the smaller ones include precisely the spread orbits.

Then
$$
                            Y_A+C_A\equiv1\pmod2.                  \tag{2}
$$
The rectangle selection defining $Y_A$ is compact. The length of its base is at least $A/\operatorname{diam}\Gamma$ and $g=1/2$ is excluded by $A_*$. At $|w|^2=A$ a limiting selected square would have all four corners good. The selection for $C_A$ also stays away from collapse. A sequence of shrinking squares has all four clocks arbitrarily close on the circle by inverse continuity. A smaller square cannot have a successive gap exactly $1/2$ because its side squared would be at least $A_*$. Thus the square selection is compact and relatively open among square zeros.

For the orbit degree use the rank-four bundle on the cyclic quotient from [L77 §2](suffix.md). The fiber is the quotient of the four planar positions by the linear space of positive geometric square configurations including collapse. This gives a section on the free quotient of the cyclic clock configurations, and the specified compact selection admits an isolating neighborhood. For transverse data this counts the selected orbits modulo two. No transversality is assumed.

## 3. A signed computation before approximation

First take a regular smooth embedding. For a square labeling with clocks $p,p+g$ at $V,R$, use outputs
$$
                         \delta(V-iw),\quad\delta(R-iw)
$$
in coordinates $(p,g)$. Let $B_A$ be their signed degree on all-good labelings of area less than $A$ with $0<g<1/2$. These labelings stay away from collapse since a smooth regular traversal has strictly monotone local projections. Indeed on a sufficiently small graph arc a positive cyclic parallelogram is impossible. In increasing projection order the sum of the first and third coordinates is strictly less than that of the second and fourth. This also applies to any locally graph-like curve.

**We have $Y_A=B_A$.** Use the three outputs of L174 §4 on the box in $(p,t,g)$ with $0\le t\le M$, $\epsilon\le g\le1/2$, now for rectangles only.
$$
 \delta(V-i(1+t)w),\quad \delta(R-i(1+t)w),\quad (1+t)|w|^2-A.
$$
On the first two zeros retain all four good tests. All four points then occur in positive cyclic order by L174 §6. Hence at the small gap end there are no selected hits at any extension, by the projection argument. The upper gap end has positive third output and the large-$t$ end misses the first two zeros by base separation.

Count the **negative** third axis. Only the $t=0$ face contributes. Its orientation is $(p,g)$, and viewing the first two coordinates down the negative axis gives a minus sign. Therefore the degree is $-B_A$. Eliminating the third equation removes column two against row three, again with a minus sign. The result is $-Y_A$, proving the identity. As in L174, these boundary counts can be regularized on isolating neighborhoods of the compact selected ray preimages.

Every smaller orbit short in time has exactly one labeling in $B_A$. Start just after the unique gap exceeding half a lap. The other three successive gaps then sum to less than half a lap. No other labeling qualifies.

To identify $B_A$ modulo two with this part of the orbit degree, take independent positive clocks for $S,Q$ and use the two planar residuals against the displayed square targets. Their common linear kernel in the four positions is the square space used above. Over this selection the unique labeling gives a quotient chart. In a tubular neighborhood of the smooth curve each residual can be replaced locally by the difference of tangential clocks and the target's inward normal coordinate. Eliminating the two independent clocks gives the signed-distance equations modulo two. More explicitly, near each zero subtract in tubular coordinates using a short real clock difference. The planar difference is an invertible matrix times this coordinate difference, by integrating the derivative of the tubular chart along the short segment. The matrices are invertible uniformly near the compact selection. Such a change preserves mod-two degree, as seen by a small regular perturbation keeping the matrices fixed. The free clocks then eliminate by the product rule. This comparison does not require simple square zeros.

## 4. Passing to a Jordan traversal

Use the smooth positive approximations of L77 §2, from interior conformal circles with smooth increasing angular parametrizations. They can be joined continuously to the original traversal as a family of embeddings. Use radii tending to one and interpolate the increasing angular lifts to the limiting circle homeomorphism, for example by convolution and a vanishing admixture of constant angular speed. The boundary extension of the Riemann map gives uniform convergence. Signed distance varies continuously here by uniform closeness and stability of winding off the trace.

On a sufficiently short tail $A$ stays below the half-lap bound and no all-good square has area $A$. Otherwise compactness gives such a square in the limit, with the tests preserved on separated times. The two compactness arguments of §2 hold uniformly on that tail. Hence $Y_A$ and $C_A$ are unchanged by homotopy.

On a smooth approximant the full mod-two orbit degree of all-good squares is one. Use the regular deformation of L77 §2 to a noncircular ellipse. Uniform local projection charts exclude collapse over this compact smooth deformation. The four good tests cut out a relatively open and closed part of the square locus invariant under cyclic relabeling. Thus the restricted orbit degree persists, just as for the triple marks in [L78 §4](marked.md). On the ellipse the unique orbit is transverse and has every corner supported, so it passes all four tests. The full degree is therefore one.

On the approximant §3 accounts for precisely the orbits omitted from $C_A$. This proves (2), then homotopy gives it on the original traversal. In particular, when no all-good square exists $Y_A$ is odd. Under global square exclusion L174 gives $X=Y_A+Z_A$ by additivity and L104 gives $D_{104}\equiv1+X$. This proves (1).

## 5. What this forces and what it leaves open

Under square exclusion, the clopen degree argument of L174 §5 now gives a connected family of **positive cyclic** all-good rectangles spanning every $A\in(0,A_*)$. The signed balance in L174 §7 also forces all-good rectangles of the same area with both opposite forward gaps **greater** than half a lap. Their ordered-base degree is $-2Y_A\ne0$. When $D_{104}$ is odd, a separate family spanning the area interval has a good base and a bad opposite endpoint. In all statements the aspect ratio is strictly greater than one.

There is a parallel result at prescribed gap. Use the outward translations of L174 (2) and write $Y(g)$ for **minus** the degree in $(p,t)$ with all four good. Under square exclusion this is constant in $g$ and the translation direction, and equals $Y_A$ by L174 §4 on that clopen class. The order proof of L174 §6 applies to the shears too, since exchanging bases sends $(w,W)$ to $(-w,-W)$ and preserves strict convexity and the four good tests. For a locally graph-like test curve allowing squares at other gaps, the signed rule is
$$
          Y(g)=\deg\{\text{all-good square labelings of span below }g\}.
$$
Here the span is the forward gap from $V$ to $R$ and the right side uses the two outputs of §3. Assume no all-good square at the prescribed gap. Use the same box up to that gap with just the first two outputs, now for any outward translation. The selected boundary degrees sum to zero. The small-gap and top faces contribute nothing, and the other two faces have orientations $(p,t)$ and $(p,g)$ respectively. This proves the rule.

## 6. Two checks on a polygon with squares

The [checker](../FOURGOOD.md) evaluates both sides of the signed gap rule independently. On the six-vertex polygon of L174 it finds seven all-good square orbits. Each has four labelings with alternating signs. The determinant is taken in the two independent base clocks, a positive change from $(p,g)$. Here are the results. The last two columns count rectangles **without signs** for the perpendicular translation, while $X_g,Y(g)$ are signed readings.
$$
 \begin{array}{c|r|rr|rr}
  6g&\text{labels below cut}&X_g&Y(g)&\text{good base}&\text{all good}\\\hline
  0.7&0&0&0&0&0\\
  2.3&1&1&1&3&1\\
  3.0&5&1&1&1&1\\
  3.7&7&1&1&1&1\\
  4.9&15&2&1&12&9\\
  5.7&25&2&1&22&15
 \end{array}
$$
At $6g=4.9$ the split is $Y(g)=1$ and $X_g-Y(g)=1$. This polygon has squares, so the second number is **not** an inference about $D_{104}$. All five translation directions of L174 give the same signed splits at each cut.

For area the same polygon has $A_*=27067817529/1107145$. The first two all-good square areas are about $17284.40$ and $21814.35$. Both have a unique short span. Thus the square calculation predicts $Y_A=0,1,0$ at areas $15000,20000,23000$ respectively. These predictions use §3. The code does not independently enumerate the fixed-area rectangles.

The spread term matters even for convex polygons. Take the four vertices $(6,0),(0,5),(-6,0),(1,-4)$ in that order. Here $A_*=5832/125$ and the unique all-good square has area about $30.2$. At $A=40$ no larger orbit contributes, yet the square is spread, giving $C_A=1$. Dropping the spread term would give the wrong parity.

The correction (2) is an orbit count, distinct from the local identity of the area involution. It gives no independent reason for the odd all-good contribution to vanish on a hypothetical square-free curve. The L104 parity comparison remains open.
