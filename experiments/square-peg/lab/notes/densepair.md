# Two rectangles on the original curve in every small diameter interval

Status: Proof draft

## 1. Statement

**If a Jordan curve has no positive square, some $D_0>0$ has the following property. In every nonempty open subinterval of $(0,D_0)$ there is a diameter $D$ of at least two geometrically distinct inscribed rectangles on the curve.**

Here $D$ is full diagonal length. The two rectangles have different four-point sets and the same diameter. Their side ratios may agree. We impose no regularity or length bound on the curve. The conclusion is density, with no assertion of full measure or even positive measure of such diameters.

Equivalently it suffices for a square to find open intervals of diameters arbitrarily close to zero in each of which **every** diameter has at most one rectangle. We prove this by assuming such an interval exists below the threshold of [L259](exactpositive.md). The main issue is that two different areas on polygons can have the same limiting vertices.

## 2. A continuous family with no thin rectangles

Normalize the enclosed area to $\pi$. The trace is null by square exclusion. Use $r=D^2/4$ and the sharp levels $L,U$ of [L257](twoangles.md). Take an open interval $I\subset(0,r_0)$ with at most one geometric rectangle on $\Gamma$ at each $r\in I$. Then $U-L$ is constant on $I$ by L257, and positive by [L256](sharpcompare.md).

By strict decrease and absolute continuity choose a common differentiability point in $I$ with $p=-L'(r)>0$. This angle occurs by L257 and is the only positive angle there. On a neighborhood all negative derivatives of $L$ at differentiability points are above $p/2$. Indeed the two one-sided cluster intervals of L257 contain $p$ and cannot contain any other positive angle, so are singletons. Hence throughout a smaller open interval every scale has a rectangle of opening at least $p/2$, by compactness from the dense differentiability points. Its opening also stays away from $\pi/2$ after shrinking by square exclusion. Uniqueness implies that the opening and unordered set of vertices vary continuously, by the same compactness argument. The derivative of $L$ equals minus this opening almost everywhere, hence everywhere by integration. The derivative of $U$ agrees.

Work on a smaller interval of full diameters, called the band. Label the four vertices continuously in disjoint clock arcs by shrinking about one member of the family. The diagonal assignments are stable. There are **no** genuine rectangles in the band with opening below $p/2$. In particular by [L258](peakreturn.md) on every product of disjoint compact subarcs with all mutual distances in the band, distance takes both its maximum and its minimum on the boundary of the product.

## 3. Arcs with controlled local area

For a subarc $C$ let $n_C$ denote the winding of the arc closed by the straight return as in [L51](depth.md). Call an open arc controlled if on each compact subarc the norms $\|n_C\|_1$ tend uniformly to zero as the diameters of subarcs $C$ tend to zero. Let $G$ be the union of all controlled open arcs. We will need only local control near points of $G$.

A short rectifiable return of length $l$ can be replaced by its chord at a cost $O(l^2)$ in this norm. For a polygonal return, triangulate from the first endpoint, bounding the sum of absolute triangle areas by half the length times the diameter. For a rectifiable return approximate by inscribed polygons and use Fatou off the limiting path and chord, a null set.

An arc monotone in one coordinate in a planar bi-Lipschitz chart is locally controlled. Indeed for a small piece of diameter $d$ in chart coordinates with different endpoint abscissas, extend horizontally at each end outside its range of abscissas, and connect the extensions by two verticals and a horizontal above the whole piece. The resulting loop is simple, with diameter and return length $O(d)$, even with plateaus in the monotone coordinate. If the two abscissas agree the piece is a vertical segment. Pulling back, the simple loop has area $O(d^2)$ and the return has length $O(d)$. This proves control, including in the segment case by rectifiability. In particular all Lipschitz graph patches lie in $G$.

We also use the following observation. Let $F$ be Lipschitz on a plane rectangle. If $Y(t)=F(t,w(t))$ for continuous $w$ on a compact interval, $Y$ takes values in one Jordan subarc of $\Gamma$, and $Y$ is nowhere locally constant, then the interior of the image arc is controlled. Work inside a slightly larger domain for $F$ or extend its coordinates Lipschitzly.

Indeed for two distinct clocks of the image choose a parameter window connecting them, with all intermediate clocks between them, by first and last hits. As the two clocks approach one another these widths tend uniformly to zero. Otherwise a limiting interval of positive length is mapped to one point. On that window close the parameter graph by two verticals and a horizontal just above its maximum. Both the enclosed area and the return length tend to zero. For the image of the closed graph the absolute winding integral is at most a constant times $\operatorname{Lip}(F)^2$ times the enclosed area. To see this approximate the graph by polygonal graphs, and independently approximate $F$ by affine interpolation on a regular right triangular mesh. The Lipschitz bounds increase by at most a fixed factor by the estimates on the two perpendicular edge derivatives. Triangulate the polygonal region compatibly with the mesh. The sum of the image triangle areas bounds the absolute winding integral by cancellation of the interior edges. Pass to the limit by Fatou off the null limiting boundary image, using that the graph path maps into $\Gamma$ and the return is Lipschitz. Retracing within the subarc leaves winding unchanged off the trace by homotopy in that arc. Replacing the return by the chord now proves the observation.

## 4. Distance monotonicity opposite an uncontrolled arc

Take two small disjoint open clock arcs $A,Z$ with all mutual distances in the band. Assume $A\cap G=\varnothing$. We can take the arcs so small that all directions from $Z$ to $A$ lie in a narrow open cone.

For **every** $x\in A$, distance to $x$ is monotone along $Z$ in its clock, with either orientation allowed. Otherwise on a compact subinterval $Z_0$ there is a maximum strictly above both endpoint values or a minimum strictly below both. Suppose first it is a maximum. This persists for centers $a$ in a smaller open interval of $A$ around $x$. Put
$$
                        g(a)=\max_{z\in Z_0}|a-z| .
$$
Along that smaller interval $g$ has no peak above both endpoint values of any compact subinterval. Such a peak would give a product maximum strictly above all boundary values, contrary to §2. Thus on any compact subinterval $g$ is monotone on either side of a minimum, by applying the no-peak inequality to triples with the minimum as one end. In particular it is monotone on some nontrivial subarc. For a minimum use the lower envelope and reverse the inequalities.

On a plane neighborhood of this subarc the map $a\mapsto(g(a),a_2)$ is a bi-Lipschitz coordinate chart, with first axis along the common approximate radial direction. Indeed every individual distance has first derivative along that axis bounded below by a positive constant, and is $1$-Lipschitz. Both inequalities pass to the envelope, giving injectivity and the inverse Lipschitz bound on a small box. Its interior maps to an open set by invariance of domain. The monotone subarc would be controlled by §3, a contradiction.

Two consequences will be used.

1. $Z$ is locally a Lipschitz graph. At $z_0\in Z$ pick two centers $x_1,x_2$ in $A$ with nonparallel directions seen from $z_0$, possible since no open piece of $A$ is straight. For ordered $z,z'$ near $z_0$, monotonicity of the two squared distances gives
$$
        \varepsilon_i\big((z+z')/2-x_i\big)\cdot(z'-z)\ge0
                   \qquad (i=1,2)
$$
for fixed signs $\varepsilon_i$. At the limit the two half-planes bound a cone of opening strictly less than $\pi$. By compactness the unit secants project with a uniform positive lower bound on a bisecting direction on a smaller patch. This is the Lipschitz graph assertion.
2. Suppose $x\in A$ has points of $A$ arbitrarily near it on both sides of the line $xz_0$, and distance to $x$ is nonconstant on $Z$. Choose $x_1,x_2$ close to $x$ on opposite sides. Their monotonicity signs agree by comparing the distances at two fixed points of $Z$ with different readings for $x$. Orient the patch to make both signs positive. The vector $z_0-x$ is strictly inside the positive span of $z_0-x_i$. Consequently for some $c>0$,
$$
                |z'-a|-|z-a|\ \ge\ c|z'-z|                       \tag{2}
$$
for ordered $z,z'$ in a sufficiently small patch about $z_0$ and all planar $a$ near $x$. Indeed the limiting unit secants in the two half-planes have strictly positive dot product with $z_0-x$, and one can divide the squared-distance difference by the sum of the distances. The same holds near $a=(x+z_0)/2$ since the direction is unchanged.

## 5. Classifying the four moving vertices

On a smaller open interval of diameters arrange for each label to be constant or nowhere locally constant. This follows by taking a constant subinterval whenever possible, one label at a time. Similarly since $G$ is open, arrange that each label lies entirely in $G$ or entirely outside. Call the latter labels exceptional. For every nonconstant exceptional label $x(D)$ the image contains an open arc disjoint from $G$. Shrink to keep this label in the interior of such an arc. Indeed the continuous clock image is an interval, and a nowhere locally constant function takes values interior to its range on a dense open subset. Do this for each such label. Work near an interior parameter so that the two arcs of each opposite pair have all mutual distances inside the original band.

Every nonconstant exceptional vertex has opposite vertex in $G$ by §4. Two constant vertices cannot be opposite since their distance would be constant. Thus there are at most two exceptional labels, and if two they are adjacent.

### Both constant or just one constant

Suppose one exceptional vertex $X$ is constant and an adjacent exceptional vertex $Y$ is nowhere locally constant. Write $W$ for the vertex opposite $Y$. By §4 we have a Lipschitz graph patch $W=W(w)$ containing $W(D)$ for all $D$ in some smaller closed interval of positive length. Write $w=w(D)$ continuously. The points $W$ and $Y$ are the two neighbors of $X$, so
$$
            Y=X\ \pm\ i(W-X)\frac{\sqrt{D^2-|W-X|^2}}{|W-X|}.
$$
The sign is constant by continuity, and the denominator and radicand stay positive on a small parameter rectangle around any interior member. Thus $Y$ is a Lipschitz image of the graph of $w(D)$ there. By §3 this gives a controlled subarc, a contradiction. This argument imposes no regularity near the constant vertex.

If both exceptional vertices are constant, their two opposite vertices move along parallel straight lines perpendicular to the fixed side. They trace nontrivial segments as the remaining side length is strictly increasing in $D$. At interior parameters the straight segments give (2) for each diagonal since the radial direction has a nonzero component along those lines.

### Both moving

For a nonconstant exceptional vertex $x(D)$ with opposite vertex $z(D)$ we can arrange the hypotheses of §4 item 2 at a dense set of parameters simultaneously for both moving exceptional labels. Work with fixed arcs $A,Z$ as there. At most one center $x$ can have constant distance along all of $Z$, since two distinct circles cannot share an arc. The preimage of such a center is closed with empty interior.

The parameters where $A$ locally stays on one closed side of the line $x(D)z(D)$ form a countable union of closed sets, specifying a side and a closed clock radius $1/k$ about the moving point. Use a smaller parameter interval with the label clocks in a compact subarc of $A$ and take $k$ large enough to stay in $A$. Closure follows by continuity in the center clock and in the unit direction $e(D)$ of the line.

If one of these sets contained an interval, shrink it so that the $x$ clocks span less than $1/k$ and all $e(D)$ are within $\epsilon<1$ of a fixed unit vector $e$. Every chord $v$ between two image points then satisfies
$$
                            |\det(e,v)|\le\epsilon|v|.
$$
Indeed the specified one-sided inequalities at its two ends bound the determinant from opposite sides. The projection along $e$ is injective on this image arc with Lipschitz inverse, contradicting its disjointness from $G$. Thus Baire's theorem gives the simultaneous choice. At the selected diameter (2) holds on each of the two opposite patches, for centers near the exceptional vertex and near its diagonal midpoint.

## 6. Short bridges at the chosen diameter

Fix a diameter $D$ in the remaining interval as in §5 if there are two exceptional labels, and arbitrarily otherwise. Fix disjoint closed clock intervals shorter than half a lap about the four vertices. Make them small enough that all adjacent distances stay strictly below $D$ even after the small edits below, fixing the diagonal assignments. We construct modified Jordan curves $\Gamma_j$ tending to $\Gamma$ as traversals. At each exceptional label replace a shrinking clock interval by a rectifiable bridge of length tending to zero. We require every exact diameter-$D$ rectangle on $\Gamma_j$ in the four specified intervals to use the interior of every new bridge.

With no exceptional labels take $\Gamma_j=\Gamma$. With just one take a shrinking disk about its vertex. Stop at the first hit of the closed disk from each outer end of the local arc, and replace the part between the hits by the straight chord. Simplicity follows since the retained pieces miss the open disk, and the removed clocks shrink by injectivity. Any solution missing the open bridge would already be the unique rectangle on $\Gamma$, whose exceptional vertex was removed. Use the straight chord so that the original vertex is absent from the retained pieces. Even if it is on the chord, it lies in its interior.

With two exceptional labels use the midpoint construction of [L254 §§3–4](midpointpair.md). Here is the required modification for Lipschitz patches. Write $x,z$ for an exceptional vertex and its opposite, $m=(x+z)/2$. By (2) the equation $|z(a)-a|=D$ determines a unique point on the opposite patch near $z$ for all planar $a$ close to $x$. Existence follows by strict bracketing at two endpoints and continuity. The solution is Lipschitz by (2) and the triangle inequality. The midpoint map $a\mapsto (a+z(a))/2$ has a Lipschitz local inverse. Solve $|z'-m'|=D/2$ near $z$ for $m'$ near $m$, using (2) again, then take $a=2m'-z'$. Both inverse identities follow by local uniqueness.

Map the two exceptional arcs separately into the plane of midpoints. Shrink the closed clock intervals so the recovered opposite points lie inside their respective intervals. The two image arcs meet only at $m$, since every other meeting would give a second rectangle. In each image replace the part between the two first hits of a tiny closed disk around $m$ by its chord as above, then pull back by the corresponding inverse map. These bridges have length bounded by a fixed multiple of the disk radius. The two physical edits are disjoint and preserve simplicity for small disks by compact separation from the rest of the trace. The pieces retained in the midpoint plane are outside the disk except for their first hits. An intersection on or outside its boundary would be an old intersection there. Thus every new intersection uses both open bridges, as required. All these modifications preserve nullity of the trace.

## 7. The contradiction on polygons

At fixed $j$ the solution set on the four closed intervals is compact. In each bridge take a compact subinterval of its interior whose relative interior contains the corresponding projection of the solution set. All sufficiently close polygonal approximations to $\Gamma_j$ as traversals still have every such solution inside the designated subintervals, by compactness at this fixed $D$. If there is no solution the absence persists in the four closed intervals.

Use the contour approximations of [L51 §§2–3](depth.md) and then sufficiently fine polygonal interpolation as in L212 §2. At fixed $j$ choose the approximation close enough for the preceding condition and with error below $1/j$. We may also require the following two controls simultaneously.

* At each unmodified label in $G$ the traces $\Gamma_j$ agree with the original controlled patch on a smaller neighborhood common to all late $j$. The polygons approximate that patch. For clocks there tending together the polygonal primitive increments tend to zero.
* Between any two clocks in the designated compact subinterval of one bridge the primitive increment tends uniformly to zero as $j\to\infty$.

Indeed L51 (2) compares the absolute error of the two chord-closed winding functions in $L^1$ to a bound tending to zero for each fixed modified trace. The corresponding endpoint clocks differ from the polygon clocks by errors that can be made below $1/j$, and small enough to keep the corresponding arc within the unchanged patch or bridge interior, respectively. The errors from winding comparison and subsequent polygonal interpolation of the fixed piecewise circular contour can likewise be taken below $1/j$. On the original patch apply §3. On a bridge every subarc has absolute winding integral bounded by half the squared bridge length. Finally the open primitive differs from signed chord-closed area by the half determinant of the endpoints, which tends to zero when the endpoints coalesce in a common compact set.

On this sequence of polygons take both selections from L259 at exact physical diameter $D$, rescaling as explained there. Their angles tend to the genuine opening, so both four-point sets tend to the unique original rectangle. Both eventually lie in the four prescribed intervals. Match corresponding vertices. The clockwise acute convention picks the same input diagonal in the limit because the angle stays away from zero and $\pi/2$. The preceding controls show that the difference of their alternating primitives tends to zero modulo the period. Area normalization tends to the identity and their angular corrections approach one another. This contradicts the strictly separated limits in (1) of L259.

The contradiction rules out the interval in §2. It does not require the two selections on a preassigned polygon sequence to have different limits.
