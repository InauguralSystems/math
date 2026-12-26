# A43 · Two fixed endpoints and separating intervals in disjoint annuli

Status: Proof draft

This strengthens [A38](gates.md) and, for null traces, [A28](depth.md). It uses the same intrinsic distances $D_\sigma$, with $U_+$ denoting the bounded domain, $U_-$ the exterior and $E_+$ the points admitting straight access from $U_+$. Section 5 also gives arbitrarily many starting points in each annulus and a choice that works for most radii under any prescribed probability measure.

## 1. Conclusions

Let $\Gamma$ be a positively oriented Jordan curve failing Liouville regularity. There are $p\in\Gamma$, $c>0$ and pairwise disjoint open annuli
$$
 \mathcal A_n=\{r_n<|z-p|<R_n\},\qquad 0<R_{n+1}<r_n<R_n,\qquad R_n\to0
$$
with the following properties. Each contains a compact set $K_n$ and two distinct endpoints $a_n,b_n\in K_n\cap E_+$. The set is a convex hull $H_n$ with a small open disk about $p$ removed. Put $w_n$ equal to the minimum width of $H_n$. Then $0<w_n\le R_n/2$. For either endpoint $x\in\{a_n,b_n\}$, every $q\in\Gamma\setminus\mathcal A_n$, and either $\sigma\in\{+,-\}$,
$$
 \liminf_{j\to\infty}\operatorname{length}(\alpha_j\cap K_n)
 \ge c/w_n . \tag{1}
$$
Here $\alpha_j$ are arbitrary polygonal paths inside $U_\sigma$ whose initial and final points converge respectively to $x,q$. Length counts traversals with multiplicity. Thus from either selected point the same small region forces the cost to reach **any** outside point, including $p$. In particular for different annuli the two costs add,
$$
 D_\sigma(x_n,x_m)\ge c/w_n+c/w_m
$$
for either choice of endpoint in each annulus. The selected points have finite pairwise interior distances because they are in $E_+$.

Suppose also that $\Gamma$ has area zero, as would hold for a square-free curve. There is $R_*>0$ independent of $n$. Order $a_n,b_n$ along a short positive arc. For every $R_n\le R\le R_*$ take $q_R$ at the first hit of the circle about $p$ of radius $R$ on continuing positively from $b_n$. The two arcs $C_a(R),C_b(R)$ from the selected endpoints to $q_R$ are nested in $R$ for each fixed starting point, with
$$
 3R/4\le\operatorname{diam} C_x(R)\le2R.
$$
Their straight-closure windings are absolutely integrable and the signed areas satisfy
$$
 |A(C_a(R))-A(C_b(R))|>2c . \tag{2}
$$
The difference has a single sign throughout this range of radii. In particular at every scale at least one of these two subarcs of the **same** arc $C_a(R_*)$ has area magnitude above $c$. Both starting points satisfy (1) for all the corresponding terminal points, with one fixed region $K_n$. The choice of which signed area is large may depend on $R$.

## 2. An additive function on accessible endpoints

Fix a proper open parameter interval, working on a lift of the parameter circle. For $a,b\in E_+$ in positive order in it, let $C$ be the corresponding boundary arc and $\beta$ a simple polygonal crosscut from $a$ to $b$ through $U_+$. Let $V$ be the bounded domain of the loop $C-\beta$ and put
$$
 J(a,b)=I(\beta)-|V|,\qquad I(\beta)=\int_\beta y\,dx.
$$
Use antisymmetry on reversal and zero on the diagonal. This definition requires neither regularity nor a null trace. Existence of crosscuts of uniformly small diameter for nearby endpoints is given in [A30 §2](crosscuts.md).

Indeed $V\subset U_+$ and $C-\beta$ has positive orientation by A38 §2. With two choices $\beta_1,\beta_2$, the winding of the polygonal cycle $\beta_2-\beta_1$ equals $\mathbf1_{V_1}-\mathbf1_{V_2}$ off the traces. It also equals zero on $\Gamma$ off the polygonal edges, by local constancy and approximation from the exterior. The indicator difference vanishes there too. Integrating and using Green's formula proves independence. For three ordered endpoints use the same cancellation for
$$
 \beta_{13}-\beta_{12}-\beta_{23},\qquad
 \mathbf1_{V_{12}}+\mathbf1_{V_{23}}-\mathbf1_{V_{13}}.
$$
This proves additivity. Thus on this interval $J(a,b)=F(b)-F(a)$ on the accessible set for a function $F$ determined up to a constant.

**Intermediate values in the closure.** Between the values at any two accessible points every real value is approximated arbitrarily closely by $F$ at accessible points in the same open parameter interval. To see this, fix a compact subinterval in the open interval with the two points in its relative interior. A homeomorphism from the closed disk onto the closed Jordan domain gives a thin connected open sector along the intervening boundary arc, of angular extent slightly larger than that arc and strictly inside the chosen subinterval. More precisely take the image of such a sector in the disk, with inner radius close enough to one that all image points are within $\delta$ of $\Gamma$ and every nearest boundary point belongs to the chosen subinterval. This follows from compactness and the boundary homeomorphism.

Start and end on the two straight access segments, within $\delta$ of the boundary endpoints, inside that sector image. Join by a polygonal path there and subdivide with edge lengths below $\delta$. At every vertex take a nearest boundary point. Neighboring contacts are joined through the interior by polygonal paths of length at most $3\delta$, using the nearest segments and the intervening edge. Include the two original endpoints by using their straight access segments at the ends. Repeated contacts need no step. For distinct contacts erase loops to get a simple polygonal crosscut. The parameter gaps tend uniformly to zero as $\delta\downarrow0$ by the inverse homeomorphism on the compact subinterval. Thus the boundary arcs also have uniformly vanishing diameter. Each absolute $J$ step tends uniformly to zero, since $|I|\le3\delta\sup_\Gamma |y|$ and $|V|$ is at most the squared diameter of the small joined loop. This finite chain gives the asserted intermediate values. No monotone ordering of the chain is needed.

By A38 §1 nonregularity gives shrinking polygonal crosscuts with $|I|$ bounded below. Orient them according to their short positive boundary arcs. The corresponding $|V|$ tends to zero. After taking a subsequence, there is one $p\in\Gamma$ and $c>0$ such that in every open parameter neighborhood of $p$ there are accessible pairs with $|J|>200c$. By the intermediate value property just proved we can choose nine accessible points there with pairwise $|J|>20c$. For instance approximate nine equally spaced values between the two selected values to within $c$ each. Discard $p$ if present. At least four of the remaining points are on the same side of $p$. Order four such points as $x_1,\ldots,x_4$. The short parameter arc $C$ from $x_1$ to $x_4$ avoids $p$.

## 3. Restricting transition counts to a region

Choose orthonormal coordinates $X,Y$. Take a compact region $K$ obtained by removing an open disk from a compact convex set, allowing an empty removal. Each vertical section has at most two interval components. Put $h(s)$ equal to its total length at $X=s$.

Use the transitions of A38 §2 for a positively directed boundary arc $E$ from $x$ to $q$. A transition is a bounded vertical open gap of the trace with endpoints in the two different arcs cut off by $x,q$. Ignore lines through $x,q$. Its sign is the value of $\mathbf1_E$ at its lower endpoint minus the value at its upper endpoint. Let $T^K_{E,\sigma}(s,y)$ be the sum of these signs over transitions in $U_\sigma$ whose entire closed gap lies in $K$ and whose midpoint is below $y$. These are Borel by the enumeration of A38, with the additional check that the closed segment is in $K$. There are finitely many transitions per line off the excluded levels. For accessible $x,q$ put
$$
 P_K(x,q)=\int_K T^K_{E,+}(s,y)\,ds\,dy .
$$

This is well defined. The unrestricted prefix sums $S_+$ on each line are bounded almost everywhere by the edge count of an interior crosscut plus three, by A38 (3). For almost every $s$ this bounds every prefix since the finitely many jumps are at distinct heights. Restricting to each interval component of a slice of $K$ retains at most one consecutive block of the height-ordered list, so its partial sum is bounded by twice the unrestricted bound. The total for both components is bounded as well.

The key identity is
$$
 P_K(x,z)=P_K(x,q)+P_K(q,z) . \tag{3}
$$
This holds in any cyclic order. On each open gap the contribution is a difference of indicator values. The two successive positive arc indicators sum to the third up to a constant on $\Gamma$ away from the three endpoints, and that constant cancels. The gap restriction and midpoint test are independent of the coloring. This also gives antisymmetry. If $q$ varies within any boundary arc disjoint from $K$ the restricted sums remain unchanged almost everywhere. Thus the definition and (3) also apply to any points of such a nondegenerate arc by choosing accessible representatives on it.

Let $N_\sigma(s)$ count all retained transitions in $U_\sigma$ for a pair $x,q$. On each slice,
$$
 |T^K_{E,+}|\le N_+(s),\qquad
 |T^K_{E,+}+T^K_{E,-}|\le2 ,
$$
since the signs alternate in each of at most two retained blocks. Therefore for either side
$$
 \int h(s)N_\sigma(s)\,ds\ \ge\ |P_K(x,q)|-2|K| . \tag{4}
$$
Each retained transition separates $x$ from $q$ in its own domain, including the exterior on the sphere, by the alternating-endpoint crosscut theorem of A38 §3. For each generic line every path in (1) eventually crosses every one of its finitely many retained gaps on the given side. Exclude vertex levels of the countably many polygonal paths. Counting crossings edge by edge and applying Fatou yields
$$
 \liminf_{j\to\infty}\int_{\alpha_j\cap K} h(X)\,|dX|
 \ge\int h(s)N_\sigma(s)\,ds . \tag{5}
$$

## 4. Two endpoints far from both complementary regions

First choose an arbitrarily small outer radius $R_n$. Take an open parameter neighborhood of $p$ mapping into $B(p,R_n)$ whose complement $O$ is a nondegenerate closed arc. Choose the four points of §2 in a much smaller neighborhood so that $C$ and its hull $H$ lie in $B(p,R_n/4)$ and miss $O$. This is possible since $O$ is compact and misses $p$. Require also the smallness estimates below. Take $Y$ parallel to a minimum-width normal of $H$.

For each $i<j$ let $C_{ij}$ be the intervening positive arc and choose a small crosscut $\beta_{ij}$ between $x_i,x_j$. By A30 §2 these six crosscut diameters tend uniformly to zero as the four points are selected closer and closer to $p$. Write $d_{ij}=\operatorname{diam}\beta_{ij}$, $V_{ij}$ as in §2 and $L_{ij}$ for the forward chord integral. By A38 (3),
$$
 \left|\int_H S_{C_{ij},+}-(L_{ij}-I(\beta_{ij}))\right|
 \le 2|H|+d_{ij}^2 .
$$
In fact on $H$ the unrestricted prefix sum differs from the winding of the straight closure of $\beta_{ij}$ by at most two almost everywhere. Outside $H$ this winding has magnitude at most one by comparison with $C_{ij}$, and is supported in the hull of $\beta_{ij}$.

Choose $\rho>0$ below the distance from $p$ to $C$, and put $K=H\setminus B(p,\rho)$. At a generic vertical line every omitted transition for $C_{ij}$ has one endpoint on $C_{ij}\subset K$. It therefore crosses or starts at an endpoint of one of the at most two components of the slice of $K$. At most four gaps are lost, at most one leaving each component in each direction. The unrestricted sums for this finite list of pairs are bounded by a common constant $M$ almost everywhere. Consequently
$$
 |P_K(x_i,x_j)+J(x_i,x_j)|
 \le 6|H|+d_{ij}^2+|L_{ij}|+|V_{ij}|+\pi\rho^2 M. \tag{6}
$$
Choose the initial neighborhood so small that the first four terms together are below $c$ for all pairs, and then $\rho$ so small that the last term is below $c$. No uniform bound on $M$ over different choices of $C$ is needed. In particular $|H|<c/6$, and the four points satisfy pairwise $|P_K(x_i,x_j)|>18c$. This also shows that $H$ has positive width.

Take a nondegenerate closed parameter arc $I$ about $p$ inside $B(p,\rho)$, and $0<r_n<\rho$ so small that all points of $\Gamma$ in $\overline B(p,r_n)$ lie on $I$. The two arcs $O,I$ are disjoint from $K$. By (3), for each of these arcs at most one $x_i$ can have $|P_K(x_i,q)|\le8c$ for points $q$ on the arc. At least two of the $x_i$ therefore have $|P_K(x_i,q)|>8c$ on both arcs. Retain two and call them $a_n,b_n$ in positive order on $C$. Every $q\in\Gamma\setminus\mathcal A_n$ belongs to $O$ or $I$.

Set $K_n=K$ and $H_n=H$. Equations (4)–(5) imply (1) since $h\le w_n$, $|dX|\le ds_{\rm length}$, and $8c-2|K|>c$. At the next step choose $R_{n+1}<r_n/2$. This proves the disjointness and the simultaneous path bounds.

## 5. Ordinary signed areas at every intermediate scale

Assume now a null trace. Choose $R_*>0$ so small that $2R_*^2<c$ and $U_+$ contains a point outside $\overline B(p,R_*)$. Start the sequence with $R_1<R_*$. For each $R_n\le R\le R_*$ the first hit $q_R$ in §1 exists and is later than the whole arc $C$, because $C\subset B(p,R_n/4)$ and the positive continuation eventually leaves the disk. For either selected $x$ the intervening arc remains in the open disk except at $q_R$. This proves the diameter bounds and nesting.

Both windings are integrable even if $q_R$ has no straight access from $U_+$. Indeed join $x$ through $U_+$ to a point outside $\overline B(p,R_*)$ by a polygonal path, using $x\in E_+$. From there reach $q_R$ by a polygonal path outside $\overline B(p,R)$ except at the very last point, using a final radial segment. This avoids the entire open arc in question. Erasing loops gives a simple polygonal return. Its Jordan loop has bounded winding and replacing the return by the chord adds only a polygonal winding. Thus both straight-closure windings are bounded with bounded support for each fixed $R$.

For the short arc $C_{ab}$ from $a_n$ to $b_n$, the exact null-trace identity [A30 (2)](crosscuts.md) gives
$$
 A(C_{ab})=L_{ab}-J(a_n,b_n).
$$
It has magnitude above $19c$ by the choices in §4. Winding cancellation gives
$$
 A(C_a(R))-A(C_b(R))=A(C_{ab})+
       \operatorname{area}_{\rm signed}(a_n,b_n,q_R).
$$
The last term has magnitude at most $2R_*^2<c$, proving (2) with room to spare. The restricted signed transition integral $P_{K_n}(x,q_R)$ is actually constant in $R$ for each of the two selected $x$, since $q_R\in O$. No assumption about the winding of the part of the arc outside $K_n$ was used to get the restricted bound.

**Limitation.** The large ordinary signed area can alternate between the two continuations, while the restricted signed counts stay large on both. This does not provide a lower bound on the full signed area of every prefix of a single continuation. The large gate counts and lengths can still be concentrated in very small parts of each annulus.

### Many starting points and a choice good at most radii

In fact we can prescribe integers $m_n\ge2$ before choosing the annuli. Write $m=m_n$ at stage $n$. We can arrange **$m$ distinct starting points** in $K_n$ satisfying (1) simultaneously. Between any two of them the length bound inside $K_n$ is at least $c/(mw_n)$ on either side. In the null-trace case the $m$ ordinary signed areas at a common first hit $q_R$ are pairwise separated by more than $18c/m$ for every $R\in[R_n,R_*]$. Their order as real numbers is independent of $R$.

Here are the changes to the construction. In §2 take $9m$ accessible values with mutual distances greater than $20c/m$, by the same subdivision and approximation, now with error less than $c/m$. After dropping $p$ we can take $4m$ points on one side of $p$. Use the same hull and choose the errors in §4 below $c/m$ each, so $|H|<c/(6m)$ and all pairwise $P_K$ differences have magnitude above $18c/m$. For each of $O,I$ the interval $[-8c,8c]$ therefore eliminates at most $1+8m/9$ points by (3). At least $4m-2-16m/9\ge m$ remain. Retain any $m$ of these. Equations (4)–(5) give both length bounds.

Choose $R_n$ also so small that $2R_nR_*<c/m$. All the selected points share the same first hit because the entire short arc is inside $B(p,R_n/4)$. For each pair, the chord integral has magnitude below $c/m$ by the new choice of errors. The triangle term in §5 has magnitude at most $2R_n R_*<c/m$ since its base lies in the small hull. The two signed areas therefore differ by more than $18c/m$, with order fixed by the corresponding $J$ difference. In particular the two extremes satisfy (2).

Consequently at every such $R$ at most one of the $m$ areas can have magnitude at most $8c/m$. Given **any** probability measure on the radius interval, one fixed starting point works at threshold $8c/m$ outside a set of measure at most $1/m$, by averaging. For measurability, the first-hit time is monotone in $R$. The winding of the resulting closed path is Borel in $R$ and the observation point, since the path varies continuously with the terminal time in the uniform topology, winding is locally constant off the trace and we assign zero on it. Integrating the positive and negative parts gives measurable areas. Choosing a fixed large $m$ gives a fixed positive threshold throughout the sequence of annuli.

## 6. Why two choices can be necessary for the first-hit rule

The one-endpoint version of (2) fails under nonregularity alone, even on a factor-two interval of radii. Put $t=1/r$ and
$$
 \theta(r)=2(t^2\sin t+2t\cos t-2\sin t),\qquad
 z(r)=r e^{i\theta(r)}\qquad (0<r\le1).
$$
Take the two branches $z(r),-z(r)$, joined at the origin and closed at radius 1 by a semicircle. This is a Jordan curve of area-zero trace, since the two branches have distinct points at each common positive radius and are smooth on compact intervals away from zero. On either branch in the direction of increasing radius,
$$
 \tfrac12(x\,dy-y\,dx)=\tfrac12r^2\theta'(r)\,dr=d\sin(1/r).
$$
The curve is nonregular. Indeed the primitive of the centered form on the punctured branch would equal $\sin(1/r)$ plus a constant by the smooth subarc uniqueness in Asano–Ike Lemma 6.2 and the identity $\tfrac12(x\,dy-y\,dx)+y\,dx=d(xy)/2$. It cannot extend continuously to zero.

Take any starting point of radius $r>0$, and the first hit of a larger radius $s<1$ in the positive orientation. If the intervening arc goes through the origin, truncate both arms at radius $\epsilon<r$. The inner part has bounded winding integral of magnitude $O(\epsilon^2)$, since it can be closed by a semicircle at radius $\epsilon$ instead of its chord, producing a Jordan loop inside that disk. Adding back the two smooth pieces and letting $\epsilon\downarrow0$ shows that, in both cases, the signed area is
$$
 \sin(1/s)-\sin(1/r)+\tfrac12\det(q_s,x_r),
$$
where $x_r$ is the starting point and $q_s$ the terminal point. In the through-origin case the two terms at $\epsilon$ cancel and the straight segment between the antipodal cut points has zero centered integral.

For every $r<R<1/(4\pi)$ there is $s\in[R,2R]$ with $\sin(1/s)=\sin(1/r)$, since the reciprocal interval has length $1/(2R)>2\pi$. The area magnitude is then at most $rR$. Thus no one starting point at a smaller positive radius gives a scale-independent lower bound throughout such a shrinking dyadic interval. This example makes no claim of square-freeness.

[Exact checks on restricted transitions](../ANCHORED.md)
