# A95 · One gap for all bad diagonal counts

Status: Proof draft

Let $p$ be a positive Jordan traversal of period one with trace $\Gamma$, interior $\Omega$ and closed disk $K$. Assume there is no inscribed square in any order. Write $U,P,Q,R$ for the positive geometric square of [A81](route.md), with $U,P,Q\in\Gamma$ and $R\in\Omega$. The two side tests $x,z$ prescribe $UP,PQ$ respectively and the diagonal test $y$ prescribes $UQ$. Recall that $P$ is bad if the lifted arguments from $P$ to $U,Q,R$ on $K\setminus\{P\}$ have range greater than $\pi$.

Mark all points admitting an open cone of aperture $\pi/4$ missing $K$. The apex is excluded from the cone. The set of their times is closed, since a convergent subsequence of cone axes gives a limiting empty open cone. It contains the support times, namely those with image on the boundary of the convex hull. Let $E$ be this set of marks, or any closed subset of it containing the support times. A **gap** is a connected component of the open complement of $E$ in the clock circle. We measure its diameter on the curve.

**Claim.** Among all gaps, at most one can carry a nonzero diagonal count $y$ on a class with $P$ bad. This holds even if different gaps use different isolated refinements of the contacts as in A81, and the counts may be signed integers or reduced modulo two. Thus if the bad diagonal term $D$ of A81 is odd, one and the same gap supplies every nonzero refined term, and its image has diameter strictly greater than $(\sqrt2-1)\operatorname{diam}\Gamma$.

Here and below a charged side component for sign $\sigma\in\{1,-1\}$ means a component of
$$
    \{(s,t):L=p(s)-\sigma i(p(t)-p(s))\in\Omega\}
$$
on which the map to $L$ has nonzero degree. Its first projection is the set of starting times $s$ in the component, without taking the closure. The map is proper by compactness of the torus and relative closedness of the component over the open interior.

More generally, call a gap active if some such class in it has nonzero $y$. Call it incident if some such class has nonzero $x$ or $z$. Every active gap is incident. For an incident gap $I$ and a distinct gap $J$ containing the entire first projection of any charged side component of either sign as in [A78](localize.md), the following hold.

1. Their closures share an endpoint $s$. The closure of each such projection in $J$ contains $s$.
2. On the $I$ side **every** point of a sufficiently short punctured prefix at $s$ occurs as a bad $P$ in the specified incident class. All the corners of these contacts tend uniformly to $p(s)$ as $P\to p(s)$.
3. In particular if $s$ is a support, the $I$ arm has no prefix whose forward secants lie in a closed angular interval of width $3\pi/4$. In graph coordinates this forbids even Lipschitz constant $1+\sqrt2$.

Here an isolated refinement means a relatively clopen choice on the actual contact sets, consistent on compact gap bands and on the compact truncations used in A81. The conclusions apply to each such refinement before any cancellations in the diagonal sum.

## 1. Empty cones and the angle test

At a contact, the three directions from $P$ are, up to rotation, $0,\pi/4,\pi/2$ with the middle one going to $R$. Unless their real lifts occupy that same right angle, their range is at least $7\pi/4$. Indeed for range below $2\pi$ the complementary angular gap between the extreme directions contains none of the three rays. The only choices for that gap are $3\pi/2$ and $\pi/4$. In the equality case $7\pi/4$ one extreme is the ray to $R$.

An empty open cone of aperture $\pi/4$ confines the lift on the connected punctured disk to a closed interval of length $7\pi/4$. The direction to the interior point $R$ lies strictly between its endpoints. Hence $P$ cannot be bad. In particular each bad $P$ lies in a gap. Restricting to one such gap is locally constant on bad contacts. Only finitely many are met on any compact truncation.

There is a local version. Suppose $P_j\to S\in\Gamma$ and all four corners of the corresponding contacts tend to $S$. If an open cone of this aperture at each $P_j$ misses $K$ in a **fixed** neighborhood of $S$, the same exclusion holds eventually. Indeed use a smaller closed Jordan disk neighborhood of $S$ in a disk chart, containing all sufficiently near points of $K$ in its relative interior in $K$. It stays in the fixed neighborhood, is connected after removing $P_j$ and contains $R_j$ as an interior point. The global lift restricts to it.

## 2. One connected family with a freely prescribed clock

Fix the incident class, with $P$ in $I=(a,b)$ on real times. Write $V=U$ in the $x$ case and $V=Q$ in the $z$ case. The other end of the prescribed side is $P$. We claim there is a **connected family of actual contacts** in this class whose real $V$ clock covers the whole interval
$$
                           b<v<a+1.                              \tag{1}
$$
All members of the family have $v$ in this interval. Only one moving endpoint is needed on the part of the loop that contributes.

For each such $v$ take the three marks $a,b,v$ on the six-leg loop of A81. Support at these marks is unnecessary for the degree comparison. For the $x$ test the pair is $(V,P)$, for the $z$ test it is $(P,V)$. In either case only one leg can have $P\in I$. This is the leg with $V=p(v)$ fixed and the $P$ clock traversing $I$ forwards. All other legs have $P$ outside that gap. Explicitly, in clock coordinates for $x$ this leg is $(v,a+1)$ to $(v,b+1)$, and for $z$ it is $(a,v)$ to $(b,v)$. So the prescribed side count equals the degree on this single leg in the moving $P$ clock and the time of the third boundary vertex. In particular it is nonzero.

On each compact slab $v_1\le v\le v_2$ in (1) these selected zeros form a compact isolated set. The clocks for $V,P$ stay apart, $R$ cannot hit the boundary in a limit and $P$ cannot reach either endpoint of $I$ by §1. Thus some compact connected part of the zeros meets both end slices. Otherwise compactness and equality of components and quasi-components give a clopen partition separating the slices. The parametrized degree on the part meeting the first slice would be nonzero at that end and zero at the other, impossible.

Take a sequence of nested compact slabs exhausting (1). Crossings of a larger slab contain crossings of the smaller slabs by the same clopen separation applied to a continuum cut by two intermediate levels. More explicitly, if no component of the remainder meets both levels, a clopen partition separating them extends over the two removed parts by attaching each to the corresponding side, disconnecting the continuum. Extract nested subcrossings and take a diagonal sequence of Hausdorff limits on each fixed slab. The limits remain connected, nested and crossing. Their union gives the asserted family $\mathcal C$.

The use of actual contacts here matters. At $V$ one neighbor is the boundary point $P$, and the other is **always** the interior point $R$, even at a noncollapsed limit of these contacts.

## 3. A single interior region over the complementary arc

In real-clock coordinates use the open set
$$
 \mathcal W=\{(v,L): L\in\Omega,\quad T=p(v)+i(L-p(v))\in\Omega\}.
$$
At a contact of $\mathcal C$ the limiting pair $(L,T)$ at $V$ is $(P,R)$ for $x$, and $(R,P)$ for $z$. Indeed $R-U=i(P-U)$ and $P-Q=i(R-Q)$. In either case one can push $P$ slightly inside, solving for the other point by the same quarter turn. The other point stays inside.

All these pushes select **one** connected component of $\mathcal W$. For detail, use a fixed inward collar $P_\epsilon$ of the boundary in disk coordinates. At any contact all sufficiently small positive pushes are admissible and are connected by varying $\epsilon$. In a neighborhood of that contact they remain admissible up to a common small positive width. At that fixed width the component is locally constant, since $\mathcal W$ is open. Connectedness of $\mathcal C$ proves the assertion. The same local argument applies at any noncollapsed limit of $\mathcal C$, since $R$ remains strictly interior there.

The real projection of this component is an open interval containing (1), and containing the clock of any such noncollapsed limit. Consequently it supplies an interior quarter-turn path across every closed subinterval of the projection. Indeed join two points at the stated clocks by a path in the open component and trim after the last visit to the initial clock before the first visit to the final clock. Interchanging $L,T$ gives the opposite sign.

By A78 §1 such an interval of length less than one cannot contain in its open part the whole first projection of a charged side component of either sign. One can also see this directly. Close the path over the complementary clocks with $L$ staying inside. This gives a generator missing the charged surface, since its projection lies strictly in the crossed arc and the path there keeps $T$ inside. Its intersection number with that surface is therefore zero, contrary to charge.

Let $J$ be as in the claim. Since the closed set of marks contains at least three points, $J$ either has closure in (1) or shares just one endpoint with $I$. The former is impossible by the preceding paragraph. In the latter case let the shared endpoint be $s$, represented at $b$ or $a+1$. The other endpoint of $J$ lies strictly in (1). A charged projection in $J$ must accumulate at $s$, since otherwise it fits strictly inside a compact subinterval of (1). Moreover the component of $\mathcal W$ just constructed cannot project onto $s$. If it did, its open interval would contain both ends of $J$.

Thus as $v\to s$ in $\mathcal C$ all four points tend uniformly to $p(s)$. Any failure would have a noncollapsed limit, and the collar argument would include $s$ in the projection. In particular the $P$ projection of $\mathcal C$ is an interval in $I$ accumulating at $s$. It contains an entire punctured prefix. Conversely, as $P\to p(s)$ in this family, every limit collapses since a noncollapsed limit would retain the bad test at a point of $E$. This proves assertions 1 and 2.

## 4. Why the two sides cannot both be active

Every active gap has a nonzero incident count on the same class by the three-end identity of A81. It also contains the first projection of a charged side component of one sign by A78 §2. To apply that argument, first subdivide the class if necessary by chronological order and the contact labels in [A74 §3](bridge.md), keeping one subclass with nonzero $y$. Only finitely many labels occur at a fixed gap. On that subclass use the nonzero incident count from the same three-end identity. Take the right vertex as the confined clock, with multiplier $i$ for the $x$ case and $-i$ for the $z$ case in the notation of A78. That proof uses only confinement to a proper open arc and isolation on compact truncations. The signed three-end identity uses a common residual, with the same boundary sign on all three faces in chronological coordinates as in [A60 §2](orders.md).

Suppose two gaps are active. Apply §3 both ways. At their common endpoint $s$, every point of $\Gamma$ sufficiently near $S=p(s)$ except $S$ itself would occur as a bad $P$, with the four corners tending uniformly to $S$. This is impossible.

First suppose $S$ is a support, with $S=0$ and $K$ in $y\ge0$. Choose the sign of the horizontal coordinate so points with $x>0$ approach 0. This is possible since $K$ is the closure of its interior. Fix $0<m<1$. Minimize
$$
                        y+mx\quad\text{on }K\cap\{x\ge t\}
$$
as $t\downarrow0$. These minima tend to zero, so all minimizers tend to 0. They are on $\Gamma$ since at an interior point one can move downwards. At each minimizer the cone $dx>0,\ dy<-m\,dx$ misses $K$ and has width greater than $\pi/4$. Section 1 gives the contradiction. The same reasoning works for a local supporting line by minimizing on $K$ intersected with a fixed small closed ball and using the local part of §1.

For general $s\in E$, take as a linear basis the two unit rays of an empty open cone of angle $\pi/4$ at $S=0$, and call the resulting coordinates $a',b'$. Thus $K$ avoids $a'>0, b'>0$. A point in $K$ on either positive coordinate ray inherits the same empty cone by translation. It is on $\Gamma$ and cannot be bad. Hence in a sufficiently small fixed closed ball the positive rays contain no points of $K$.

If points of $K$ with $a'>0$ approach 0, maximize $b'$ on the part of $K$ in this ball with $a'\ge t$, as $t\downarrow0$. The maxima tend to 0 from below. All maximizers tend to 0, since a different limit would be on the positive $a'$ ray. Thus eventually they miss the sphere and are on $\Gamma$ by a small increase of $b'$ at interior points. At each maximizer the translated cone misses $K$ throughout the fixed ball, contradicting the local test of §1. The other coordinate works identically. If neither positive coordinate approaches 0, the disk is locally in $a'\le0,b'\le0$, so the local support argument applies. This proves the claim of uniqueness.

## 5. The one-sided graph bound and the diameter

At a shared support as in §3, suppose the $I$ arm starts as $y=f(x)$ over $x\ge0$ in orthonormal coordinates centered at $S$, with Lipschitz bound $L=1+\sqrt2$. This is exactly the stated bound on forward secants, by using the bisector as axis. If a point of this graph is strictly in the inward half-plane of a supporting line at $S$, extend the graph to negative abscissae using the slope from $S$ to that point. The extension lies strictly outside the disk and keeps the bound $L$. Locally all of $K$ is on one side of this extended graph. Indeed a small connected interior part of a Jordan chart misses it, and taking the closure covers all sufficiently near points of $K$. If the graph lies entirely on the supporting line, extend by that line and use the support condition directly.

At each graph point $P$ near $S$ there is consequently an open cone missing $K$ throughout a fixed neighborhood, given up to reflection by $dy<-L|dx|$. Its opening is $2\arctan(1/L)=\pi/4$. Sections 1 and 3 contradict each other. This proves assertion 3 without any orientation choice for the two arms.

Finally let $D_*=\operatorname{diam}\Gamma$. On the family in §2, the closure of the $V$ projection contains every support point, and hence a diameter pair. Take limits of the contacts at its two ends. Write $\Delta$ for their differences. For $\sigma=1$ in the $x$ case and $-1$ in the $z$ case, one has
$$
                   R=(1-\sigma i)V+\sigma iP.
$$
Thus $\sqrt2 D_*\le |\Delta R|+|\Delta P|$. Unless both limits collapse at least one limiting $R$ is strictly interior, giving $|\Delta R|<D_*$. If both collapse then $|\Delta P|=D_*$. In either case $|\Delta P|>(\sqrt2-1)D_*$. This is a strict diameter test for **every incident gap**, using the actual interior corner in the adjacent estimate of [A61](supportarc.md).

## 6. Where the charged projections must go

There is a further restriction even when only one gap $I=(a,b)$ contributes. Use a nonzero incident count as in §2. There are times $l,u\in[a,b]$ with the following properties.

* At each time the local cone condition fails in this sense. There is **no** neighborhood of its image in which every sufficiently near boundary point has a cone of aperture $\pi/4$ missing $K$ throughout that neighborhood. In particular a two-sided Lipschitz graph of bound $1+\sqrt2$ near the point is impossible.
* Every time strictly between $l,u$ occurs as a bad right vertex in this class.
* If $l\le u$, the closure of the first projection of **each** charged side component meets $[l,u]$ modulo one. If $u<l$, every such closure contains the entire interval $[u,l]$.

To prove this, now prescribe the positive time gap $h$ from $P$ to $V$. For the $x$ test this complements the usual gap, which still gives a nonzero count by translating the starting clock. On compact subintervals of $0<h<1$ the selected zeros are compact and isolated, with the same nonzero degree on every slice by A81. The continuation and nesting argument of §2 gives a connected family realizing all $h$. Write $t$ for the time of $P$ lifted into $(a,b)$ and $v=t+h$ for that of $V$.

Let $u$ be the least limiting value of $t$ as $h\to0$ on this family and $l$ the greatest limiting value as $h\to1$. These exist by compactness of $[a,b]$. At either end all four corners collapse, so the local exclusion of §1 proves the first assertion. For a two-sided graph the exterior cone is again $dy<-L|dx|$ up to reflection. Connectedness of the $t$ projection proves the second assertion.

The argument of §3 now supplies an open component of interior comparison pairs whose real projection contains $(u,l+1)$, since $v$ approaches both ends. If $l\le u$, a charged projection with closure missing $[l,u]$ lifts into a compact subinterval strictly inside $(u,l+1)$. Enlarge the subinterval slightly, retaining length less than one. Section 3 rules this out. If $u<l$, apply the same argument inside $(c,c+1)$ for every $u<c<l$. A charged projection whose closure missed $c$ would fit inside this interval with room to spare. Closedness gives the two endpoints as well.

Thus if only one point of the closed gap fails the local cone condition, every charged first projection has that point in its closure. This concerns the same point for both signs and does not require either projection itself to contain it.

The [exact checker](../ONEGAP.md) cuts nonsupport arcs at vertices with empty cones and tests both diameter and confined charges. If no gap passes both tests, $D=0$ and A81 forces $S=1$ modulo two. In general the argument leaves one possible gap. It does not determine its parity or establish $S=D$ in A81.
