# A86 · Three squares from three acute sectors

Status: Proof draft

Let $p$ be a positive Jordan traversal of period one. Choose three distinct marks on its trace. At each mark suppose the **whole trace** is contained in a closed sector based there of aperture strictly less than $\pi/2$. The sectors can be different. The marks divide the curve into three open arcs in traversal order.

**Claim.** For each choice of one arc there is a square with two consecutive corners on that arc and one on each of the other two. All four vertices occur in positive cyclic order, meaning their counterclockwise order agrees with the traversal. In particular these are **three geometrically distinct squares**. Each of the three prescriptions has signed degree $-1$ in the convention below.

This includes the case of an acute triangular convex hull. The hull may have more vertices and the intervening arcs need no smoothness or monotonicity. The proof uses only disk topology and ordinary degree.

## 1. A prescribed assignment

Start the clock at the first mark of the chosen arc. Use lifted times $a<b<c<a+1$ for the three marks and use the open domain
$$
               a<s<t<b<v<c<w<a+1.
$$
Put $A=p(s), B=p(t), C=p(v), D=p(w)$ and use two complex residuals in order
$$
                   D-A-i(B-A),\qquad C-B-i(B-A).                  \tag{1}
$$
Take the four real coordinates in the usual complex orientations and use the time order $(s,t,v,w)$.

On the closed domain collapse is impossible. Indeed it would require the three closed arcs to share a point, by injectivity of the traversal. Any partial collision at a zero of (1) forces total collapse by [L1](../../../../lemmas/geometry/L01-square-completion.md). A remaining boundary zero would put some square vertex at a mark, impossible because both its perpendicular neighbors would have to lie in the same acute sector there. These exclusions hold throughout any deformation by Jordan traversals preserving the sector condition and marked times.

## 2. A disk containing both traversals

The three marks are noncollinear, since a middle point on a line would see the other two in opposite directions. Their triangle is acute. Enlarge each sector slightly, leaving its apex fixed and keeping the aperture strictly less than $\pi/2$. Intersect the three enlarged closed sectors with a sufficiently large closed disk containing the trace strictly inside. This gives a compact convex disk $K$ with interior. The curve and the boundary of the straight triangle through the marks both lie in $K$ and meet its boundary just at the marks. The three marks occur in the same cyclic order for both positive traversals.

For detail, each of the three arcs between successive marks is a crosscut of $K$. It cuts off a closed disk along the unique arc of $\partial K$ between those endpoints missing the third mark. The other two crosscuts lie on the side of the third mark, by connectedness and disjointness away from endpoints. Thus these three cap disks have disjoint interiors, and together with the closed Jordan interior they fill $K$. The positive traversal along each crosscut runs in the same direction as the corresponding positive outer boundary arc, since the cap lies on its right. The same description holds for the straight triangle.

Map each curved arc to the corresponding straight edge, matching the chosen clock with affine motion on each edge. Leave $\partial K$ fixed. This gives matching boundary homeomorphisms on the central disk and all three caps. Extend separately over these four disks by Jordan–Schoenflies and radial extension, then glue along the common arcs. The resulting homeomorphism of $K$ fixes its boundary pointwise. The Alexander trick, after identifying $K$ with a round disk, gives an isotopy from the identity to this map relative to $\partial K$. Hence the two traversals are joined by a continuous family as required in §1. In particular the degree of (1) is unchanged.

## 3. The straight triangle

Move the chosen side by a direct isometry to $[0,\ell]$ and write the third vertex as $x+ih$, with $0<x<\ell$ and $h>0$. Use increasing fractions of each edge as time variables. At a zero of (1), $AB$ runs to the right along the base. The required horizontal top edge has height equal to its length $r$, so
$$
           r=\ell(1-r/h),\qquad r=\frac{\ell h}{\ell+h}.
$$
This determines a unique square. Both top vertices lie on open edges since $0<r<h$, and their vertical projections lie strictly inside the base since $0<x<\ell$. The derivative of (1) in these four edge fractions is
$$
 \begin{pmatrix}
 -\ell&0&0&-x\\
 \ell&-\ell&0&-h\\
 0&-\ell&x-\ell&0\\
 \ell&-\ell&h&0
 \end{pmatrix}
 \qquad\text{with determinant }-h\ell^2(h+\ell).
$$
The degree is $-1$, as claimed. Since the prescribed arc is the only one containing two corners and the two times there are ordered, the three different prescriptions cannot count the same geometric square. Nonzero degree also gives stability under sufficiently small uniform perturbations of the traversal. The perturbation need not preserve the sectors. Even for continuous maps sufficiently close to $p$, the same domain still excludes boundary zeros and collapse by compactness.

## 4. Right angles allowed

Suppose instead that the three apertures are at most $\pi/2$. The conclusion for **each** assignment persists on the three **closed** arcs, still with distinct vertices in positive cyclic order. If a particular closed assignment has no solution touching any mark, its open degree is still $-1$. In particular the full three-square conclusion holds if no square uses a mark. It suffices that no two points of the curve at equal positive distance from any one mark lie on perpendicular rays from it.

Here is an approximation by the strict case. Write $H$ for the convex hull of the trace. Its three marked points form a nonobtuse triangle and lie on $\partial H$. First apply positive affine maps tending to the identity that make the triangle acute. For a right triangle move just the right vertex a small distance directly away from the midpoint of its opposite side, and take the unique affine map on the three vertices. This makes the dot product there positive and keeps the other two angles acute. For an already acute triangle use the identity.

The transformed sectors still tend to the original ones, although some may temporarily be too wide. At each transformed mark keep a closed angular subinterval containing the rays to the other two transformed marks, of width strictly below $\pi/2$ and converging to the original interval. This is possible because the requisite two rays now span an acute angle. More explicitly, for index $n$ choose the width to be the smaller of the transformed width and $\pi/2-1/n$, increased if necessary to the span of those two rays. Trim the excess from the two ends outside that span.

Intersect the transformed hull with these three narrowed sectors. The resulting convex disks $H_n$ contain the transformed marked triangle, with all three marks on the boundary. They converge to $H$ in Hausdorff distance. Indeed each interior point of $H$ lies strictly in all three original sectors and eventually in every $H_n$, while the transformed hulls give the outer bound.

Map the transformed hull onto $H_n$ by scaling each ray from the transformed triangle centroid in proportion to the boundary radii on that ray. This orientation-preserving homeomorphism fixes the three transformed marks and tends uniformly to the identity on the moving disks. To see uniformity, recenter both bodies at their common centroid of the marked triangle. They contain a fixed disk of radius $b_0>0$ around zero for large $n$. Hausdorff error $e$ between them gives mutual inclusions after dilation by $1+e/b_0$, using convexity. Thus the radial factors tend uniformly to one.

Applying these maps to the traversals gives strictly acute approximations with the same three marked times. On passing to a subsequence, each of the three assignments has a limiting zero on its closed domain. Collapse is still impossible by §1. When a closed assignment misses all boundary zeros, degree stability proves the additional assertion.

Closed assignments can coincide. For example, on the right isosceles triangle with vertices $(0,0),(1,0),(0,1)$, the side-$1/2$ square at the right angle serves for both legs. The hypotenuse gives a different square. If no square uses two marks, at least two distinct squares are guaranteed. This holds in particular when at least two sectors are acute. A square using exactly one mark can supply at most two assignments, since all other vertices belong to unique open arcs and the marked vertex has only two possible arc memberships.

## 5. A common size bound

Let $m$ be the least forward gap between consecutive marks and put
$$
          b=\min_{\operatorname{dist}_{S^1}(s,t)\ge m}|p(s)-p(t)|>0 .
$$
Each of the three squares obtained above has side at least $b/\sqrt2$. Otherwise every pair of its times has circular distance strictly below $m$. Since $m\le1/3$, lift the times about one of them into $(-m,m)$. Their span is less than $2m\le1-m$ and therefore must itself be less than $m$ by the distance between the two extremes. But an arc shorter than $m$ meets at most two of the closed inter-mark arcs.

The [exact checker](../THREE.md) verifies the sector hypothesis and computes a witness for each closed assignment on a simple polygon. It calculates the signed degree whenever the assignment boundary has no zeros.
