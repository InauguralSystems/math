# A mean-value obstruction to loops of midpoints

Status: Proof draft

## 1. Statement

Use the hypotheses and generic diameter $D$ of [L265](levelslices.md). Consider one of the two products $A\times Z$ there, with selected pair $(a_0,z_0)$ and midpoint $m_0$. Assume $Z$ is rectifiable on a neighborhood of $z_0$. Omit the countably many diameters twice the radius of a circular subarc. In making the generic exclusions of L265 we use the one-dimensional area formula also to omit critical and nondifferentiability values on the countable Lipschitz graph patches for each rational first clock, as detailed below.

**Claim.** In a neighborhood of $m_0$ the compact midpoint set $M_D$ contains no simple closed curve lying entirely in that neighborhood.

The key step is an integer function $N$ locally constant off $M_D$. On a disk whose boundary misses $M_D$ its average must agree with the value on the boundary. Two such disks approaching a putative simple closed component, one from each side, would then have the same limiting boundary value. The component forces a difference of one.

## 2. A degree with an integrable bound

Write $\rho=D/2$. Restrict the second arc to a shorter rectifiable compact subarc containing $z_0$ in its interior, with endpoints off the circle of radius $\rho$ about $m_0$. This is possible by the circular arc exclusion. Write $z(t)$ for this shorter arc in arclength on $[0,l]$. Take an open ball $B$ about $m_0$ sufficiently small for the following properties.

* $|z(t)-w|\ne\rho$ at both ends for $w\in\overline B$.
* If $w\in\overline B$ and $a=2w-z(t)\in\Gamma$, then $a$ is in the interior of $A$. Here take the shorter arc small first.
* All pairs of $F_D$ with midpoint in $\overline B$ use the interiors of the shortened intervals. This follows from compactness and uniqueness over $m_0$.

Let $\Omega$ be the bounded Jordan domain. In a parameter cylinder define
$$
   w(t,\theta)=z(t)+\rho e^{i\theta},\qquad
   a(t,\theta)=z(t)+2\rho e^{i\theta},\qquad
   V=\{0<t<l,\ a(t,\theta)\in\Omega\}.
$$
On $B\setminus M_D$ let $N$ be the degree of $w$ on $V$, in the orientation $dt\wedge d\theta$. It is well-defined and locally constant since the boundary image misses these points. The map $w$ is Lipschitz. By the area formula $N$ is integrable on $B$, extending it arbitrarily by zero on the null exceptional set. For a closed round or Jordan disk $H\subset B$ with null boundary, the degree formula gives
$$
          \int_H N = \int_{V\cap w^{-1}(H)} \det Dw .            \tag{1}
$$
Here and below use the signed area formula for Lipschitz maps. Outside the image of the boundary and a null set of critical and nondifferentiability values, the fiber is finite with local degrees given by the signs of the Jacobians. Indeed at a point with invertible derivative the linear approximation isolates the point in its fiber and gives its local degree.

Approximate $\Gamma$ as a traversal by positively oriented Jordan polygons with domains $\Omega_n$. Independently approximate $z(t)$ by polygonal interpolants $z_n(t)$ on a uniform mesh. They have speed at most one and derivatives converging almost everywhere to $z'$ by differentiation of integrals. Use $D_n\to D$ chosen regular on all open edge products and all edges of their clock cells, and avoiding all corner values, for the distance between the two polygonal paths. This is possible by Sard on finitely many open faces. Use $\rho_n=D_n/2$ in the cylinder. The first two bullet conditions persist for the approximations, with clocks in the original first interval.

The polygon degrees $N_n$ agree with $N$ eventually on every compact subset of $B\setminus M_D$. For example all preimages over a sufficiently small closed neighborhood of each such value stay away from the cylinder ends, and split compactly by membership of $a$ in the interior or exterior. That membership is stable under the approximations by uniform convergence and winding. Degree on a fixed neighborhood of the interior part is stable by homotopy. In (1) the polygon integrals converge to the original one for disks with boundary off $M_D$. In fact the determinants converge almost everywhere and are uniformly bounded. Membership can fail to stabilize on $w^{-1}(\partial H)$ or where $w\in H$ and $a\in\Gamma$. Both have zero absolute Jacobian integral by the area formula, since their $w$ images lie in $\partial H$ or $M_D$. This proves convergence by dominated convergence.

## 3. The mean identity

Take a smooth closed Jordan disk $H$ compactly inside $B$ with boundary disjoint from $M_D$. We claim
$$
                   \int_H N = |H|\,N(\partial H).                \tag{2}
$$
Here $N(\partial H)$ is the constant value on that connected boundary. By §2 it suffices to prove this on the polygons for late $n$.

In the clock product with first coordinate $s$ traversing the whole first polygon $\gamma_n$, the regular level
$$
                 |\gamma_n(s)-z_n(t)|=D_n
$$
is a finite union of piecewise smooth curves, closed or ending on the two terminal $t$ edges. In each cell this is a conic or a pair of straight lines, with the usual edge gluing by regularity. Map each curve to the parameter cylinder by recovering $\theta$ from the direction of $\gamma_n(s)-z_n(t)$. These are precisely the interior boundary curves of $V_n$ with their boundary orientations. These orientations correspond up to a single overall sign to the oriented boundary of the sublevel region in the clock product. To see the sign put $e=e^{i\theta}$ and $F=|\gamma_n(s)-z_n(t)|$. The $t$ component of the sublevel boundary tangent $(-F_t,F_s)$ is $F_s$. In the cylinder a defining function increasing toward the exterior uses the outward normal $-i\gamma_n'$ at the positively oriented first polygon, up to positive scaling. Its $\theta$ derivative is $-D_n\gamma_n'\cdot e$. Thus the $t$ component of the corresponding boundary tangent is $D_n F_s$. This gives the same orientation where $F_s\ne0$, extending across isolated zeros. A whole interval with $F_s=0$ would have constant $t$ by regularity, impossible on a nonconstant first edge.

The degree on $H$ equals the boundary winding, almost everywhere. The boundary images avoiding $H$ contribute a constant there, since the parts in the cylinder ends also avoid $H$. The remaining pieces are complete closed level curves whose midpoint projections lie in the interior of $H$, by the gap on $\partial H$. Each contributes zero integral. In fact write $a=\gamma_n(s)$, $z=z_n(t)$, $m=(a+z)/2$, $v=(a-z)/2$ and $\lambda=(x\,dy-y\,dx)/2$. Along each such curve
$$
             2\oint\lambda_m=
                   \oint\lambda_a+\oint\lambda_z-2\oint\lambda_v=0 .
$$
Both endpoint clocks run in intervals so their primitives return. The vector $v$ has constant length and zero net turn by the small patches. The left side is twice the signed area of the projected curve, equal to twice the integral of its winding. This proves (2) for the polygon and hence in the limit.

## 4. The two sides of an embedded component

Suppose there were a simple closed curve $C$ in $M_D$ in a smaller ball concentric with $B$. It is a full component by L265, as is its homeomorphic preimage $C_0$ in the clock level. Both lie in the interiors of the relevant charts. In either plane there are arbitrarily thin closed annuli about the specified Jordan curve with smooth Jordan boundaries missing the entire compact level set in that plane. Here thin means contained in any prescribed Jordan collar, with the curve in the interior and separating the two boundaries.

Indeed take a relatively clopen part of the compact level containing the component inside the collar, by compact component separation. A smooth function equal to one near this part and zero outside the collar and near the rest of the level has an intermediate regular value. The component of the superlevel containing the curve has an outer boundary and a hole boundary around a fixed point in the inner complementary disk of the collar. These two circles work. This argument permits infinitely many other components converging to the chosen one.

On sufficiently thin such clock annuli the two boundary circles have **opposite signs of $F-D$**, where $F=|a-z|$ in the original clock rectangle. To see this, choose a short subarc of $C_0$ whose second clocks are interior to one of the graph subarcs of L265 §2. Such a choice is possible since no nontrivial subarc projects to a point in either coordinate. The first projection of this subarc also contains an interval. Take a rational first clock strictly between the readings at two points on the subarc. Its vertical meets the subarc finitely often, and at some such meeting the subarc passes from one side of that vertical to the other. In choosing $D$ we can require that on every one of the countably many graph subarcs all readings at every such rational first clock occur at differentiability points with nonzero derivative of distance in the graph parameter. Indeed the image of the nondifferentiability set is null by Lipschitz continuity and that of the zero-derivative set is null by the one-dimensional area formula.

Thus on a short vertical segment about the selected meeting, $F-D$ changes sign and has just one zero. The two ends are on opposite sides of $C_0$. This is the local crossing criterion for a Jordan curve, obtained by cutting a small disk along the vertical segment and using the two arms on opposite sides, or by the mod-two intersection number. Each thin annulus boundary must meet this segment, one on each side of its zero. Each boundary has constant sign, proving the assertion.

Fix a point $u$ in the bounded complementary domain of $C$ outside $M_D$. The midpoint map from the clock plane, restricted to a sufficiently small collar of $C_0$, takes values in a Jordan collar of $C$ avoiding $u$. It has degree $\pm1$ on the circle direction since it maps $C_0$ homeomorphically to $C$. Choose one thin clock annulus $Q$ there as above. Take it so thin that **no other component** of the clock level in $Q$ has a midpoint image with diameter at least $\operatorname{dist}(u,C)/3$. This uses L265 and compact separation from the finitely many large components. Keep all images at distance greater than $\operatorname{dist}(u,C)/2$ from $u$.

For late polygons the oriented level curves inside $Q$ are closed and have total annular winding $\pm1$, since their union is the oriented boundary of a sublevel region there, apart from exactly one of the two annulus boundaries. Their projections therefore have total winding $\pm1$ about $u$. Uniform approximation of the midpoint map on $Q$ preserves the degree on its circle direction.

## 5. A jump inconsistent with the mean

Take a sufficiently thin annulus $P$ around $C$ in the midpoint plane as above, with $u$ in its inner disk. All polygon level curves projecting into $P$ are inside $Q$ for late polygons. Indeed compactness and the unique preimage on the limiting level ensure this on a fixed neighborhood of $C$. Polygon levels cannot meet $\partial P$ for large $n$.

Conversely every polygon level curve in $Q$ projecting outside $P$ has zero winding about $u$ for all sufficiently large $n$ at fixed $P$. Otherwise take a Hausdorff limit of such curves along a subsequence. It is a connected compact subset of the original level inside $Q$, missing $C_0$ since its projection misses the interior of $P$. Its image must have diameter at least $\operatorname{dist}(u,C)/3$, since the approximating projections wind around $u$ while staying outside the disk of that radius. This contradicts the choice of $Q$.

Consequently the $N_n$ values on the two boundaries of $P$ differ by one in absolute value. Only the projected closed curves in $P$ contribute to the difference, by the boundary winding formula of §3. Each contributes its oriented winding about $u$, and the other pieces miss $P$. By degree stability the same holds for $N$.

Now let these midpoint annuli shrink to $C$. The disks bounded by their two boundaries converge in measure to the same Jordan domain of positive area, since $C$ is null by L265. By (1)–(2) both boundary values tend to the same average of the integrable function $N$. This contradicts the difference of one and proves the claim.

## 6. Choosing a diameter when the opposite arc might have infinite length

In a band of L265 we can choose a generic unique rectangle so that **for each midpoint set whose component at $m_0$ is a singleton, some neighborhood of $m_0$ contains no simple closed component**. The same holds throughout a smaller band up to a null set, with neighborhoods allowed to vary.

Use a band from the last paragraph of L261, where a positive lower angle bound holds for almost every diameter. Choose one unique rectangle with the two adjacent vertices in $K$. Fix small rational clock products about it as in L265. For almost every sufficiently nearby diameter the unique rectangle uses these products, by the lower angle bound and compactness at the chosen one. The two $Z$ patches lie in $G$, so the two $A$ patches must again contain the exceptional vertices.

If $A\cap K$ is not collinear, at every $z\in Z$ two centers give nonparallel directions. The partition in L265 §2 for these centers gives a finite number of Lipschitz graph pieces in a neighborhood of $z$, up to their common endpoints. Indeed the two half-plane estimates have a uniform margin on each piece right up to its end with the corresponding signs. Thus the opposite arc is locally rectifiable. The same holds if $A\cap K$ is on a line $\ell$ and $z\notin\ell$.

In the remaining case both the selected $a$ and $z$ lie on $\ell$. Suppose the component through $(a,z)$ in the clock level is a point. We can take arbitrarily small smooth Jordan disks about it with level-free boundary by the clopen and regular neighborhood construction in §4, filling holes. On the compact arc $Z$ the distance to $a$ is monotone on either side of a maximum by L261 §5. The level has no plateau at $D$ by the circular arc exclusion. Unless the selected point maximizes the distance, on a small vertical interval the level is met just once with a sign change. A small enough disk as above would then have both signs on its boundary, impossible.

Thus $z$ must be the farthest point of $Z\cap\ell$ from $a$. Work with disjoint small patches separated along the line whenever both have points there, for instance with each patch diameter less than one quarter of their mutual distance. The farthest point $z_*$ is then fixed independently of $a$. But
$$
                       \{|a-z_*|:a\in A\cap K\}
$$
is compact nowhere dense. Indeed $A\cap K$ contains no nontrivial line segment since that would contain an open subarc of $\Gamma$, and distance to $z_*$ on the indicated half-line is an isometry. Remove this closed nowhere dense set for each collinear product, at most two in all. Take a smaller open band and then apply the almost everywhere exclusions of §§1–4 and L265. All singleton cases now have locally rectifiable opposite arcs, as required.
