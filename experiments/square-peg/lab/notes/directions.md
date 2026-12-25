# A34 · Missing square directions and limiting convex bodies

Status: Proof draft

A convex body here is compact with nonempty interior. A square has direction $\theta$ when one center-to-vertex ray has that angle. Directions are taken modulo $\pi/2$. An inscribed square has positive size and all four vertices on the boundary.

## 1. Statements

**Open arcs.** Suppose a planar convex body $K$ misses at least one square direction. Fix $o\in\operatorname{int} K$. There is an open neighborhood $N$ of $\partial K$, avoiding $o$, such that every continuous path in $N$ whose lifted argument about $o$ has oscillation at least $4\pi$ contains a square. The path may reverse its angular motion. There is no endpoint identification or requirement that it be simple.

**Shrinking convex bodies.** Let $(K_t)_{0\le t\le1}$ be Hausdorff continuous and increasing by inclusion, with $K_0=\{p\}$ and positive-time sets convex bodies. Write $D(t)$ for diameter and $B(t)$ for minimum width. Suppose every subsequential Hausdorff limit as $t\downarrow0$ of
$$
 \widehat K_t=(K_t-p)/D(t)
$$
with nonempty interior misses at least one square direction. The direction may depend on the limit. Then any Jordan arc $z(t)\in\partial K_t$ either contains a square or is Liouville regular. A Jordan curve obtained by finitely concatenating such arcs and Liouville regular arcs therefore inscribes a square.

The only full-dimensional limits left by this test have a continuous family of inscribed squares sweeping out their boundary, one square per direction. We characterize these limits in §6 and show in §7 that the conclusion already holds when $\liminf_{t\downarrow0}D(t)/B(t)>\sqrt2$. The criterion leaves open, for instance, a round limit and the case of concentric homothetic squares.

## 2. A uniform size bound, including at corners

Use $e(\theta)=(\cos\theta,\sin\theta)$ and let
$$
 P_j=c+s e(\theta+j\pi/2),\qquad 0\le j\le3.
$$
Here $s>0$ is the circumradius. In orthonormal coordinates parallel to the sides and centered at $c$, these vertices have coordinates $(\pm a,\pm a)$ with $a=s/\sqrt2$.

If all vertices are on $\partial K$, every $q=(x,y)\in K$ satisfies
$$
 |x|\le a\quad\text{or}\quad |y|\le a. \tag{1}
$$
For instance, if $x>a,y>a$, the vertex $(a,a)$ lies strictly inside the triangle joining $q$ to $(-a,a)$ and $(a,-a)$. Indeed the vector from the vertex to $q$ has both components positive and the other two vectors run along the negative coordinate axes. A positive combination of the three vectors is zero. Convexity contradicts boundary membership. Reflections give (1). This requires no unique tangent or strict convexity.

If $K$ contains a disk of radius $r$, then $s\ge r$. Otherwise start at the disk center and move distance $t$ with $s<t<r$ along a diagonal whose coordinate signs agree with that center, choosing either sign for a zero coordinate. The resulting point exceeds $a$ in both absolute coordinates, violating (1). This excludes small squares even at right-angled vertices.

## 3. Odd degree from a missing direction

Translate $o$ to zero and rotate a missing direction to $0$. Let $g$ be the gauge of $K$ about zero, so $g(q)=\inf\{t>0:q\in tK\}$. It is continuous and convex. On square parameters define
$$
 F_j(c,s,\theta)=g(P_j)^2-1,\qquad F=(F_0,F_1,F_2,F_3).
$$
We claim that on a sufficiently large box of centers, a compact positive radius range and the angle interval $[0,\pi/2]$, the Brouwer degree at zero is odd. Degrees on closed boxes mean degrees on their interiors with no boundary zeros.

To see this, deform $g^2$ to $Q(x,y)=a x^2+b y^2$ for distinct positive $a,b$ by linear interpolation of functions. Write $F^\lambda$ for the corresponding four residuals, $0\le\lambda\le1$. Each unit sublevel set is convex and the unit level is its boundary by positive homogeneity of degree two. Choose $r,R>0$ so that the disk of radius $r$ about zero lies in both endpoint bodies and the disk of radius $R$ contains both. The same bounds hold throughout the deformation. By §2, all zeros have $r\le s\le R$ and $|c|\le R$, the upper bounds following from opposite vertices and their midpoint. Use
$$
 X=[-2R,2R]^2\times[r/2,2R],\qquad M=X\times[0,\pi/2].
$$
No zeros meet $\partial X$. At $\lambda=0$ the angular faces are zero-free by hypothesis. At $\lambda=1$, equality of opposite $Q$ values forces $c=0$. The remaining equations give $\cos(2\theta)=0$ and $(a+b)s^2=2$. This gives one regular zero in the interior. Indeed the two opposite differences have independent center derivatives since the matrix of $Q$ is invertible, and at $c=0$ $F^1_0+F^1_1$ and $F^1_0-F^1_1$ have independent radius and angle derivatives. Thus the final degree is $\pm1$.

During the deformation zeros may cross the angular faces. The degree change is even because
$$
 F^\lambda(c,s,\pi/2)=(F^\lambda_1,F^\lambda_2,F^\lambda_3,F^\lambda_0)(c,s,0).
$$
Here are details of the degree calculation. On the boundary of the five-dimensional prism $M\times[0,1]$ each four-dimensional face has a degree at zero, using its induced orientation. Intersections of faces contain no zeros, by the bounds on $\partial X$ and the two endpoint angular exclusions. The sum of face degrees is zero. Indeed approximate the continuous map on the prism uniformly by a smooth map so closely that all face degrees are unchanged by straight-line homotopy on face boundaries. Integrate the pullback of a smooth four-form of total integral one supported in a sufficiently small ball about zero avoiding the images of those boundaries. The integral on each face gives its degree, and their sum vanishes by Stokes since the form is closed. This argument needs no transversality for the original map. The faces from $\partial X$ have degree zero. The angular face degrees agree modulo two by the displayed cyclic permutation, so the two endpoint degrees agree modulo two as claimed.

## 4. Four independent times on one open path

At every zero of $F$ the center $c$ is interior to $K$ because it is interior to the square. In fact the direction of $P_j$ from zero differs from its direction from $c$ by strictly less than $3\pi/4$. For the vertex $(a,a)$ in §2 at least one coordinate of the interior point $o$ is strictly less than $a$, since otherwise a neighborhood of $o$ would violate (1). The vector from $o$ to that vertex therefore has at least one positive component. Its angle with $(1,1)$ is strictly below $3\pi/4$. Reflections give the same bound at each vertex.

Thus on an open neighborhood $U$ of all zeros, with closure compact in the interior of $M$, each vertex has a continuous lifted angle
$$
 \beta_j=\theta+j\pi/2+
   \operatorname{Arg}\!\left(P_j/e(\theta+j\pi/2)\right),
 \qquad -\pi<\operatorname{Arg}<\pi
$$
in complex notation. Choose $U$ small enough that this formula and the strict $3\pi/4$ angle bound hold throughout $\overline U$. By excision $\deg(F,U,0)$ is odd. Put
$$
 m=\min_{\partial U}\|F\|_\infty>0,\qquad
 N=\{q: |g(q)^2-1|<\min(1/2,m/2)\}.
$$
This is the neighborhood for the first assertion.

Let $z$ be a continuous path in $N$ with lifted angle $\alpha$ of oscillation at least $4\pi$. Restrict and reverse it as necessary so the endpoints attain the minimum and maximum in that order. Parametrize on $[0,1]$. For each fixed $j$, $\beta_j$ then lies in the open interval
$$
 (j\pi/2-3\pi/4,\ j\pi/2+\pi/2+3\pi/4)
$$
of length $2\pi$. By adding a multiple of $2\pi$ individually to each $\beta_j$ fit these intervals between $\alpha(0)$ and $\alpha(1)$, so all endpoint inequalities on $\overline U$ are strict.

On $U\times(0,1)^4$ take four independent path times $t_j$. Use eight equations in two groups,
$$
 \big(g(P_j)^2-g(z(t_j))^2\big)_{j=0}^3=0,
 \qquad
 \big(\alpha(t_j)-\beta_j\big)_{j=0}^3=0.
$$
The second group excludes the time faces and the first excludes the parameter boundary by the choice of $m$. Homotope the first group to $F$ by replacing each $g(z(t_j))^2$ linearly by $1$. Homotope the second group linearly to $(2t_j-1)_j$. The same boundary exclusions hold throughout. The final product map has odd degree, so the original equations have a solution. Equal lifted directions and equal positive gauges imply $P_j=z(t_j)$. The four points are distinct since $s>0$. This proves the open arc assertion.

## 5. A compactness argument for nested families

The open arc criterion holds uniformly in a Hausdorff neighborhood of any body missing a direction. Indeed for fixed $o$, all sufficiently close convex bodies have $o$ interior and boundary in $N$. To see this put $o=0$, take $r$ as in §3, and use the support functions. A body at Hausdorff distance $h<r$ from $K$ lies between $(1-h/r)K$ and $(1+h/r)K$ by inclusion, so its boundary gauge is between $1-h/r$ and $1+h/r$.

Assume the arc contains no square. Use the width bands and diameter doublings of [A33 §2](width.md). In units of $b=2^{-k}B(1)$ about $p$, a block has $1\le B\le2$ and $D_0\le D\le2D_0$, where $D_0$ is the initial scaled diameter. On a block with $D_0\ge10^9$, A33 §§2–6 apply directly. Those sections use only these block bounds. They give $O((1+\log(2D_0))^9+\Delta D)$ pieces, with $\Delta D$ the scaled diameter increase, and an interior center on each piece about which the angular oscillation is less than $4\pi$.

On the other blocks all scaled bodies lie in a fixed disk of radius $C=2\cdot10^9$ about zero and have width at least 1. Consider all limits of these bodies as $k\to\infty$. This limit set is compact by compactness of the bounded closed family of convex sets in the Hausdorff metric, or by equicontinuity of their support functions. Each limit has nonempty interior. Rescaling by its diameter gives one of the limits in §1, so each misses some direction. If the limit set is empty these blocks disappear for large $k$. Otherwise there is a uniform $\delta>0$ such that for all sufficiently large $k$, the Hausdorff $\delta$-ball about each such body lies in one of the neighborhoods in the first paragraph of this section. Indeed cover the compact limit set by finitely many balls of half the available radii. All sufficiently late bodies belong to this union by compactness. Use the minimum of the half radii.

Partition each of these blocks into $O(1)$ pieces of Hausdorff diameter below $\delta$, independently of $k$. Take a finite net of unit directions of mesh less than $\delta/(8C)$. The support values are monotone in time, continuous, bounded in absolute value by $C$, and $C$-Lipschitz in the direction. Cut when their sum has grown by $\delta/2$. On each piece all support values change by less than $\delta$, giving the desired Hausdorff bound. The first paragraph now supplies a fixed interior center on each piece and angular oscillation less than $4\pi$ by §4.

Thus on every sufficiently late width band the count of pieces, in original units, is at most
$$
 C_1\left[(1+\log(D(1)/b))^{10}+\Delta D_k/b\right],
$$
where $\Delta D_k$ is the diameter increase on that band. This follows by summing over at most $1+\log_2(D(1)/b)$ blocks. The centered primitive argument in [A33 §7](width.md) now applies without change. In particular moving to a common interior center on a positive compact interval increases each oscillation by at most $2\pi$, and the primitive bound on a piece is controlled by its final area, at most $2bD(1)$, up to the single telescoping differential. The tail sums converge since $\sum_k\Delta D_k$ telescopes. The remaining interval away from zero is handled by [A32 §7](convex.md). This gives Liouville regularity. For the Jordan curve conclusion apply [Asano–Ike, Proposition 2.7 and Theorem 1.1](https://arxiv.org/abs/2609.11598v3).

## 6. The exceptional bodies

A convex body has every square direction if and only if its boundary admits a homeomorphic parametrization
$$
 P(\theta)=c(\theta)+s(\theta)e(\theta),\qquad
 c(\theta+\pi/2)=c(\theta),\quad
 s(\theta+\pi/2)=s(\theta)>0,
 \qquad \theta\in\mathbb R/(2\pi\mathbb Z).
$$
The center and radius functions can be taken continuous and of bounded variation. In particular the tests leave more possibilities than constant-radius families.

The displayed representation immediately supplies a square at every angle. For the converse first observe that two inscribed squares in one direction must have the same size. In coordinates as in (1), a larger square would have a corner strictly beyond both coordinate bounds by choosing its corner signs to agree with its center displacement. For equal sizes the same argument forces at least one coordinate of the center displacement to vanish.

We show that two distinct squares of the same direction would exclude nearby directions. After exchanging axes suppose their centers differ horizontally. Their top corners lie on one horizontal line and their bottom corners on another. Both are support lines, since three distinct collinear boundary points of a convex body lie on a supporting line. The top and bottom faces then share a horizontal projection interval of length strictly greater than the side length $2a$. Every square of this direction has size $2a$, hence uses these same two supports. Of its two vertical sides at least one has abscissa strictly inside the common projection interval. Its two endpoints lie in the relative interiors of the respective faces.

If distinct directions approach this direction, take corresponding inscribed squares and pass to a convergent subsequence, using §2 and boundedness. The limiting square is nondegenerate and has the property just proved. The two endpoints of that particular side of each nearby square must lie on the same two horizontal supports, since the boundary near an interior point of a face is locally straight. Translating these two endpoints to the other side of the nearby square cannot have any vertical component, since either sign would put a vertex outside the strip. This contradicts the change of direction.

Thus a body having all directions has one square per direction. Its center and radius depend continuously on direction by the same compactness argument and uniqueness. Form $P$ as above. The angle estimate of §4 implies that $P$ has winding number one about any interior point, hence maps onto the boundary. It is injective as well. Suppose two squares share a vertex. A supporting line there confines their two right-angle sectors to a common closed half-plane. If the sector starts differ by $0$ or $\pi/2$ in absolute value the directions coincide. If their difference is strictly between these values, one side ray of the smaller square at the vertex is strictly inside the other square's sector. The adjacent vertex on that ray has both coordinates along the larger square's sides strictly positive and strictly less than its side length, even in case of equal lengths. This is impossible on the boundary of $K$. So shared vertices occur only in the same square, where each vertex occurs once as $\theta$ runs through its four representatives. The resulting boundary homeomorphism has bounded variation since a convex boundary is rectifiable. The center is the average of four quarter-period shifts of $P$, and the radius is $|P-c|$, yielding the variation assertion.

## 7. A sharp diameter bound on the exceptional bodies

Every body with all square directions satisfies
$$
 D\le\sqrt2 B .
$$
The constant is attained exactly by squares. In particular the nested conclusion of §1 holds whenever $\liminf_{t\downarrow0}D(t)/B(t)>\sqrt2$, by continuity of width and diameter under Hausdorff convergence.

Take any two boundary points and their squares from §6. Call the radii $r\ge s$ and take the angle between the two directions modulo quarter turns to be $\delta\in[0,\pi/4]$. By choosing representatives and reflecting the body if necessary, the second square is turned counterclockwise through $\delta$ relative to the first. Write the first vertices as $P_j=c+r e_j$ with $e_j=J^j e_0$ and $J$ the positive quarter turn. The second vertices in matching order are
$$
 Q_j=c'+s(\cos\delta\, e_j+\sin\delta\, J e_j).
$$
By the positively oriented homeomorphism in §6, $Q_j$ is on the counterclockwise boundary arc from $P_j$ to $P_{j+1}$. Convexity and the cyclic orders $(P_{j-1},P_j,Q_j)$ and $(P_j,Q_j,P_{j+1})$ give
$$
 (Q_j-P_j)\cdot J e_j \ \ge\ |(Q_j-P_j)\cdot e_j| .
$$
Indeed the two ordered triples have nonnegative signed area, and these two inequalities allow equality on flat faces.

Put $c'-c=X e_0+Y J e_0$, $A=s\cos\delta-r$, $T=s\sin\delta$. The four inequalities read
$$
 T+Y\ge|A+X|,\quad T-X\ge|A+Y|,\quad
 T-Y\ge|A-X|,\quad T+X\ge|A-Y|.
$$
Expanding the absolute values gives all eight sign choices in $T\ge\pm A\pm X\pm Y$. Consequently
$$
 |c'-c|\le |X|+|Y|\le T-|A|=s(\sin\delta+\cos\delta)-r.
$$
This estimate also shows that the centers and radii of §6 are Lipschitz functions of angle, since both $|c'-c|$ and $r-s$ are bounded by $s\sin\delta$.

Let $n$ be a minimum-width normal. Among the diagonal rays of the two squares, successive angular gaps alternate between $\delta$ and $\pi/2-\delta$, allowing ties. One such ray therefore makes angle at most $\pi/4-\delta/2$ with $n$. Projecting its two opposite vertices gives
$$
 B\ge 2s\cos(\pi/4-\delta/2)=
 \sqrt2 s\big(\cos(\delta/2)+\sin(\delta/2)\big).
$$
The original two boundary points are at distance at most
$$
 r+s+|c'-c|\le s(1+\sin\delta+\cos\delta)
 \le\sqrt2 B\cos(\delta/2)\le\sqrt2 B .
$$
Taking a diameter pair proves the bound.

In the equality case $\delta=0$ for this pair, so its endpoints are opposite vertices of a single square of radius $r=B/\sqrt2$. The sides must be parallel and perpendicular to the minimum-width normal, since projecting that square already gives width at least $B$. Take this square as the first one in the four inequalities above and compare it to any other square, with radius $s$ and relative angle $\delta$. The same inequalities, now using $|A|\ge r-s\cos\delta$ regardless of which radius is larger, imply
$$
 r+|c'-c|\le s(\sin\delta+\cos\delta)\le B/\sqrt2 .
$$
The last inequality follows from the second square's projection on the minimum-width normal. Thus every square has this same center and lies in the first square, because its two spans along the first square's axes are equal and at most $B$. By §6 their vertices cover the boundary, so $K$ is the first square. Conversely a square has all directions by quarter-turn symmetry and has diameter $\sqrt2$ times its minimum width. Thus if $\liminf D/B=\sqrt2$ it suffices to exclude square limits after normalization.

**Rigidity at equality.** If $D=\sqrt2 B$, the last inequality for a diameter pair forces $\delta=0$. By uniqueness the two points are opposite vertices of one square, of radius $r=B/\sqrt2$. Its projection onto the minimum-width normal is at least $\sqrt2 r=B$, so the normal is parallel to one side. Compare this square to any other of radius $s$ at angular difference $\delta\in[0,\pi/4]$. We have $s\le r$ by the diameter. The center inequality above and the width projection of the second square give
$$
 r+|c'-c|\le s(\sin\delta+\cos\delta)\le B/\sqrt2=r.
$$
Thus all the squares have the same center. Their spans parallel to the two initial sides are equal and at most $B$, so they all lie inside the initial square. Surjectivity in §6 proves $K$ equals that square. Conversely a square admits all directions by scaling concentric rotated squares up to first contact. This proves sharpness for the missing-direction condition. If the lower limit of the aspect ratio is exactly $\sqrt2$, the nested result still applies when square limits are excluded.

[Exact polygonal direction test](../DIRECTIONS.md)
