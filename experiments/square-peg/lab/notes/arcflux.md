# Reading the arc integer at a fixed gap

Status: Proof draft

## 1. A barrier at a single contact

Use the positive period-one Jordan traversal $\gamma$ of [L178](contactlift.md). Let $X$ be a contact of an open interior disk of radius $r$ centered at $O$. Consider an all-good inscribed parallelogram
$$
 V=\gamma(p),\quad R=\gamma(p+g),\quad w=R-V,\quad
 S=V+W,\quad Q=R+W ,
$$
in the positive cyclic order $V,S,Q,R$. Assume its altitude above the base $VR$ is at least $L=|w|$. This includes all outward translations
$$
                    W=(-i+t(c-id))w,\qquad
          c^2+d^2=1,\quad d\ge0,\quad t\ge0                      \tag{1}
$$
of [L174](sidefan.md), including the square at zero. Require all four corners good in the sense of [L175](fourgood.md), which implies the indicated order by L174 §6.

**If the positive arc from $V$ to $R$ has diameter less than $r$, then $S\ne X$ and $Q\ne X$.** This assertion needs no square exclusion.

Indeed suppose $S=X$. Let $F(Z)$ denote the angular increment on the complementary arc $R$ to $V$ about $Z$. At $Z=S$ this is the principal positive angle strictly below $\pi$ by goodness. At $O$ the short arc lies in the open ball of radius $r$ centered at $X$, hence in an open half-plane bounded by a line through $O$. Its increment has magnitude less than $\pi$, so $F(O)>\pi$ by positive winding. The radius $XO$ misses the complementary arc. Somewhere along it $F(Z)=\pi$, placing $Z$ on the open base. But $X$ is nearest to $Z$ on the trace by the interior disk, while
$$
                |Z-X|\ge L,\qquad
                \min\{|Z-V|,|Z-R|\}\le L/2.
$$
This is impossible. The proof for $Q$ is identical. The bound depends only on the modulus of continuity and the chosen radius.

## 2. Gap and area formulas without an observer

Now assume there is no inscribed all-good square. Write $\delta$ for signed distance positive inside. Let $I$ be a positive closed arc with distinct contact endpoints. Fix $0<h_0<1/2$ so that every forward arc of span at most $h_0$ has diameter less than both chosen disk radii. Define $Y_h(I;c,d)$ as **minus** the degree at zero of $(\delta(S),\delta(Q))$ in $(p,t)$ with (1), $g=h$, $t>0$, all four corners good and $S\in I^\circ$. For the integer of L178 §4 we have
$$
                    Y_h(I;c,d)=\mu(I)\qquad(0<h\le h_0).          \tag{2}
$$

First, on compact gap bands in this range, $t$ is bounded by size since $|w|$ is bounded below. No selected hit can reach $t=0$ or an arc endpoint. Thus the reading is independent of gap and translation direction by homotopy. In particular use rectangles with $(c,d)=(0,1)$.

Choose an inward map $H$ sufficiently close to the identity as in L178 §5, respecting the endpoint rays. The signed graph count defining $\mu(I)$ eliminates the increasing clock variable as in L178 §3. It gives the degree of
$$
               \big(\delta(S),\delta(Q),F(H(S))-5\pi/4\big)
                     \quad\text{in }(p,t,g)
$$
with $S\in I^\circ$ and $0<g<1/2$. On the selected first two zeros with $h\le g\le1/2$ the last output is strictly negative for a sufficiently close map. Near $g=0$ it is positive by the compact interior range of $H$. Restrict to $g\le h$, cut off very small gaps, and deform the last output to $h/2-g$. No hit can escape across an arc endpoint by §1. Eliminating the decreasing output gives exactly $Y_{h/2}(I;0,1)$, proving (2).

For the area formula take
$$
               0<A<\min_p|\gamma(p+h_0)-\gamma(p)|^2 .
$$
Then $\mu(I)$ equals the degree of $(\delta(S),\delta(Q))$ in $(p,g)$ for
$$
  0<g<h_0,\qquad |w|^2<A,\qquad W=-iAw/|w|^2,
  \qquad S\in I^\circ                                             \tag{3}
$$
on the same good class. In the preceding three-variable argument take the last output to be $A-(1+t)|w|^2$. It has the same end signs because on rectangle hits the area is at most $|w|\operatorname{diam}\Gamma$. Eliminating $t$ removes column two against row three with a negative derivative, giving positive sign overall. The base length is at least $A/\operatorname{diam}\Gamma$, so the new selection is compact.

Consequently every neighborhood of the **same point** from L178 §5 contains all four vertices for every sufficiently small prescribed gap and every translation direction in (1), with $t>0$. It also contains rectangles at each sufficiently small area. Choose an odd contact arc there and decrease $h_0$ until any span of that size meeting the arc stays in the neighborhood. The area and gap prescriptions are separate.

## 3. Nearby curves with squares

Let $\gamma_j$ be any uniformly convergent sequence of positive smooth regular or simple polygonal traversals tending to $\gamma$. For each endpoint $X$ choose a point strictly between $X$ and its chosen center $O$, say the midpoint $Z$. This point has unique nearest boundary point $X$ by the equality case of the triangle inequality in the original disk. For large $j$ it stays interior. Choose any nearest point $X_j$ on the approximant. Its clock tends to that of $X$, and the disk centered at $Z$ touching $X_j$ has radius tending to $r/2$. Use the resulting arc $I_j$.

Choose a fixed $0<h<1/2$ so small that §1 applies through gap $h$ on all sufficiently late curves, by uniform convergence. At exactly this gap the approximants eventually have no selected square. Otherwise any limit of such squares would be a noncollapsed all-good square on the original traversal. Their fixed-gap readings equal $\mu(I)$ for large $j$. Indeed the defining maps converge uniformly on a common compact strip in $(p,t)$ by winding stability of signed distance. Neither the square face nor the arc endpoints meet the selected limit zeros. The good tests and interval membership persist at separated clocks, so a fixed isolating neighborhood computes the approximating degrees by stability.

For these approximants let $B_h(I_j)$ be the signed degree in $(p,g)$ of $(\delta(V-iw),\delta(R-iw))$ with $0<g<h$, all four good and $S\in I_j^\circ$ at the square. Use each approximant's own trace and distance. Then
$$
                         B_h(I_j)=\mu(I)                          \tag{4}
$$
for all sufficiently large $j$. To prove this apply the boundary sum to the first two outputs in $(p,t,g)$ for the rectangle direction. At small gap on each individual approximant there are no all-good rectangles, including squares. A strictly increasing local projection contradicts $V+Q=S+R$ in their clock order. The top $t$ face is then excluded by size after truncating the gap. There are no endpoint hits by §1. The upper gap face contributes $-Y_h$ and the square face contributes $B_h$, proving (4).

All selected squares on the approximants shrink uniformly as $j$ increases. Otherwise a noncollapsed subsequence gives an all-good square on the limit. Their clocks coalesce on the circle by injectivity of the limit. Therefore every all-good orbit has exactly one labeling with $g<h$ for large $j$, starting just after the unique large successive clock gap. Formula (4) assigns that labeling to the arc containing its $S$. For simple zeros this is a signed square count. In general use local degree, with no transversality required. Thus an odd arc identifies a persistent **local** contribution on every sufficiently close approximation, even though the squares shrink.

## 4. What crosses an endpoint at larger gaps?

For a smooth regular or polygonal curve allowing squares, take $0<h<1/2$ without an all-good square at that gap. Write $I=[a,b]$ in positive clock order. Assume neither endpoint occurs as $S$ on the selected square face below the cut or at the upper gap face. For $x=a,b$ define $T_h(x)$ as the degree of
$$
                  \big(\delta(S),\delta(Q),\sigma-x\big)
                     \quad\text{in }(p,t,g),\qquad
                  t>0,\quad 0<g<h
$$
on all-good rectangles, with $\sigma$ the clock of $S$. Use a circle-valued last output near the zeros as in L178. Then
$$
               Y_h(I;0,1)=B_h(I)+T_h(b)-T_h(a).                  \tag{5}
$$
In the same oriented boundary sum as above, the clock cuts contribute with the displayed signs. More explicitly, regularize the first two outputs on an isolating neighborhood in the truncated box. The resulting oriented one-manifold meets the two faces as before. Approximate the clock on it with transverse cuts at $a,b$, keeping the face zeros off the cuts. Leaving the arc at $b$ contributes positively and entering at $a$ negatively for an increasing clock. These intersection signs agree with the degree using the clock last, since it moves across two coordinates. The total boundary sign of the portion over $I$ vanishes. This proves (5).

On the [six-edge example](../ARCFLUX.md), with one unit per edge and $6h=2.3$, the following table separates the terms.
$$
\begin{array}{c|r|r|r|r}
 I & B_h & T_h(a)&T_h(b)&Y_h\\\hline
 {[0.50,1.45]}&1&0&-1&0\\
 {[1.45,1.55]}&0&-1&0&1\\
 {[1.55,3.50]}&0&0&0&0\\
 {[3.50,0.50]}&0&0&0&0
\end{array}
$$
The last arc wraps around. At $6h=2.8$ the two middle cut clocks each have two cancelling hits. Thus a vanishing endpoint degree alone does not exclude endpoint contacts.

The fixed-gap and area readings identify where an odd contribution must recur. No uniform lower size at that point is deduced, and the parity comparison of L104 is still open.
