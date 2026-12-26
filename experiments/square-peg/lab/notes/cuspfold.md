# A one-sided slope test at a graph tip

Status: Proof draft

## 1. Two slopes that would be needed for a return

At an inward tip between continuous graphs as in [L187](cuspray.md), suppose the lower graph $f$ is 1-Lipschitz and there is $0<l\le1$ such that for every $0\le r<t$ sufficiently close to the origin
$$
       f(t)-f(r)\ge-l(t-r),\qquad
       b(t)-b(r)\le (t-r)/l.                                    \tag{1}
$$
There is no bound on how steeply the upper graph $b$ can drop. A reflection with reversal of traversal keeps (1) and exchanges which graph must be 1-Lipschitz.

**Claim.** Under exclusion of all-good squares every sufficiently short contact arc strictly containing this tip has value zero. Thus these points, together with any mix of the alternatives of [L184](coneband.md) and [L188](cuspmeasure.md), suffice for an all-good square if they cover the curve, by [L183](capchain.md). In particular the claim covers all 1-Lipschitz lower graphs with upper graphs of upward slope at most one. The case of a nondecreasing 1-Lipschitz lower graph allows any continuous upper graph by L188 alone.

The independent connected-set result of [L189](cuspaction.md) required absolute slope bounds. Here the signed information about **which** equation carries the degree lets us dispense with most of those bounds.

## 2. Keeping only the lower equation

Use exactly the variables of L189 (1), in particular
$$
 \begin{aligned}
 h&=b(q)-f(x),\quad d=x-q,\quad s=q-h,\quad z=x-h,\\
 B&=b(s)-b(q)+d,\qquad F=f(x)-d-f(z).
 \end{aligned}
$$
Suppose $\mu(I)\ne0$. By L188 §2, which uses only the lower Lipschitz bound of one, for every sufficiently small $q>0$ there is a compact selection of roots of $F=0$ in $x$ of degree $-\mu(I)$ with
$$
              h,s,z,B>0,\qquad Y=f(z)+h=b(q)-d<b(s).             \tag{2}
$$
Indeed these are the lower-bank hits of the horizontal ray in L187 §5. At any such hit the minimum defining $v$ equals $F$ in a neighborhood. Both $z$ and the upper slack there are positive, the latter by $b(z)>f(z)$ for $d<0$ and $b(s)>Y=f(z)+h$ for $d\ge0$. The other output $u$ stays positive. Thus these roots are relatively open among zeros of $F$ and can be isolated together on any compact positive band of small $q$. Compactness there follows from L187 and the exclusion of the common tip in L188 §2. All coordinates tend uniformly to zero as $q\to0$ on the selection.

Fix a small right endpoint $q_0$ for these bands. Choose a level $s_*>0$ strictly below the minimum of $s$ on the selection at $q_0$, with
$$
                b(r)+lr\ge b(s_*)+ls_*
                          \qquad(s_*\le r\le q_0).               \tag{3}
$$
This is possible because $b(r)+lr>0$ for positive $r$, by (1) and $b>f$. Take a minimum on $[\epsilon,q_0]$ as $\epsilon$ decreases.

## 3. A simple generated path after contraction

On each band $[\epsilon_n,q_0]$ with $\epsilon_n\downarrow0$, take a relatively open isolating neighborhood of the selected compact set in the $(q,x)$ strip. Its closure stays in the strict region of (2) with $x$ in the open graph interval, and all original roots in its closure belong to the selection. Also take the neighborhood within distance $1/n$ of that set.

Interpolate both graphs linearly on sufficiently fine common meshes including the origin, then multiply both heights by $\lambda_n<1$ close to one. Use subscript $n$ for the new data. We may take uniform errors tending to zero, with $\lambda_n\uparrow1$. On each fixed band choose the errors small enough to preserve the strict inequalities on the chosen closure and avoid any zeros on its relative boundary throughout straight interpolation of the equation $F$ to $F_n$. This uses compactness, and imposes no condition on squares of the approximations. The degree in $x$ stays nonzero. Thus the approximating zero set in the neighborhood has a connected component meeting both ends by the clopen continuation argument in L187 §5. It contains a simple polygonal path joining those ends. Indeed the whole approximating equation is piecewise affine on a finite polygonal subdivision, by subdividing for the argument $z$ of $f_n$. The isolated set is a union of components in the compact strip with $x$ in the closed graph interval. Such components are finite unions of convex polyhedra, so one can triangulate and take a simple path.

We show that **the image** of this path under $(q,x)\mapsto(s,Y)$ is also simple, although the path need not be a graph over either coordinate. Suppress subscripts on the variables for the moment. For two parameters giving the same $(s,Y)$ the differences satisfy
$$
 \begin{aligned}
 \Delta d&=\Delta z,\quad \Delta q=\Delta h=-\Delta f_n(z),
                  \quad \Delta b_n(q)=\Delta z,\\
 \Delta x&=\Delta z-\Delta f_n(z),\qquad
 \Delta f_n(x)=\Delta z+\Delta f_n(z).
 \end{aligned}                                                     \tag{4}
$$
If $\Delta z=0$ the two parameters agree. Otherwise take $\Delta z>0$. The lower graph now has Lipschitz constant at most $\lambda_n<1$, so $\Delta x>0$ and $\Delta f_n(x)<\Delta x$. Hence **$\Delta f_n(z)<0$**. Thus $0<\Delta q\le\lambda_n l\Delta z$. By (1) and linear interpolation,
$$
                  \Delta z=\Delta b_n(q)\le
                    (\lambda_n/l)\Delta q\le\lambda_n^2\Delta z,
$$
a contradiction. This explains why downward secants of the upper graph never enter the estimate.

## 4. The stopping level

Any subsequential limit of points on these paths with positive limiting $q$ belongs to the original selection, by the shrinking neighborhoods and compactness on positive bands. At limiting $q=0$ all data tend to zero. Consequently the initial $s$ tends to zero and at the other end $s$ stays strictly above $s_*$ for large $n$. Stop at the first attainment of $s_*$, and start at the last earlier attainment of the initial $s$ value.

The intervening generated arc is simple and lies strictly below $b_n$ with $s$ strictly between its endpoint values in the interior. Applying [L189 §3](cuspaction.md) with these graphs gives
$$
 \begin{gathered}
 A_n(\mathrm{stop})<A_n(\mathrm{start}),\\
 A_n=\int_s^q b_n-\int_z^x f_n-(h^2-d^2)/2 .
 \end{gathered}
$$
The start data tend to zero since no positive limiting $q$ can have $s=0$. Hence the right side tends to zero. Every limit of stop data has $s=s_*$ and is an original hit of (2). The action converges along that subsequence to its value for the original graphs.

For this last value the estimate of L189 §4 still holds. Indeed $a=d/h$ is in $[-l,1]\subseteq[-l,1/l]$. In the lower estimate for $b$ use (3) and the upper slope bound $1/l$. In the upper estimate for $f$ use upper slope $1\le1/l$ and lower slope $-l$. The strict slack $b(s_*)>Y$ therefore gives
$$
              2A/h^2>\frac{(1-l-(1+l)a)^2}{1+l^2}\ge0 ,
$$
a contradiction. No simple limiting path is asserted. In the [exact example](../CUSPFOLD.md) a full interval of original roots generates the same point.

The remaining unrestricted problem includes tips with no useful one-sided slope bounds as well as arms that cannot be written as graphs in any common frame.

## 5. A test pair with a common tangent

For $0\le r\le1/8$ start with $f(r)=-r^2/2$ and $b(r)=r^2$. At each $a=2^{-n}$, $n\ge4$, modify the two heights by triangular functions as follows. Each function vanishes at the ends of its support and is linear on either side of its peak.

* Subtract from $f$ a triangle on $[a,a+2a^2]$ of height $3a^2/4$ at $a+a^2$.
* Add to $b$ a triangle on $[a,a+2a^2+a^3]$ of height $a^2$ at $a+2a^2$.

The supports at different scales are disjoint. Both graphs are $O(r^2)$, so the two rays coincide. On the lower graph the slopes are $-r$ or $-r\pm3/4$, all within the unit bound. The rise from the falling to the rising side of a dip exceeds $45^\circ$ in angle, violating the ordered slope test in this frame. The upper graph has slopes at most $2r+1/2\le3/4$ but its falling sides have slope $2r-1/a$ with unbounded magnitude. The stated one-sided bounds on all secants follow by summing over the pieces on compact positive intervals and taking limits to zero.

Thus (1) holds with $l=1$ even though the absolute product test in L189 does not apply in this frame. The conclusion concerns the local arc value under square exclusion.
