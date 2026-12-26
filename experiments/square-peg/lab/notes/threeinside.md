# A96 · One arc for all three bad vertices

Status: Proof draft

Continue with the square-free hypothesis and notation of [A81](route.md). The positively traversed Jordan curve $p$ has period one, interior $\Omega$ and closed disk $K$. At a contact the positive geometric square $U,P,Q,R$ has its first three corners on the boundary and $R$ inside. A boundary vertex is **bad** if the real lifts on the punctured disk of the rays from it to the other corners have range greater than $\pi$.

Mark a closed set $E$ of times containing all support times. At each mark require an open cone of aperture **strictly greater** than $\pi/4$ missing $K$, the apex excluded. For example one may take just the supports, or all times admitting an empty open cone of a given width $\theta$ with $\pi/4<\theta\le\pi$. The latter set is closed by taking limits of cone axes. A **gap** is an open complementary arc.

For a bad vertex $B$ distinguish its opposite count from the two incident counts by the prescribed pair in the triangle.
$$
\begin{array}{c|c|c}
 B&\text{opposite}&\text{incident}\\\hline
 P&y\ (UQ)& x,z\\
 Q&x\ (UP)& z,y\\
 U&z\ (PQ)& x,y
\end{array}
$$

**Claim.** Across all three rows together, at most one gap can carry a nonzero opposite count with the indicated bad vertex in that gap. This holds for signed or mod-two counts on any isolated refinement, before summing. Moreover if the bad diagonal term $D$ is odd, exactly one of the two acute vertices has odd total opposite count on its bad part, in the same gap.

As in [A95](onegap.md), a refinement is a relatively clopen choice on the contacts, consistent on compact bands of prescribed gaps and compact truncations in the three-end argument. Each bad vertex lies off $E$. In fact the three directions seen at **any** vertex divide a turn into gaps of sizes $\pi/4,\pi/4,3\pi/2$. A bad lift therefore has range at least $7\pi/4$. An empty cone as above confines the lift to a shorter interval by connectedness. This argument also works locally for contacts shrinking into a fixed neighborhood where the cones are empty. Use the connected punctured disk chart of A95 §1. For a right vertex A95 also handles width exactly $\pi/4$ because the middle ray points inside. At an acute vertex the middle ray can point to another boundary vertex.

## 1. Moving two contacts inside

Suppose a class with $B$ bad in $I=(a,b)$ has a nonzero incident count on $BV$. Write $X$ for the remaining boundary vertex. Fix the clock $v$ of $V$ in
$$
                              b<v<a+1.                           \tag{1}
$$
The degree in the two unknown clocks $t$ of $B$ and $r$ of $X$ is nonzero. Indeed take the three marks $a,b,v$ in the six-leg loop of A81. They need no support property for homotopy of the prescribed pair. Only one leg allows $B$ in $I$. For order $B,V$ it runs from $(a,v)$ to $(b,v)$, and for $V,B$ from $(v,a+1)$ to $(v,b+1)$. Thus, up to sign, this is the prescribed count. In either case the equation is
$$
             p(r)-V-\mu(p(t)-V)=0,\qquad V=p(v),
$$
where $\mu=(X-V)/(B-V)$ is constant for the given roles.

We prove that every closed subinterval of (1) can be crossed by a path of squares with $V$ on the curve and **all three other corners strictly inside**. Crossing means the clock stays in the interval and joins its endpoints, possibly backtracking.

On the compact slab of these $v$ values the selected zeros are compact and isolated. The prescribed vertices stay apart, $R$ cannot reach the curve, and bad $B$ cannot reach a mark. Take a relatively open isolating neighborhood whose closure avoids collapse, has the fourth corner strictly inside throughout and contains no other zeros. Compute that corner by the fixed similarity based on $V,B$. The degree on the selected set is constant on the slab by homotopy and excision.

In a Jordan disk chart write $p_\epsilon$ for the inward radial displacement of the parametrized boundary by $\epsilon$. In the same neighborhood use
$$
                 p_\epsilon(r)-V-\mu(p_\epsilon(t)-V)=0.
$$
For small fixed $\epsilon>0$ the fourth corner stays inside, the frontier remains free of zeros and the degree on each slice stays nonzero. This uses uniform convergence on the whole compact slab. Now both the $B$ and $X$ corners are interior as well.

Some compact connected part of the perturbed zeros meets both end slices. Otherwise a clopen partition separates the slices by compactness and equality of components and quasi-components. The degree on the part meeting the first slice would have to vanish at the last, contradicting its constancy. Map this continuum to $(v,p_\epsilon(t))$. The pairs $(v,Y)$ for which the three corners constructed from $V,Y$ are inside form a relatively open set in the interval times the plane. Its components are path connected. The component containing the image gives the required path.

The proof works on any compact clock interval with isolated compact selected zeros, uniformly separated prescribed vertices and nonzero degree at one end. In particular the interval need not be strictly inside (1) if we can first cut down the $B$ arc to secure these conditions.

## 2. One crossing tests six multipliers

In the notation of [A78](localize.md), consider a component of
$$
   \{(s,t): L=p(s)+\lambda(p(t)-p(s))\in\Omega\}.
$$
It is charged if projection to $L$ has nonzero degree. The projection is proper on the component, by compactness of the clock torus and relative closedness inside this open set.

A crossing as in §1 over a closed arc of length less than one rules out any charged component with first projection contained in the **open** arc, for each of
$$
                \lambda=\pm i,\quad 1\pm i,\quad (1\pm i)/2.
$$
Indeed the three interior offsets at $V$ are $w,iw,(1+i)w$ for a continuous nonvanishing $w$. Choosing any ordered pair gives interior points $L,T$ with $L-V=\lambda(T-V)$, realizing all six ratios. Apply A78 §1, or extend $(v,L)$ over the complementary arc with $L$ inside. This generator misses the surface of the specified component, whose intersection with a generator computes its charge up to sign.

Now suppose there is a nonzero opposite count at a bad vertex in a gap $J$. Pass to one chronological order with nonzero count, refining by the labels of A78 §2 if needed. Only finitely many labels occur on a fixed prescribed slice by compactness and local constancy. The three-end identity of A81 gives at least one nonzero incident count on this class. For signed counts use the oriented boundary identity, where each face enters up to a unit sign. By A78 §2 there is a charged component with first projection in $J$, for the multiplier from the bad vertex matching the other boundary vertices in the required order. It is one of the six above. Consequently **no crossing of the closed arc $\overline J$ is possible**.

## 3. Two gaps would force bad points on both arms

Take an incident class as in §1 in $I$ and an opposite class as in §2 in a different gap $J$. If the closures are disjoint, $\overline J$ is inside (1), which is impossible. They can share only one endpoint $s$ since there are at least three supports. Write $d$ for the other endpoint of $J$.

At $v=d$ the selected incident contacts have $B$ bounded away from $s$, by compactness. For any cut $c$ in $I$ sufficiently near $s$, delete the short part of $I$ from $c$ to $s$. The degree at $d$ is unchanged. If no selected contact over $\overline J$ has $B=p(c)$, the remaining zeros over this entire closed arc are compact and isolated. Indeed the truncated closed $B$ arc misses $\overline J$, its far endpoint is a mark and its near endpoint is excluded by the supposed absence. The last assertion of §1 gives the forbidden crossing. Thus every such $c$ occurs as the bad vertex of a selected contact over $\overline J$.

As $c\to s$ these contacts shrink uniformly to $p(s)$. A noncollapsed limit would retain the bad test at the mark, since $R$ could not reach the boundary. If two gaps carried nonzero opposite counts, both would also have incident counts, and we could argue in both directions. Every sufficiently near boundary point on **both** sides of $S=p(s)$ would then be bad in a shrinking contact.

For completeness, apply the extremum argument of A95 §4 with a wider cone. At $S=0$ take the bounding rays of an empty cone of width strictly between $\pi/4$ and $\pi$ for a linear basis. In these coordinates $K$ misses the positive quadrant. Points of $K$ on either positive coordinate ray inherit the cone and are on the boundary. So in a sufficiently small closed ball there are no such points.

If points of $K$ with first coordinate positive approach 0, maximize the second coordinate in the ball subject to the first being at least $t$, as $t\downarrow0$. The maxima tend to zero from below, and every maximizer tends to 0 since the positive ray is absent. Eventually the maximizers miss the sphere and are boundary points with the translated cone empty in this fixed ball. This contradicts the local angle test. The other coordinate gives the same argument.

In the remaining case $K$ is locally in a half-plane, say $y\ge0$ in orthonormal coordinates. Choose the sign of $x$ so points with $x>0$ approach 0. In a fixed small closed ball minimize $y+mx$ on $K$ with $x\ge t$, for fixed $0<m<1$. The minimizers again approach 0, are eventually boundary points and have empty cones $dx>0,\ dy<-m\,dx$ of width greater than $\pi/4$ there. This final contradiction proves uniqueness.

In particular on a class specifying **two** bad vertices and their gaps, a nonzero count requires their gaps to agree. The count prescribing these two vertices vanishes by using a loop with one supported endpoint throughout. Thus if any count survives, both opposite counts survive by the three-end identity.

## 4. Which rows must occur together

Work modulo two and write $x_I[B]$ for restriction to bad $B$ in gap $I$, and similarly for the other counts. The two endpoint versions of the minimum argument of A81 give
$$
                 x_I[U]=z_I[P],\qquad x_I[P]=z_I[Q].
$$
For the diagonal there is also
$$
                            y_I[U]=y_I[Q].
$$
Indeed on the loop prescribing $UQ$ use the minimum of the signed distances of $P,R$. Where both belong to $K$, the restriction at $U$ is locally constant. At a hit of $R$ read the same square as $Q,R,U,P$. The original $U$ now has role $Q$, and transposing the prescribed pair still gives a generator of the ordered chord cylinder. This proves the equality by the same isolated crossing argument.

Add the three-end relations restricted in turn at each bad vertex in $I$. All incident terms cancel in pairs, leaving
$$
                   y_I[P]+x_I[Q]+z_I[U]=0.                       \tag{2}
$$
This even holds separately for each pair of lifted angle differences at $B$ measured from its next geometric neighbor to the opposite and previous corners. These differences take discrete values, persist on the weak tests with all corners in $K$ and are unchanged by cyclic renaming. The sum over gaps is finite on the prescribed loops by compactness and isolation.

Thus odd $D$ requires an odd right-vertex term and exactly one odd acute term in the unique gap. The charged projections in §2 must satisfy two tests there.

* The right vertex requires a first projection for $\lambda=\pm i$ contained in the gap.
* The acute vertex requires a first projection for $\lambda=(1\pm i)/2$ or a **second** projection for $\lambda=\pm i$ contained in it.

Indeed matching the right vertex from the acute one gives $(1\pm i)/2$, and matching the other acute vertex gives $1\pm i$. Interchanging the two inputs to the latter map replaces $\lambda$ by $1-\lambda$ and preserves nonvanishing of degree. These tests need not involve distinct components.

The [exact polygon checker](../THREEINSIDE.md) decides the three-interior-corner crossing used in §1. The argument leaves the parity $S=D$ of A81 unresolved, even if the tests exclude every gap and hence give $D=0$.
