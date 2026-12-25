# L12 • Can one continuous family cross the entire cylinder?

**Working proof notes.** The general exclusion remains open in this analysis. Sections 1–3 use only the Jordan property unless a local hypothesis is stated. Sections 4–6 give an explicit example and a reproducible interval calculation. No priority claim is intended.

## 1. What has to be excluded

Let $\gamma$ be an injective counterclockwise traversal of a Jordan curve on $\mathbb R/\mathbb Z$, with bounded complementary domain $\Omega$. Set

$$
P=\gamma(t),\quad Q=\gamma(t+g),\quad 0<g<1,\qquad
R=P+J(Q-P),\quad S=Q+J(Q-P)
$$

where $J$ rotates by $+\pi/2$. A directed chord is **eligible** if $R,S\in\Omega$. The segments may leave the domain. A **sweep** here is a continuous path of eligible pairs indexed by $0<s<1$ with $g(s)\to0$ as $s\to0$ and $g(s)\to1$ as $s\to1$. Backtracking is allowed. Neither endpoint needs a limit.

The input to L12 is the path in [Cole Hugelmeyer, *Inscribed Squares and Relation Avoiding Paths*, proof of Theorem 1](https://arxiv.org/pdf/2301.01340#page=6), before the outward perturbation. A square-free Jordan curve would admit such a path. Ruling out all such paths would suffice. There is no need to assume the converse.

For $O\in\Omega$, let $\Delta_O$ be the continuous change in argument about $O$ along the **forward boundary arc** from $P$ to $Q$. For fixed $O$, a lift of the boundary argument has form $2\pi t+h_O(t)$ with $h_O$ continuous and periodic. Thus $\Delta_O$ tends uniformly in $t$ to $0$ and $2\pi$ at the two ends. At $\Delta_O=\pi$ the point $O$ lies on the open segment $PQ$. This is the fixed-observer argument in L12.

## 2. Two observers that travel with the chord

Close the forward arc by the straight segment $Q\to P$, giving a loop $C$. It may cross itself. Define

$$
k_X=\operatorname{wind}(C,X)=\frac{\Delta_X-\pi/4}{2\pi},
\qquad X\in\{R,S\}.
$$

Both added corners see the straight return segment turn through $-\pi/4$. Neither can meet the segment or the boundary arc. The two integers are locally constant by homotopy invariance, hence **constant on any connected eligible family**. Closing the complementary forward arc $Q\to P$ by the opposite segment gives winding $1-k_X$.

### A necessary time order on every Jordan curve

Freeze the observer at $O=X(s_0)$ at any one stage. There $\Delta_O=\pi/4+2\pi k_X$.

- If $k_X\le0$, some **strictly later** base chord contains $O$ in its open segment.
- If $k_X\ge1$, some **strictly earlier** base chord does.

Indeed, at the specified end the fixed-observer angle is on the opposite side of $\pi$. Continuity in $O$ at $s_0$ extends the conclusion to a small open disk about $X(s_0)$. Each point in that disk can have its own crossing time.

The same choice of earlier or later works at **every stage** for that corner. Iterate the rule for one corner. In the later case we obtain $s_0<s_1<\cdots$ with $X(s_j)\in(P(s_{j+1}),Q(s_{j+1}))$. These times must tend to 1. A limit strictly inside the time interval would put an added corner on its own closed base by continuity, impossible for a nonzero square. The earlier case runs to 0. This gives an ordered chain of contacts accumulating at collapse. Its existence alone gives no contradiction.

### A quantitative detour

Write $\ell=|Q-P|$. Nonzero winding places $X$ strictly inside the convex hull of the corresponding boundary arc, since a separating line would force winding zero. The farther of $P,Q$ is at distance $\sqrt2\,\ell$ from $X$. If the arc had diameter at most that distance, the closed disk of that radius about the farther endpoint would contain its convex hull with $X$ on the disk boundary. This is impossible. Consequently

$$
k_X\ne0\ \Longrightarrow\ \operatorname{diam}(\text{forward arc})>\sqrt2\,\ell,\qquad
k_X\ne1\ \Longrightarrow\ \operatorname{diam}(\text{complementary arc})>\sqrt2\,\ell.
$$

For each corner at least one of these applies along the whole family. Thus a sequence $g_n\downarrow0$ at which **every** forward arc of gap $g_n$ has diameter at most $\sqrt2$ times its chord rules out a sweep. Apply the bound at $g_n$ and at $1-g_n$ to force $k_X=0$ and $k_X=1$.

## 3. Where local graph structure suffices

**Claim.** A sweep cannot have a local graph accumulation point at each end, even if they are different points. In particular no polygon or locally monotone Jordan curve admits a sweep. Square existence in the latter class is already known from Stromquist, as reviewed in [Matschke, introduction](https://arxiv.org/abs/1001.0186).

At a graph point choose rotated coordinates in which the curve traverses a continuous graph toward increasing horizontal coordinate, with the interior above. Along a subsequence approaching the point the entire short arc and both added corners lie in the graph neighborhood, by continuity and collapse.

At $g\to0$ the base runs left to right. Both corners are above its supporting line and above the local graph. Upward rays from them miss the entire closed loop, so $(k_R,k_S)=(0,0)$.

At $g\to1$ the short arc is the complementary arc. Its two windings would therefore both equal 1. This forces $R,S$ strictly inside its convex hull. The horizontal width of this hull is exactly the horizontal separation of $P,Q$, since the short arc is a graph over the endpoint interval. But $S-R=Q-P$. Two strictly interior points cannot span that full width. This proves the claim.

In particular, if the winding pair is $(0,0)$ then **every** accumulation point at the gap-one end must fail the local graph condition. For any other pair, every accumulation point at the gap-zero end must fail it. That is where the argument stops on an arbitrary curve.

## 4. A spiral that defeats two possible shortcuts

**Example.** Every directed arclength gap in $(0,1)$ occurs with winding pair $(0,0)$ on this one curve. Nevertheless **no sweep exists**. Matching the two integers and the gap can lose the information needed to connect two families.

Identify the plane with $\mathbb C$. Put

$$
w=5/2,\qquad c=11(1+i)/20,\qquad U(t)=e^{-(1+iw)t}\quad(t\ge0).
$$

Start at 0, travel outward along $U$ with $t$ decreasing to 0, follow the straight cap $1\to c$, then return to 0 along $cU$ with $t$ increasing to infinity. The radius-preserving homeomorphism $z\mapsto z\exp(-iw\log|z|)$ extends over 0 and untwists the arms into rays. It preserves orientation by varying $w$ continuously from zero. Write its angular coordinate as

$$
T(z)=\arg z-w\log |z|\pmod{2\pi},\qquad
\phi=\pi/4-w\log|c|\in(1.41,1.42).
$$

On the cap $z=1+u(c-1)$ the phase increases from 0 to $\phi$, since

$$
|z|^2 T'(u)=\Im c-w[\Re(c-1)+u|c-1|^2]\ge0.4125.
$$

The cap stays in the right half-plane, with radius at least $\Im c/|c-1|>0.77$. Thus the untwisted curve bounds a simple sector with a radial outer boundary. Interior points have $0<T<\phi$. With radius below $0.77$ that condition also suffices. Use the real representative $T\in[0,\phi]$ throughout the punctured closed domain.

Neither endpoint of an eligible chord can be the tip. At $P=0$ we would have $R=iQ$, and at $Q=0$ we would have $S=-iP$. Either would require phase separation $\pi/2>\phi$. Thus cutting the boundary at the tip gives a linear order of the endpoints that cannot change along an eligible path.

### Two continuous families

Use normalized arclength. Put $v=\sqrt{1+w^2}$, $d=|1-c|$, $L=d+v(1+|c|)$. For $z=Q/P$ define

$$
a=R/P=1+i(z-1),\qquad b=S/P=z+i(z-1).
$$

**Across the cap.** Take $P=U(t),\,Q=cU(t)$ for $t\ge0$. Here $a=0.45-0.45i$, $b=0.10i$. Both have phases strictly inside the sector and radii below $0.64$. Multiplication by $U(t)$ preserves phase and decreases radius. At $t=0$ the loop doubles back along the cap, so the winding pair is $(0,0)$ throughout. Its gap is

$$
g=1-v(1+|c|)e^{-t}/L\ \in [d/L,1),\qquad 0.1292<d/L<0.1293.
$$

**Through the tip.** Take $P=cU(t),\,Q=U(t+2)$ for $t\ge1$. Now $z=U(2)/c$. Both $Pa,Pb$ have strictly interior phases and radii below $0.77$. Also $|z|<0.18$, $\Im z>0$, and $\Im a,\Im b<-0.75$. These inequalities are checked in the companion program.

After division by $P$ the loop consists of $U(s)$ going in, $zU(s)$ going out, and the segment $z\to1$. The first arm has imaginary part at least $-0.75$ by $|\sin(ws)|\le ws$ for $0\le s\le0.30$ and $e^{-0.30}<0.75$ thereafter. The other pieces satisfy the same bound. Both observers are below the entire loop, so again the winding pair is $(0,0)$. Its gap is

$$
g=v(|c|+e^{-2})e^{-t}/L\ \in (0,g_*],\qquad 0.1645<g_*<0.1646.
$$

At $g=0.15$ both families are available, with opposite order on the punctured boundary. This separates them. To exclude a third route we need another argument.

### Every interior point is already covered by one family

Here is a stronger failure of the observer test. At time $t>0$ the **open base** across the cap consists exactly of the points

$$
U(t)\,[1+u(c-1)],\qquad 0<u<1.
$$

Untwisting preserves radii and turns multiplication by $U(t)$ into ordinary radial scaling by $e^{-t}$. At each phase $\theta\in(0,\phi)$ the cap has exactly one point, of radius $\rho(\theta)$, by strict monotonicity. An arbitrary interior observer of radius $r$ at this phase therefore lies on exactly one of the displayed bases, at

$$
t=\log(\rho(\theta)/r)>0.
$$

So the open bases for $t>0$ are pairwise disjoint and fill the entire domain exactly once. They still miss every gap below $d/L$. Even a single continuous family covering **all** interior observers, plus a second family supplying the missing gaps with the very same winding pair, fails to produce an end-to-end path.

This also realizes the recursive contact chains of Section 2. Let $\tau_R,\tau_S>0$ be the unique base times of the two added corners at time zero. Multiplying by $U(t)$ shows that the corners at any time $t$ lie on the bases at $t+\tau_R$ and $t+\tau_S$. Any sequence of corner choices works indefinitely and approaches the tip. Thus recursion in one time direction is compatible with strict eligibility all the way to collapse.

## 5. A barrier for every route on this spiral

Keep full turns in the angle about the tip. Define the continuous lifted angle $\beta$ on eligible pairs by

$$
x=\log|Q/P|,\qquad \beta=wx+T(Q)-T(P),\qquad z=e^{x+i\beta}.
$$

The cap family has $\beta=\pi/4$ and the through-tip family has $\beta=-5-\pi/4$. Reduction modulo a turn loses information.

**First bound.** Every eligible pair has $|x|<4$. For $x\le-4$, $b=-i+(1+i)z$ lies within $\epsilon=\sqrt2e^{-4}$ of $-i$. For $x\ge4$, $a/z=i+(1-i)/z$ is equally close to $i$. The phase error in either case is at most $v[-\log(1-\epsilon)]$ by the power series for the complex logarithm and Cauchy–Schwarz. This is less than $\pi/2-\phi$. The phase difference of $S,P$ or of $R,Q$ would be outside $[-\phi,\phi]$ modulo a turn.

**Finite inequalities.** The following are necessary conditions verified by `L12_check.py`. Arm 0 is outward, arm 1 inward. The last row covers the cap as well.

| Location of $P,Q$ | Constraint |
|---|---|
| Arms 0, 0 | $0<\beta<0.36$ |
| Arms 1, 1 | $\beta<0$ |
| Arms 0, 1 | $\beta>0.70$ |
| Anywhere | $\beta\ne\pi/6$ |

For the first three rows, $\beta=wx+(k-j)\phi$ on arms $j,k$. Test both $j\phi+T(a)$ and $j\phi+T(b)$ for membership in $[0,\phi]$ modulo a turn. For the final row fix $\beta=\pi/6$. Require $|\beta-wx|\le\phi$ as well as $T(a),T(b)\in[-\phi,\phi]$ modulo a turn. These are only necessary tests, so discarding every candidate at this angle suffices.

**Why the ends lie on opposite sides.** If $g\to1$, the endpoints coalesce along subsequences. A reverse short chord at a regular point cannot be eligible. In a local tangent graph chart its quarter-turn displacement points to the exterior to first order, while the graph deviates from the tangent by $o(\ell)$ over the chord scale.

The cap corners have positive turns, verified by the two tangent determinants in the checker. At a corner, pairs on a single branch obey the preceding argument using its smooth extension, with the local domain on the interior side of that extension. For a straddling reverse chord, write $u,v'$ for the incoming and outgoing unit tangents. Relative to the corner, $Q=-h u+o(h)$ and $P=k v'+o(k)$ for $h,k\ge0$. The interior tangent wedge requires $\det(v',R)+\det(u,S)\ge-o(h+k)$, whereas substitution gives

$$
\det(v',R)+\det(u,S)=-(h+k)(1+u\cdot v')+o(h+k).
$$

The turns are strictly less than $\pi$, a contradiction. Thus only the spiral tip remains. The same-arm bounds force forward order on each arm, so an approach to gap one must be from arm 0 to arm 1. Hence $\beta>0.70$ near that end and $P$ precedes $Q$ on the cut boundary throughout the path.

At $g\to0$ any non-tip accumulation gives $\beta\to0$ along that subsequence. Near the tip, the fixed order excludes arm 1 to arm 0, and arm 0 to arm 1 would give gap tending to one. On the same arm $\beta<0.36$. By compactness these alternatives force $\beta<0.36$ near the gap-zero end. Continuity now requires $\beta=\pi/6$, excluded above. This proves the claimed example with the finite calculation.

## 6. Reproduction and scope

Run `python3 L12_check.py` with Python 3.10 or later and assertions enabled. The script uses only the standard library. It checks 1,104 interval boxes including parent boxes. No grid-density assumption is used.

- All interval endpoints are rounded outward to multiples of $2^{-72}$. The code bounds Taylor remainders after range reduction for exponentials, sine, cosine and logarithms. It bounds $\pi$ with Machin's formula and alternating series.
- Each test bisects $[-4,4]$ until all intervals are either excluded or in the permitted range. Phase membership uses the horizontal projection after rotating to center the allowed cone. The cone has width below $\pi$. Near zero modulus an inconclusive test requires further subdivision.
- At equal-arm $x=0$ the endpoints coincide. To control the prohibited side arbitrarily close to zero, use the continuous phase $F(a)=\arg a-w\log|a|$ near $a=1$. There $dF(a(x))/dx=(1+w^2)\Re(z/a)>0$. The checker bounds the derivative sign and keeps $|F|<1$ to prevent wrapping. The wrong side of zero therefore points out of the sector.
- A separate interval calculation using `mpmath.iv` also checked the arm bounds and excluded $\pi/6$. The supplied integer implementation is self-contained. The checks address the explicit inequalities. The topological arguments above require separate review.
- Open `L12_spiral.html` in a browser with JavaScript enabled to compare the two families. The sliders plot sampled curves for illustration.

**Why this stops short of a general proof.** A general Jordan curve need not have an unusable tip, a narrow phase sector, or the indicated arm order. On the circle of radius 1 centered at 1, mark 0 and set $P=1+e^{-i\pi/6},\,Q=1+e^{i\pi/6}$. Then $R=P-1,\,S=Q-1$ lie strictly inside, each at distance $2\sin(\pi/12)<1$ from the center. The lifted angle about 0 is exactly $\pi/6$. Rotating the configuration about the center makes any boundary point an eligible endpoint. This defeats the universal angle test even though the local graph proof excludes a sweep on the circle.

The spiral refutes the inference from all gaps with matching windings to one sweep. It is rectifiable and supplies no counterexample to the square peg conjecture. The outstanding step is to obstruct a connection between the two ends inside the eligible set without relying on a distinguished tip. A promising test would have to couple the two ends. The cap family already realizes the entire forward recursion by itself.
