# A144 · Prescribing a direction at a hull corner

Status: Proof draft

Suppose a positively oriented Jordan curve $\Gamma$ contains no square. Assume every gap off its convex hull boundary projects between the ends of its hull chord on that line. By [L164 §1](cornercone.md), some corner $O$ of exterior turn at least $\pi/4$ has **odd** local side reading $J_O$. We show what such a reading would force, even if both arms tend to the same ray.

Use $O=0$. Read the incoming arm $X(b)$ backwards and the outgoing arm $Y(c)$ forwards, starting at zero. Rotate so that all nonzero points of the hull have arguments strictly between $0$ and $\pi$. The supporting sector at $O$ has width at most $3\pi/4$. Put
$$
 V=X(b),\quad R=Y(c),\quad T=-i(R-V),\quad
 S_a=V+aT,\quad Q_d=R+dT.
$$
Use $a=1+ut,\ d=1+(1-u)t$ with $0\le u\le1$, $t\ge0$. A hit has both translated points on $\Gamma$ and passes the two pole tests of L164. Necessarily $t>0$. For $u=1/2$ the four points form an inscribed rectangle with long sides parallel to $T$.

**Direction assertion.** Fix $k>1+\sqrt2$. For any sufficiently small $r>0$, stop both arms at their first hits of radius $r$. Let $l_r,h_r$ be the infimum and supremum of the arguments of these two prefixes away from zero. They differ since the two arms cannot both start along the same ray. For any compact interval $I$ inside $(l_r,h_r)$, one compact connected family of hits in the disk of radius $kr$ realizes the full product
$$
               \big(\arg(-T),u\big)\in I\times[0,1].
$$
The four points have a single cyclic order on $\Gamma$, which can be fixed independently of $r,I$. In particular every indicated heading occurs for a nonsquare rectangle.

**Point assertion.** Instead of a heading, one may prescribe any sufficiently early nonzero point of either arm as its base endpoint. With this point fixed one connected family in the same order realizes all $u$. These prescriptions are separate. No claim is made that a point and a heading can be imposed together.

## 1. Strengthening the axis test

Write $K$ for the closed Jordan disk. Admissibility means $S_a,Q_d\in K$ with the three directions at each of $V,R$ lifted through $K$ minus that pole in a range less than $\pi$. By L164 §1 both targets then belong to the convex hull of the two prefixes up to $V,R$. The pole tests are locally constant on the two weak signs.

Shorten the clocks so that on **either axis**, except at the origin, admissibility fails even for weak signs and for every extension. Indeed take $V=0$ and $R$ in a gap starting at $Z$, with positive unit hull chord tangent $e$ and inward normal $n=ie$. The projection assumption gives
$$
 n\cdot(S_a-Z)=n\cdot(-Z)-a e\cdot R
                  \le n\cdot(-Z)-a e\cdot Z .
$$
For $Z\ne0$ this is strictly negative, since the hull secant from $0$ to $Z$ makes an angle less than $\pi/4$ with $e$ by the open single-cell turn bound of L164. For supported $R$ take $Z=R$ and a supporting tangent facing into the cell. For $Z=0$ the only tie is $e\cdot R=0$. Then $S_a$ is on the positive ray of this hull chord. The prefix hull has diameter tending to zero. Thus for all sufficiently short clocks any admissible $S_a$ would be on the **open** chord, disjoint from $K$. There is at most one such initial gap, of fixed chord length. Reflection with traversal reversal proves the other axis assertion.

## 2. One order on all paths

Let a path run from the positive $b$ axis to the positive $c$ axis in this small clock square with its origin deleted. Use the signed distance $\delta$ positive inside. The plane degree of
$$
                  (\delta(S_a),\delta(Q_d))
$$
on the selected hits, in path then $t$ coordinates, is $-J_O$. This is the plane calculation in [L164 §3](cornercone.md). A large upper cutoff on $t$ excludes simultaneous weak signs because $|T|$ has a positive minimum on the path. The path ends contribute nothing by §1. At $t=0$ the positive vertical ray crossings count the entries of $S_1$ with $Q_1$ inside, with a minus sign. Square exclusion removes all bottom zeros.

Split the hits by the cyclic order of the four points on $\Gamma$. In coordinates with $V,R$ at $0,1$ the points are $0,1,-ia,1-id$, all distinct. Each order is therefore open and closed among the selected zeros. Its degree stays constant while varying $u$ and interpolating any two paths linearly. The punctured clock square is convex, the ends stay on their axes and the compact interpolation admits a common cutoff. Thus **one fixed order has odd degree on every path for every ratio**. Keep it below.

We use a compactness fact. For a continuous family of degree problems with compact isolated selected zeros over an interval or rectangle of parameters, if the degree is odd, one connected component of those zeros projects onto the whole parameter set. Indeed, otherwise each component misses some compact parameter fiber. In a compact Hausdorff space components equal quasi-components, so it has a relatively open and closed neighborhood missing that fiber. Take a finite cover and refine to a disjoint partition by such sets. Each part has constant degree by local isolation and homotopy invariance, and degree zero over the missed fiber. Additivity contradicts oddness.

## 3. Prescribing an endpoint

A cut uses the two legs
$$
           (b_*,0)\longrightarrow(b_*,c_*)\longrightarrow(0,c_*).
$$
If $V$ is a radial record on its prefix and $|V|>(1+\sqrt2)$ times the maximum radius of the other prefix, the whole first leg is excluded. Indeed
$$
 |S_a|^2-|V|^2=a^2|V-R|^2-2a\det(R,V)
       \ge a\big(|V|^2+|R|^2-2\sqrt2|V||R|\big)>0.
$$
Here $\det$ is signed plane area of the ordered vector pair. The prefix hull lies in the disk of radius $|V|$. Interchanging arms gives the other exclusion.

Given a sufficiently early outgoing $R$, let $\rho$ be the maximum radius on its prefix. Take the incoming stop at its first hit of $k\rho$. Only the second leg can contribute to §2, so one compact connected family with this particular $R$ realizes all ratios. All corners lie within $k\rho$. The reversed construction prescribes $V$.

## 4. A real lift of the heading

On the punctured clock square take the continuous lift $\beta$ of $\arg T$ normalized by
$$
       \beta(b,0)=\arg X(b)+\pi/2,\qquad
       \beta(0,c)=\arg Y(c)+3\pi/2 .                              \tag{1}
$$
Existence with the first normalization follows from convexity. To check the second, use first stops of equal small radius. The incoming endpoint has the larger argument. Indeed close the path from that endpoint through $O$ to the outgoing endpoint by the upper circular subarc. It is simple and has the same interior side as $\Gamma$ near $O$. In a chart straightening the common arc there, points just below the support lie on the exterior side of both. Thus the loop is positive, and the closing circular arc runs counterclockwise.

On the first leg $T/V=i(1-R/V)$ has positive imaginary part because $|R|\le|V|$ and $V\ne R$. Hence $\beta-\arg V$ stays in $(0,\pi)$. At the corner of the cut this gives $\beta=\pi+(\arg V+\arg R)/2$. On the second leg $T/R$ has negative imaginary part, so $\beta-\arg R$ stays in $(\pi,2\pi)$. This proves (1).

## 5. Two cuts with opposite inequalities

Fix $\alpha\in(l_r,h_r)$ and let $f(Z)=\operatorname{Im}(e^{-i\alpha}Z)$. Some arm reaches positive $f$ by radius $r$. If both arms reach positive values by their first hits of radius $kr$, stop each at its first hit of a common small value $m>0$. Otherwise stop the arm without positive values at radius $kr$ and the other at a first hit of $m>0$ by radius $r$. In this second case §3 excludes the leg holding the larger radial record fixed.

At an admissible pair on any remaining leg, the fixed endpoint maximizes $f$ on the combined prefix. Thus $f(T)\le0$ by the prefix hull. Equality would put its translated point on the maximizing face. That face is the convex hull of at most the two current endpoints by the first-hit rule. A nonzero translation perpendicular to their segment cannot do this. Hence $f(T)<0$.

**At all these pairs $\beta>\alpha+\pi$.** On a leg with $V$ fixed at the projection record, $f(R-V)\le0$ gives $\cos(\beta-\alpha)\le0$. By (1) the lift starts at $R=0$ with $\beta-\alpha$ strictly between $\pi/2$ and $3\pi/2$. It stays in this closed interval on the entire leg. With $R$ fixed at a projection record the cosine is nonnegative and the value at $V=0$ places the difference in $[3\pi/2,5\pi/2]$. Now use $f(T)<0$ on admissible pairs to obtain the stated inequality in both cases.

Taking negative records gives **$\beta<\alpha+\pi$**. Indeed $f(T)>0$, and on the two respective legs the same cosine test places $\beta-\alpha$ in $[-\pi/2,\pi/2]$ and $[\pi/2,3\pi/2]$. The [exact checker](../TILTCUT.md) constructs these cuts for rational polygonal arms and checks the lift along each.

## 6. Direction degree

Take the positive cut for $\max I$ and the negative cut for $\min I$. Parametrize them in the same order and interpolate linearly in clock coordinates. The resulting parameter square stays off the origin even if its image overlaps itself. The two path ends remain on their axes. Include $0\le t\le M$ with $M$ a common large cutoff. On this three-dimensional box take the outputs
$$
                \delta(S_a),\qquad \delta(Q_d),\qquad \beta-\pi-\alpha .
$$
The selected degree at zero is odd for every $(\alpha,u)\in I\times[0,1]$. Indeed on the boundary count the positive third ray. Its preimage needs both contact equations. No selected hits lie at either end of the $t$ interval or over the axes. Only the positive cut contributes by §5, and its plane degree in the chosen order is odd by §2. This calculation uses the compact selected preimage of the closed ray, as in L164 §3. It is isolated by the two pole labels and cyclic order. One may perturb locally to count transverse crossings, keeping the selected boundary free of zeros.

The compactness argument of §2 gives the connected family claimed. All four points lie within $kr$ by the prefix hull. The same calculation works if $\alpha$ is any continuous function of the variables with values in $I$.

## 7. Measuring from a moving origin

Write $L,U$ for the joint lower and upper limiting arguments at $O$ and $m=(V+R)/2$. If $\arg(-Z)$ is strictly between $L$ and $U$ for a fixed $Z\ne0$, set $\alpha=\arg(m-Z)$. For small clocks these values are in a compact interval inside $(L,U)$. At $u=1/2$ the rectangle's equal parallel chords then have a common perpendicular bisector through $Z$. Thus both pairs are equidistant from this external point, exactly.

We also get arbitrarily small rectangles for which
$$
           \frac{\big||V|^2-|R|^2\big|}{2|m|\,|V-R|}\longrightarrow0.       \tag{2}
$$
The midpoint is nonzero by the sector bound. For $L<U$ fix $L<\gamma<U$ and put $Z=-\epsilon|m|e^{i\gamma}$. For fixed $\epsilon>0$, adding $\epsilon e^{i\gamma}$ to unit directions in $[L,U]$ puts their arguments in a compact subinterval of $(L,U)$. This persists on a small enlargement, which contains $\arg m$ after shortening. Prescribe $\arg(m-Z)$ as above. Subtracting squared distances to $Z$ bounds (2) by $\epsilon$, which can tend to zero. For $L=U$ simply prescribe any angle strictly inside the spread at each scale. This angle and $\arg m$ approach the same limit, while $V-R$ is perpendicular to the prescribed direction.

For rectangles $|S_a|^2-|Q_a|^2=|V|^2-|R|^2$, so the same estimate with unchanged denominator controls the translated pair. The limit does not give exact equality at $O$. The number $1+\sqrt2$ in §3 compares two prefix radii in a local exclusion. [Matschke's Theorem 1.3](https://arxiv.org/pdf/1001.0186#page=2) uses a generating annulus for a square-existence criterion. We make no annulus or priority claim here.
