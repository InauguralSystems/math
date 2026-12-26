# A54 · Right triangles with prescribed suffix winding

Status: Proof draft

Suppose a Jordan curve has no square in positive cyclic order. All ordered squares of nearby smooth approximations would then have to collapse. We can measure the parity of those collapsing squares on the original curve, with **one further corner on the curve** in addition to the two ends of a chord. The fourth corner is a moving observer, and the part of the boundary between the second and fourth contacts carries an integer.

## 1. Statement

Let $p:\mathbb R/\mathbb Z\to\mathbb C$ be a positively oriented Jordan parametrization. For $s\in S^1$, $0<h<1$ put
$$
 a=p(s),\quad d=p(s+h),\quad b=a-i(d-a),\quad c=d-i(d-a).
$$
Thus $a,b,c,d$ are in positive geometric square order. Define the normalized forward arc
$$
 \alpha_{s,h}(u)=\frac{p(s+uh)-a}{d-a},\qquad 0\le u\le1 .
$$
The right-triangle condition is
$$
 \alpha_{s,h}(u)=-i,\qquad 0<u<1. \tag{1}
$$
The time $u$ is unique at any such $(s,h)$. On a square-free curve $c$ is off the whole trace whenever (1) holds. Define $k$ to be the winding number about $c$ of the suffix $p|_{[s+uh,s+h]}$ closed by the straight segment $d\to b$. In normalized coordinates this is the winding about $1-i$ of the arc from $-i$ to 1 closed by $1\to-i$. That chord misses $1-i$.

**Claim.** If the Jordan curve has no square, there exist a fixed odd integer $k_1$ and a fixed even integer $k_0$ such that, for each $j=0,1$, (1) with $k=k_j$ has nonzero mod-two degree in $(s,u)$ at **every** prescribed $h\in(0,1)$. Each class connects every prescribed pair of gap levels by a compact connected set of genuine three-contact configurations confined between those levels. The two classes may also each be refined by fixing whether $c$ lies in the interior or exterior and by fixing the winding about $c$ of the prefix closed by $b\to a$. These additional labels need not be the same in the two classes.

In particular, to force a square it would suffice to find one continuous winding-one closed loop of forward chords on which no three-contact configuration has odd suffix winding. The start parameter need not be monotone on this loop. For a graph of chord gaps $h=h(s)$ this follows already by varying the constant gap continuously to $h(s)$ in (1).

Absence of squares inscribed in positive cyclic order suffices if we drop the optional labels recording the side of the curve and the prefix winding. See §5. Degrees assigned to a class always mean the degree on an isolating neighborhood of its entire zero set, allowing nonisolated solutions.

## 2. The mixed degree

Fix $h$. Work on
$$
 (s,u,v,\lambda)\in S^1\times\{0<u<v<1\}\times(0,R),
$$
where $R$ exceeds $2+\max_{s,t}|\alpha_{s,h}(t)|$. Consider the four real equations
$$
 \alpha_{s,h}(u)+i=0,\qquad
 \alpha_{s,h}(v)-\big(1-i-i\lambda\big)=0. \tag{2}
$$
Their mod-two degree $D(h)$ at zero is defined. There are no boundary zeros. The faces $u=0$, $v=1$, $u=v$ cannot meet the targets, the large face $\lambda=R$ is excluded by size and $\lambda=0$ would give a square. Enlarging $R$ never affects the degree. These arguments work uniformly over any closed subinterval of gaps.

We claim $D(h)=1$ for a square-free curve. Here are details establishing the parity input, to distinguish it from a count of all labeled squares.

Take a smooth positively oriented embedded approximation $P$ sufficiently close in the given parameter. Such approximations can be taken among interior conformal circles. If $F$ is a Riemann map of the disk onto the bounded region, Carathéodory extension and approximation of a circle homeomorphism by smooth increasing diffeomorphisms give $P(s)=F(r e^{i\phi(s)})$ with $r<1$ and arbitrarily small uniform error. For fixed $h$ the chord denominators of $p$ are bounded away from zero. The degree (2) therefore stays the same for $P$ by uniform closeness on the compact domain, using a common sufficiently large $R$.

All positive cyclic squares of such approximations have their four parameters in a single circular interval of length less than $h/2$ once the approximation is sufficiently close. Otherwise a convergent subsequence of counterexamples has either a genuine positive cyclic square in the limit or four identical limiting parameters, by injectivity. Both are impossible.

For a smooth positively oriented embedding, consider the configuration space of four distinct parameters in positive cyclic order, modulo a simultaneous cyclic relabeling. Use the square equations
$$
 C-B-i(B-A)=0,\qquad D-A-C+B=0
$$
on the four images. Their common kernel in $\mathbb C^4$ is invariant under cyclic relabeling and forms the linear space of positively oriented squares with collapse included. Thus these equations give a rank-four section on the free quotient, using the quotient of $\mathbb C^4$ by this kernel as fiber. Take its mod-two degree. All zeros stay away from collisions throughout a smooth compact family of regular embeddings. Any limiting collision would coalesce all four parameters at one point, where uniform strict monotonicity of a local projection contradicts equality of opposite sums in cyclic order. This is the usual isolated parity argument of [L5](../../../../lemmas/topology/L05-isolated-parity.md).

For the chosen $P$ this quotient degree is one. Indeed we can deform its parametrization to constant angular speed, then normalize by a direct similarity and let $r$ decrease to zero in
$$
 (F(r e^{2\pi i s})-F(0))/(rF'(0)).
$$
This extends smoothly at zero to the circle and is a compact family of regular embeddings. Continue to a noncircular ellipse by a positive linear stretch. Here the unique positive cyclic square up to cyclic relabeling is transverse. To check this, the ellipse has equation $Q(x,y)=a_1 x^2+a_2 y^2=1$ for distinct positive coefficients. In the space of squares parametrized by center, radius and angle the two opposite differences of $Q$ give independent center equations. With center zero the sum and difference of the two remaining values prescribe the positive radius and $\cos(2\theta)=0$, with independent derivatives there. Transversality of the square space to the four ellipse equations is equivalently transversality of the four-time equations, by the tangent-space criterion. Hence the quotient degree is odd, with no transversality assumption on $P$.

For $P$ vary the gap $t$ of (2) from a sufficiently small $t_0>0$ to $h$. At $t_0$ the normalized forward arcs are uniformly close to the straight interval by regular differentiability, so (1) has no solutions and the mixed degree is zero. Take $t_0$ also so small that no square of $P$ fits in an interval of that size. Choose $R$ uniformly over $t\in[t_0,h]$. Summing boundary degrees modulo two on the five-dimensional prism gives the change in the mixed degree as the degree on the face $\lambda=0$. The other faces have no zeros. For this identity one may approximate the section by one transverse on the prism and its boundary faces while avoiding zeros on the intersections of faces. The resulting compact one-manifold has even boundary.

At $\lambda=0$ the parameters are
$$
 s,\quad s+ut,\quad s+vt,\quad s+t .
$$
They are smooth local coordinates on the cyclically labeled configuration space. The normalized residuals divide linear square equations by the nonzero chord $D-A$, an invertible change of fiber. Each cyclic square orbit lies in the displayed chart exactly once for small $h$, since it has a unique gap containing the exterior of its very short parameter interval. More precisely, choose $0<h<1/2$ for this computation, so the unique large gap exceeds $1-h/2$ and the other three gaps are each less than $h/2$. Then exactly one cyclic labeling has forward span below $h$, and its span exceeds $t_0$. This remains so on neighborhoods of the compact zero set. By excision the face degree is the quotient degree, hence one. This proves $D(h)=1$ for the square-free original curve at any such small gap. Homotopy in $h$ on the original curve proves the assertion on the full open gap interval.

## 3. From the mixed degree to an integer on triples

For a fixed gap $h$ write $m_k$ for the mod-two degree of the first complex residual in (2) on an isolating neighborhood of the solutions of (1) with suffix winding $k$. These are compact, mutually separated classes. Indeed the suffix winding is locally constant on the compact solution set by the missing fourth point. Only finitely many values occur at any one gap. The total degree is zero, since the boundary values at $u=0,1$ are constant and $\alpha_{s,h}(u)$ can be deformed to $u$ keeping those ends fixed. Thus
$$
 \sum_k m_k=0\pmod2.
$$

The essential formula is
$$
 D(h)=\sum_k k\,m_k\pmod2 . \tag{3}
$$

To see it, write $v=u+(1-u)w$, $0<w<1$. For a fixed solution of (1), the second complex residual on $(w,\lambda)\in(0,1)\times(0,R)$ has degree $k$ modulo two. Its bottom edge traces the suffix translated by $-(1-i)$, and its two sides and top complete a return path homotopic to the translated closing chord off zero. For example all three return segments and the closing chord lie in the upper closed half-plane, and their convex hull avoids zero. In coordinates translated by $-(1-i)$ the ends are $-1,i$, and their translates by $iR$ form the other two corners. The convex hull lies in $y-x\ge1$. The winding formula for planar degree gives the result.

For details when the first equations are singular, the second residual misses zero on its fiber boundary uniformly over the compact base zero set. It continues to do so on disjoint open neighborhoods of the finitely many classes preserving the same fiber degrees. On these neighborhoods perturb only the first two real equations slightly to be smooth and transverse with finitely many roots and no others outside. The mixed degree stays fixed because the boundary exclusions persist. Near each of those finitely many roots one may freeze the base argument of the second residual at the root, by continuity and the fiber boundary exclusion. Product degree then gives (3). No genericity of the original contacts is needed.

In fact, orient the variable blocks by $(s,u)$ and $(w,\lambda)$, and use the usual orientation of each complex plane. The signed mixed degree is the sum of the signed contact degrees weighted by $k$, by the same winding and product calculation. The parity argument suffices to show this integer is odd under the hypothesis. The [finite computation](../SUFFIX.md) also illustrates how a boundary square can change this integer as the gap varies on a polygon.

It follows that the sums of $m_k$ over even and odd $k$ are both one. The same construction allows refinements by the two other labels in §1 because they too are locally constant on the compact zero set. On a closed interval of gaps this classification remains locally constant on the full compact zero set. By homotopy invariance and excision, each refined degree is independent of the gap. Choose one nonzero refined class of each parity at $h=1/2$. They work at every gap, including arbitrarily small gaps.

## 4. Connections and exclusions

For either chosen refined class and any compact gap interval $[a,b]\subset(0,1)$, some connected component of its solutions spans both levels. Otherwise by compactness there is a partition of the zero set into two disjoint compact sets containing the solutions at $a$ and $b$ respectively. One way to obtain the partition is to use equality of quasi-components and components in a compact Hausdorff space, then finite subcovers. On an isolating neighborhood of the first set the degree would change from one at $a$ to zero at $b$. This is impossible.

There is also one connected set covering **all** gaps. Take compact continua spanning $[1/n,1-1/n]$ for $n\ge3$. Inside each choose nested subcontinua spanning the smaller intervals, by the same compact separation argument applied to the portion of a continuum in a smaller band. Indeed a partition separating the lower and upper level sets there would extend to a disconnection of that continuum by attaching the portions below and above. Pass to a diagonal Hausdorff limit on each fixed compact band. The resulting continua are nested, connected, and stay in the refined class by compactness on each band. Their union works. No path selection follows.

Finally, the same degrees hold on any essential closed loop of chords of odd winding in the open cylinder. For winding one pull the first residual back by the map $(r,u)\mapsto(s(r),h(r),u)$ and deform the loop to the constant-gap standard loop. The compact-class boundary exclusions persist. For general winding the final loop covers the standard loop that many times algebraically. Modulo two this proves the assertion.

In particular an odd class gives actual ordered contacts $a,b,d$ such that $c$ is strictly inside the convex hull of the **suffix**, which is stronger than using only the full forward arc. Thus some suffix point has distance from $a$ strictly greater than $\sqrt2\,|d-a|$, by strict convexity of the disk about $a$ through $c$. Finding a single winding-one loop on which this suffix condition fails for all right triangles suffices. A stronger obstruction would have to rule out one of the connected families with its integer and its interior/exterior label simultaneously fixed.

## 5. A finite partition test allowing arbitrary roughness inside the pieces

Here is an application in the spirit of the localized changes in [A50](nowhere.md). The pieces here only have to meet at their ends. Compare the cover by open intervals in [A52](sectors.md). Partition the cyclic parameter into finitely many nondegenerate proper intervals by marked points. Assume the following two hypotheses.

1. Each piece lies in a sector of opening strictly less than $\pi/2$ at its initial point, and in a sector of opening at most $\pi/2$ at its final point. The two sectors may be unrelated. For the initial sector it also suffices that the angular separation between any two nonzero rays to the piece be strictly less than $\pi/2$, without a uniform margin.
2. At each mark $p_*$ there is a sequence of radii $r\downarrow0$ such that the incoming and outgoing subarcs from $p_*$ up to their respective first hits of the circle of radius $r$ are within $o(r)$ of two radial segments of length $r$. The two directions may vary but stay separated by an angle bounded below by some positive constant. This holds, for example, at marks having distinct one-sided outgoing tangent rays. Local graph structure at a mark suffices in place of this hypothesis.

Then the curve inscribes a square in positive cyclic order. No regularity or control of small subarcs away from the marks is assumed.

To prove this, call an interval $[s,s+h]$ bad if (1) holds and $c$ lies **strictly** inside the convex hull of the suffix. A nonzero suffix winding always gives such an interval, by separation. No prefix of a piece is bad since $b,d$ seen from $a$ would be perpendicular. No suffix of a piece is bad either, since $a,c$ seen from $d$ are perpendicular and the ray to $c$ would have to be strictly interior to the sector. Thus all intervals from a mark to any point of the next piece and from any point of the preceding piece to that mark are safe.

We connect these two sets of intervals around each mark. Let $A_r,D_r$ be the two first hits from hypothesis 2 in traversal order. First hold $s$ at $A_r$ and move the other endpoint from the mark to $D_r$. Then hold $D_r$ fixed and move the first endpoint to the mark. For small radii in the specified sequence none of these intervals is bad. Otherwise translate and rescale at the mark, pass to limits and obtain distinct unit directions $e,f$ with
$$
 a=xe,\qquad d=yf,\qquad 0\le x,y\le1,\qquad \max(x,y)=1 .
$$
The two limiting endpoints have positive separation. The limiting $b$ is either on $[0,e]$ or on $[0,f]$ by which incident subarc supplied the contact. In the latter case the suffix is confined to a shrinking neighborhood of $[0,f]$, so $b,c,d$ must all lie on that segment. This is impossible for three vertices of a nondegenerate square. In the former case $b-a$ is nonzero and parallel to $e$, giving $x=y(f\cdot e)$ by perpendicularity. Therefore $x<1$ and $y=1$. If $e,f$ are collinear the limiting convex hull is a line, which cannot contain $c$ as well as $a,b,d$. Otherwise the line through $d=f$ parallel to $e$ meets the triangle $\operatorname{conv}\{0,e,f\}$ only at $d$. But $c$ lies on that line, differs from $d$ and would belong to this triangle, again impossible. This argument uses only closed hull containment in the limit. At a local graph mark one can instead connect across any small neighborhood over which the graph projection is strictly monotone. Indeed $b,c$ would have to span the whole projected width since $c-b=d-a$. This contradicts strict hull membership for $c$.

These connections give an essential closed loop of intervals. In each piece expand from its initial mark to the entire piece by moving the final endpoint forward. Then shrink to the incoming first hit at the next mark by advancing the first endpoint. Use the connecting path there and continue. First and last endpoints each make one lap, and all gaps lie strictly in $(0,1)$. No interval on this loop is bad, contradicting §4.

For positive cyclic order alone, a slight clarification is needed. The mixed degree in §2 does not require absence of other squares. At the triple contacts in (1), only hits of $c$ on the **suffix** would have positive cyclic order. Therefore if only such squares are excluded the winding $k$ still exists and all steps using $k$ alone hold. Drop the optional refinements by side of the whole curve or prefix winding in §3. This proves the asserted order.

As a geometric special case, suppose a diametral line meets the curve only at a diameter pair $p,q$, and the two open arcs lie in opposite half-planes about the line. Then both sector conditions in 1 hold for this two-piece partition. Indeed every other point projects strictly between $p,q$ by maximality of the diameter, and both open arcs stay to one side of their chord. The local hypothesis 2 is needed only at $p,q$. The interior of either arc can include arbitrarily complicated winding or the changes from A50.

### Two relaxations

For condition 1 one can instead use the chronological angular test of [A53 §1](sweeps.md) on each piece. Require strictness at equal positive distances at the initial end. At that end, a hit of $b$ before $d$ in (1) requires an angular rise of exactly $\pi/2$ between rays of equal length. At the final end $d$, all directions from $d$ to points between $a$ and $d$ are in a semicircle and rise by at most $\pi/2$ from the direction to $a$. Thus these directions are in an angular interval of length at most $\pi$ with upper end at most $\arg(a-d)+\pi/2$. The direction to $c$ is $\arg(a-d)+\pi/2$ modulo $2\pi$, which cannot be strictly inside this sector. This gives the two safe families used above.

For condition 2 there is a further local option independent of tangent rays. Translate the mark to zero. At arbitrarily small radii $r$ use the incoming and outgoing arcs from the mark up to their respective first circle contacts $A_r,D_r$. On the same two connecting paths of intervals as before, require that for the endpoints $a,d$
$$
 a\cdot d\le0 \quad\text{or}\quad \det(a,d)\ge0.
$$
Only pairs with $a=A_r$ or $d=D_r$ are tested. In particular two arms lying in sectors separated by at least a right angle qualify.

Indeed put $x=|a|,y=|d|$, so $\max(x,y)=r$. A bad interval would have $|b|\le r$ and $|c|<r$. If $a\cdot d\le0$, then
$$
 |b|^2=x^2+|d-a|^2+2\det(a,d)\ge x^2+(x-y)^2,\qquad
 |c|^2\ge y^2+(x-y)^2.
$$
When $y=r$ the second inequality is impossible. When $x=r$ the first forces $y=r$ as well. If $\det(a,d)\ge0$ both squared norms are strictly greater than their corresponding $x^2,y^2$, since $|d-a|>0$. This too is impossible. Thus the connection argument works with any of these options independently at each marked point.

## 6. Relation to the open problem

The proof uses only the positive cyclic sector in the four-time equations. Counting all four cyclic relabelings with no restriction on span would erase the parity. Unlike an isolated polygonal witness, (3) is a parity statement on the hypothetical original curve. It does not exclude the possibility of the two required spanning families. No general square theorem is claimed.

[Exact fixed-gap computations and comparisons with square counts](../SUFFIX.md)
