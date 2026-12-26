# From an acute rhombus to an obtuse one at a fixed gap

Status: Proof draft

## 1. Keep the base clock span fixed

Let $\gamma$ be a positive Jordan traversal of period one, with signed distance $\delta$ positive inside. Fix $0<g<1$. Write
$$
 V=\gamma(p),\quad R=\gamma(p+g),\quad w=R-V,\quad
 S=V+\lambda e^{-i\theta}w,\quad Q=R+\nu e^{-i\theta}w.            \tag{1}
$$
Here $0<\theta<\pi$ and $\lambda,\nu\ge1$. Thus $V,S,Q,R$ form a strictly convex positive trapezoid with parallel sides $VS,RQ$. We include parallelograms. The interior angle at $V$ is $\theta$.

Keep all four corners good as in [L175](fourgood.md). The lifts from each corner to the other three through the closed Jordan disk minus that corner must have range less than $\pi$. These tests are locally constant at the zeros of $(\delta(S),\delta(Q))$. They imply the positive clock order $V,S,Q,R$. Indeed the proof of [L174 §6](sidefan.md) uses only strict convexity at this step. For each target the arc $V$ to $R$ closed by its chord has winding one at nearby inward samples by the good base tests. If the target were off the arc, its own good test would give winding zero. Apply this first with base $RV$ and then with base $SQ$ to get the order.

**Claim.** If there is no all-good inscribed square, one compact connected family at this fixed gap contains all the following shapes, with all four vertices on the curve.

* A rhombus with $\theta<\pi/2$ and another with $\theta>\pi/2$.
* For every $0\le s\le1$, a right trapezoid with
$$
             \theta=\pi/2,\quad \lambda=1+st,\quad
             \nu=1+(1-s)t,\qquad t>0 .
$$

In particular the central choice $s=1/2$ gives a nonsquare rectangle. In every neighborhood of the **same point** of [L179 §2](arcflux.md), the claim holds with all four clocks in that neighborhood for each sufficiently small gap. The shape connecting the two types of rhombi may have unequal parallel sides. There is no inference that a rhombus is right-angled.

## 2. A uniform family of paths

Use $-1\le s\le2$ and $t\ge0$. Put $k=t/(1+t)$. The rows agree on shared boundaries.
$$
\begin{array}{c|ccc}
  s & 2\theta/\pi &\lambda&\nu\\\hline
  -1\le s\le0 &1+sk &1&1+(1+s)t\\
  0\le s\le1 &1&1+st&1+(1-s)t\\
  1\le s\le2 &1+(s-1)k&1+(2-s)t&1
\end{array}                                                       \tag{2}
$$
At $t=0$ each path starts at the square. At $s=-1$ and $s=2$ it follows unit rhombi toward the two possible collisions. Between them we let one parallel side grow while the other rotates, or let both grow with fixed direction.

For $g$ in a compact subinterval of $(0,1)$ the selected hits have $t$ uniformly bounded above. Otherwise take a sequence with $t\to\infty$. The base length is bounded below, so $\lambda,\nu$ remain bounded by size. In (2) the middle row is impossible. In the first row necessarily $s\to-1$, hence $\theta\to0$ and $S$ approaches $R$. The clock of $S$ then approaches that of $R$ by inverse continuity, and the intervening clock of $Q$ does too since the span stays below one by a fixed margin. This contradicts $|Q-R|\ge|w|$. In the last row $s\to2$ and $Q$ approaches $V$, forcing $S$ to approach $V$, also impossible.

At a gap with no all-good square the selected zeros stay away from $t=0$. Thus the signed reading
$$
           -\deg_{(p,t)}\big(\delta(S),\delta(Q)\big),\qquad t>0  \tag{3}
$$
is independent of $s$. At $s=1/2$ a positive rescaling of $t$ gives the rectangle degree. By L175 §5 this is the odd integer $Y$ under the exclusion hypothesis of §1. This homotopy does not identify the endpoints $1,-1,\infty$ of shape paths in the parallelogram plane. It uses the unequal parallel sides in (2).

## 3. A disk contact keeps the angle cut open

Suppose $X$ is a contact of an open interior disk of radius $D$ centered at $O=X+Dn$ with unit $n$. The following estimate does not require square exclusion. Assume the forward arc from $V$ to $R$ has diameter less than $D$. For any positive strictly convex all-good inscribed quadrilateral of the indicated order, **if $S=X$**, then
$$
          \angle VSR>\pi/2,\qquad
          \operatorname{circumradius}(V,S,R)\ge D .              \tag{4}
$$
It holds with $Q$ in place of $S$ too.

Indeed, as in L179 §1, the increment of argument on the complementary arc $R$ to $V$ is principal at $S$ and greater than $\pi$ at $O$. At some $Z=S+\tau n=V+u w$ it is exactly $\pi$, with $0<\tau<D$, $0<u<1$. The unique nearest boundary point to $Z$ is $S$, so $\tau<\min(u,1-u)|w|$. Thus $S$ lies strictly in the disk of diameter $VR$ by the triangle inequality through $Z$ to the midpoint. This proves the angle statement.

Write $C$ for the circumcenter and $\rho$ for the circumradius. Averaging the two squared endpoint distances to $O$ with weights $1-u,u$ and doing the same for $C$ gives
$$
  D^2-(D-\tau)^2\le u(1-u)|w|^2
        =\rho^2-|Z-C|^2=2\tau(C-S)\cdot n-\tau^2.
$$
Hence $\rho\ge(C-S)\cdot n\ge D$. In particular $\pi-\angle VSR\le\arcsin(|w|/(2D))$.

In (1) both far corners are excluded from the open diameter disk, since $|S-V|,|Q-R|\ge|w|$. Consequently if an arc $I$ is bounded by two contacts and $h_0$ satisfies L179 §2, **the restriction $S\in I^\circ$ of (3) equals $\mu(I)$ for every $0<g\le h_0$ and every $s$**. The proof uses the same homotopy with (4) excluding endpoint crossings, then L179 at $s=1/2$.

## 4. A connected family and a physical prescription

For the full gap count or any nonzero restricted count, one compact connected subset of the hits projects onto the whole $s$ interval. Otherwise each component of the compact hit set has a clopen neighborhood missing a parameter fiber, since components are intersections of clopen neighborhoods in a compact Hausdorff space. Refine a finite such cover to a disjoint clopen partition. Each part has constant degree in $s$ by local isolation and homotopy. Missing a fiber makes that degree zero, contradicting (3). Choosing a small odd arc from L178 §5 and then a small $h_0$ as in L179 gives the neighborhood claim.

One can prescribe **physical base length** instead of gap. For an odd arc $I$ fix
$$
                  0<r<\min_p|\gamma(p+h_0)-\gamma(p)|.
$$
Use $0<g<h_0$ and take the degree of
$$
                 \big(\delta(S),\delta(Q),r-|w|\big)
                         \quad\text{in }(p,t,g).                  \tag{5}
$$
The last output has opposite signs near the two ends of the gap range. Its zeros stay in a compact band, so §2 bounds $t$. Homotope the last output to $h_0/2-g$. Eliminating this decreasing coordinate gives (3) at gap $h_0/2$ and hence $\mu(I)$. Again one compact connected family meets every $s$. In particular both kinds of rhombi occur with **every side equal to $r$**. One can prescribe the diameter of the positive arc $V$ to $R$ instead, by using that continuous diameter in place of $|w|$ in both displays.

## 5. A signed test with squares

For a positive polygon with no selected square at the chosen gap, the same homotopy applies on the whole clock. The common value of (3) is the signed sum of all-good square labelings with span below $g$, by L175 §5. The [checker](../RHOMBFAN.md) compares that prediction with seven separate path calculations.

Here are unsigned contact counts on the six-edge polygon of L175. The two rhombus columns distinguish the angle at $V$. The five right trapezoid columns give the ratio of the increases of $\lambda,\nu$ above one. The second column is the common signed reading, including the minus in (3).
$$
\begin{array}{r|r|rr|rrrrr}
 6g&\text{degree}&\text{acute}&\text{obtuse}&1:0&2:1&1:1&1:2&0:1\\\hline
 0.7&0&0&0&0&0&0&0&0\\
 2.3&1&1&3&1&1&1&1&1\\
 2.5&0&2&2&2&2&2&2&2\\
 3.0&1&1&3&1&1&1&1&1\\
 3.7&1&3&5&1&1&1&1&1\\
 4.9&1&7&5&7&5&9&7&5\\
 5.7&1&1&1&13&13&15&13&9
\end{array}
$$
In particular the near-full span has many more rectangles than rhombi. The homotopy balances their signs and supplies no bijection between individual hits.
