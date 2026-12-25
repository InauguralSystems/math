# A79 · Only two angular sheets can carry observer degree

Status: Proof draft

Let $p$ be a positive Jordan traversal of period one, $\Gamma$ its trace and $\Omega$ its interior. Put $U=p(u)$, $Q=p(q)$. Fix any non-real complex $\lambda$ and set
$$
               F(U,Q)=U+\lambda(Q-U).
$$
On each component $T$ of $F^{-1}(\Omega)$ the projection to $\Omega$ is proper as in [A67](observer.md). Use the orientation of $(u,q)$ to define its degree over $\Omega$ and call a component *charged* when its degree is nonzero. For $P=F(U,Q)$ set
$$
  \alpha=\operatorname{Arg}((\lambda-1)/\lambda)\in(-\pi,\pi),\qquad
  k=(\Delta_P(U,Q)-\alpha)/(2\pi).
$$
Here $\Delta_P(U,Q)$ is the change in argument about $P$ on the forward boundary arc. Since $(Q-P)/(U-P)=(\lambda-1)/\lambda$, the integer $k$ is exactly the winding after closing the arc by the straight chord. It is constant on $T$.

**Claim.** If the degree on $T$ is nonzero, $k\in\{0,1\}$. This holds with no square assumption. In particular all three lists in [A71](balance.md) have just these possible charged angular labels, regardless of the winding of smaller arcs.

## 1. Two spanning families from one component

The conclusion uses a slightly stronger form of the loop argument in [A68](itinerary.md). Take the cylinder of pairs $(U,P)$ of distinct boundary points. At a solution with $Q=U+(P-U)/\lambda$ on the boundary, require $(u,q)\in\overline T$. Every winding-one loop of these pairs has such a solution. Indeed push $P$ a little into the disk by a fixed collar and use the surface $Q\in\Gamma$ parametrized by $(u,q)\in T$ in $S^1\times\Omega$, with coordinates $(u,P)$. Its generator intersection is the nonzero degree of $T$. Thus every pushed loop meets this specific component. Pass to the limit at contact parameters. The original endpoints stay distinct and the non-real multiplier ensures three distinct vertices. The same conclusion holds with $(Q,P)$ in place of $(U,P)$ by interchanging $U,Q$ and using $1-\lambda$.

These two sets of solutions are closed in their respective open cylinders. The [A68 §3](itinerary.md) annular separation and compact-band limit argument gives a connected family spanning every forward gap on each cylinder. Consequently at least one of $U,P$ is supported somewhere on the first family, and at least one of $Q,P$ somewhere on the second. Indeed the two projections together miss at most two boundary points, by [A55 §5](marked.md), and the hull has at least three distinct supporting points. This reasoning does not involve the fourth corner or its position.

## 2. Reading the angular labels at support

Take the continuous real arguments $\beta_{ST}$ from [A74 §1](bridge.md), with a second boundary time taken on the next positive lap from the first. For an interior target use the same inward extension. In addition to $k$ there are two constant integers on $T$
$$
 a=\frac{\beta_{UP}-\beta_{UQ}-\operatorname{Arg}\lambda}{2\pi},\qquad
 c=\frac{\beta_{QP}-\beta_{QU}-\operatorname{Arg}(1-\lambda)}{2\pi}.
$$
Here $\beta_{QP},\beta_{QU}$ start with $Q$ on the forward lap from $U$. These defects persist on the noncollapsed closure contacts of the two families. At a support of $U$ one has $a=0$ and at a support of $Q$ one has $c=0$, since all inward directions fit a semicircle, as in A74 §2.

If $P$ is supported at any contact in either family, the arc from $U$ to $Q$ avoiding $P$ sees it in a single closed semicircle of directions. Its argument increment is therefore principal, since the endpoint vectors are not collinear. If it is the forward arc, $k=0$. If it is the reverse arc, $k=1$ by subtracting that arc's increment from the full interior turn before taking the limit. This uses convergence on the arc away from $P$, even if $U,Q$ vary.

Otherwise the two families force $a=c=0$. The flip identity $\beta_{QU}=\beta_{UQ}+\pi$ gives
$$
 \Delta_P(U,Q)=\beta_{QP}-\beta_{UP}
   =\pi+\operatorname{Arg}(1-\lambda)-\operatorname{Arg}\lambda+2\pi(c-a).
$$
The two principal arguments have opposite signs and their absolute values sum to less than $\pi$ by the triangle angle sum. For $a=c=0$ the displayed increment therefore lies in $(0,2\pi)$, again giving $k=0$ or $1$.

In general $k=\mathbf 1_{\Im\lambda<0}+c-a$. In particular on a charged component for $\Im\lambda<0$ the labels satisfy $a-c\in\{0,1\}$ and for $\Im\lambda>0$ they satisfy $a-c\in\{0,-1\}$. In A71 the diagonal uses $\lambda=(1-i)/2$ and the side lists use $\lambda=\mp i$.

## 3. What the projected arcs must cover

At a supported $P$ the value of $k$ dictates the order, $UPQ$ when $k=1$ and $UQP$ when $k=0$. If $a\ne0$, the first spanning family must use precisely that chronological order throughout, since it has a supported $P$ and three distinct vertices. Furthermore $U$ remains in one connected arc of the nonsupport locus. The projection of $P$ on this family consequently covers all support points with at most two exceptions. The same holds with $Q$ on the second family when $c\ne0$.

Write $I,J$ for the projections of $T$ onto $u,q$. Each is a connected open subset of the clock circle. They may be the full circle. The following restrictions hold for any charged component.

1. The closures of $I,J$ meet. In fact along the first family, as the directed gap $UP$ tends to zero, all three spatial points coalesce since $P-U=\lambda(Q-U)$. Compactness of the torus and injectivity give a point of the time diagonal in $\overline T$.
2. If $I$ is a proper arc then the first family realizes **every** $P$ with time outside $\overline I$. Indeed when $\overline I$ is proper, lift $u$ into its representative closed interval $[l,r]$ of length less than one. Adding the forward gap $UP$ gives a connected set of real times with infimum at most $r$ and supremum at least $l+1$. The interval $(r,l+1)$ follows. The second family has the analogous property using $J$.
3. If $a\ne0$ then $I$ is contained in one nonsupport arc, and at least one support lies outside $\overline I$. The first family has the order specified by $k$ above. It forces $T$ to approach the end $q-u\bmod 1\to k$. For $k=1$ take the gap $UP$ tending to one, since $Q$ follows $P$ on that lap. For $k=0$ take the gap $UP$ tending to zero, since $Q$ precedes $P$. This first gives pairs in $\overline T$ and one can approximate each noncollapsed pair by a point of $T$. The same conclusion holds for $c\ne0$ by exchanging the endpoints, which replaces $k$ by $1-k$.
4. Suppose a support time $s$ misses $\overline I\cup J$ or $I\cup\overline J$. Then $T$ stays **uniformly away from the end $1-k$**. Indeed whether $s$ lies strictly on the forward arc from $u$ to $q$ is constant on $T$. That indicator must equal $k$. To see this, take interior observers tending to $p(s)$. Each has a preimage in $T$ by nonzero degree. A limit of such pairs cannot collapse at $s$ since one projected closure misses $s$. Neither endpoint of the limit can equal $p(s)$, by the affine equation. Thus the indicator persists and is $k$ by the support calculation. Now along any collapsing sequence of pairs the limiting point cannot be $p(s)$. The directed gap therefore tends to one if the forward arc contains $s$, and to zero otherwise. Compactness proves the uniform exclusion.

In particular item 4 always applies when $a,c$ are both nonzero. Choose a support outside $\overline I$, which is possible by item 3. It also misses $J$ since $c\ne0$.

There is an elementary size check as well. With $D=\operatorname{diam}\Gamma$, surjectivity and the affine equation give
$$
 D\le |1-\lambda|\operatorname{diam}p(I)+|\lambda|\operatorname{diam}p(J).
$$
For the diagonal in A71, each projected diameter must be at least $(\sqrt 2-1)D$. Thus if every nonsupport arc has smaller diameter, every charged diagonal component has $a=c=0$ and $k=1$.

## 4. Finite controls

The [polygon checker](../CHARGED.md) computes the projected open arcs, both defects and the degrees. On the example with a spiral indentation the diagonal list includes a component with $k=2$ having eight roots at a single observer. Four roots have each sign. Another component has $k=-1$. Both degrees are zero. On the right triangle $(0,0),(3,0),(0,3)$ all three lists of A71 have nonzero degrees on some components. These restrictions alone do not exclude that case on arbitrary Jordan curves.
