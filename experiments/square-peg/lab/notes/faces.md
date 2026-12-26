# A85 · Sweeping opposite faces of the hull

Status: Proof draft

Let $\Gamma$ be a Jordan curve, $\Omega$ its bounded domain and $K$ its convex hull. A **gap** is a component $J$ of $\Gamma\setminus\partial K$. Its ends lie on one supporting face $F$ of positive length. Use the entire maximal face even if there are further contacts on it.

**Claim.** Suppose the curve has no square in any order. There are a gap $J$, an extreme point $B$ on the face opposite $F$, a sign $\epsilon\in\{1,-1\}$ and a nondegenerate closed subarc of $\overline J$ on which, as $P$ moves, the points
$$
   U=B+\epsilon i(P-B),\qquad V=P+\epsilon i(P-B)                  \tag{1}
$$
are both in $\Omega$ throughout the **open** subarc. At one end $U\in\Gamma$ and $V\in\Omega$. At the other $V\in\Gamma$ and $U\in\Omega$. Thus two specific images of the same subarc lie inside and have boundary contacts at opposite ends.

Only one fixed $B$ per face needs to be tried. When both opposite faces are segments, one can choose either order of moving across them. Hold the second face at its initial endpoint during the first move, then the first face at its final endpoint during the second move. Read both faces counterclockwise around $K$. The claim holds for **every** such choice made independently for each parallel pair.

There is a geometric obstruction that only uses the hull and the position of each gap. In direct orthonormal coordinates with $B=(0,0)$, $F$ on $y=h>0$ and $b$ the horizontal width of $K$, every open point $P=(x,y)$ of the subarc must satisfy
$$
             0<\epsilon x=|x|,\qquad y+|x|<\min(h,b).             \tag{2}
$$
For example, if for one choice of the orders every gap avoids both open regions (2) at its prescribed opposite point, the curve has a square. Sections 3 and 4 give a depth test and a size bound.

## 1. An ordered loop with only one endpoint moving across a face

Here are details for a general Jordan curve. The common points $S=\Gamma\cap\partial K$ have the same circular order up to reversal on the two curves. Indeed two disjoint arcs in the closed convex disk cannot join alternating boundary pairs. This follows from crosscut separation, moving the interiors of the arcs slightly into the open disk first if needed. For example contract both toward an interior point by the same small factor and join their endpoints to the originals by radial segments in the outer layer. The contracted arcs are disjoint, and the added segments intersect the contracted disk only at their own ends. Applying this to the two nonalternating pairings on any four common points proves preservation of separation, hence of circular order up to reversal. With only three points the order claim is automatic.

All extreme points of $K$ belong to $\Gamma$ by compactness and planar convexity. In particular there are at least three common points. The identity on $S$ extends to a homeomorphism $H:\partial K\to\Gamma$ by matching the complementary open arcs in this order. For instance, in circle coordinates interpolate linearly on each gap of the closed set after cutting at a common point and choosing the orientation. Every open arc of $\partial K\setminus S$ lies in the relative interior of a single face, since each of its points is nonextreme and the relative interiors of maximal flat faces are disjoint open arcs. This proves the assertion about the ends of $J$.

Let a unit normal $n$ turn once counterclockwise. Follow the maximizing and minimizing points of $n\cdot X$ on $K$, then apply $H$ to each. At a flat face pause the angular clock and traverse that whole face in counterclockwise boundary order. In case of two flat faces use the two consecutive moves specified above. Half a revolution later one may use the same physical order with the two endpoint labels interchanged, or choose the other order independently.

For precision, start at a normal with single-point faces. There are at most countably many exceptional angles because flat faces have disjoint open relative interiors. Insert at each exceptional angle a closed time interval of positive length, using any summable lengths, the same for antipodal angles. This amounts to adding the cumulative atomic masses to the angle parameter and filling its jumps. The inverse angular clock is continuous and nondecreasing. Use linear interpolation for each prescribed face move before applying $H$. Continuity at a limiting angle follows by compactness and the support inequalities. At a flat face with normal $n$, write $t=i n$. A maximizing point for $n\cos u+t\sin u$ with $u>0$ small has $t$-coordinate at least that of every point on the face, by comparison of the two scalar products. Every limit therefore equals the final endpoint. For $u<0$ it is the initial endpoint. This argument includes points partway along other face moves. Use $-n$ for the minimizing face.

Before applying $H$ both points go once around $\partial K$. Indeed the direction from any fixed interior point to the maximizer differs by less than a right angle from $n$, and the corresponding statement holds for the minimizer and $-n$. After applying $H$ both clocks have the same degree $+1$ or $-1$. They never coincide since opposite faces are disjoint and $H$ is injective. This gives a loop in the ordered chord cylinder.

## 2. Counting the intervals

For the directed pair $(A,E)$ on this loop put
$$
   D=A+i(E-A),\qquad C=E+i(E-A),\qquad
   f=(\delta(D),\delta(C)),
$$
where signed distance $\delta$ to $\Gamma$ is positive inside. Assume first just that the loop itself has no square. The vector $f$ never vanishes. If $A,E$ still lie on the two opposite supporting lines, a common translation cannot put both of them strictly between those lines. Thus $f$ misses the open positive quadrant there.

Every component of the inverse image of that quadrant is an open interval on which one point $B$ stays fixed and the other runs in a **single** gap. This uses all the support points on each face, including those in its relative interior. At the two ends of such an interval $f$ is on the positive axes. Count a switch from $C$ on the boundary to $D$ on the boundary with weight $+1$, and the reverse with weight $-1$. Give weight zero if the endpoint axes agree. The sum is exactly $\operatorname{wind}f$.

To verify this with arbitrary contacts, the complement of the open quadrant admits the angle branch in $[\pi/2,2\pi]$. On each open interval use the angle in $(0,\pi/2)$ up to a full-turn adjustment. Matching the two endpoint values of the outside branch gives the stated contribution. Only finitely many intervals can switch axes, by uniform continuity and the positive minimum of $|f|$. Nonswitching intervals preserve the outside branch on their ends. Their continuous extensions of that branch also match at accumulation points, since their angular oscillations tend to zero with interval length. This proves the sum formula.

Under the square-free hypothesis the winding is odd by [A60](orders.md) and homotopy of the loop to a constant-gap circle, possibly reversed. In particular some switch occurs. When $(A,E)=(B,P)$, take $\epsilon=1$ and $(D,C)=(U,V)$ in (1). When $(A,E)=(P,B)$, take $\epsilon=-1$ and $(D,C)=(V,U)$. This proves the claim. The same argument shows that the signed sum is independent of all choices of simultaneous face orders.

## 3. How far into the hull the gap must go

On the open interval put $a=\epsilon x$. The two interior corners have coordinates
$$
           U=(-\epsilon y,a),\qquad V=(x-\epsilon y,y+a).
$$
Thus $a>0$, $y+a<h$, and the horizontal distance $|x+\epsilon y|=a+y$ between $P$ and $U$ is strictly below $b$, proving (2).

A further test uses the slope
$$
 m_\epsilon=\inf\{v/(-\epsilon u):(u,v)\in K,\ -\epsilon u>0\}.
$$
If the set is empty this sign is impossible. Otherwise $a>m_\epsilon y$ since $U$ is interior and $y>0$. For the depth of $J$ below its face one obtains
$$
    \max_{(x,y)\in\overline J}(h-y)>
        h-\frac{\min(h,b)}{1+m_\epsilon}.                       \tag{3}
$$
For example, if the transverse width is at most half the supporting width, a gap responsible for a switch must reach strictly beyond the halfway line. The same conclusion holds if $m_\epsilon\ge1$.

One can test even the strict inequalities $U,V\in\operatorname{int}K$ on the actual gap. A passing pair for those inequalities alone need not supply the subarc in (1).

## 4. Size and scope

In any clock of period one let $\eta$ be the lesser of $1/4$ and the minimum circular separation of the two endpoint times throughout the sweep. It is positive by compactness. If a square occurs on the sweep, or if no such square occurs and the signed sum is even, there is a square of side at least
$$
   \frac1{\sqrt2}\min_{\operatorname{dist}_{S^1}(s,t)\ge\eta}
                             |p(s)-p(t)|.                         \tag{4}
$$
The same holds if two square-free sweeps have different signed sums, taking the smaller $\eta$.

Indeed suppose all squares had smaller side. Then their four times would have pairwise circular distances below $\eta$. Lift the other three times within $\eta$ of the first. The extreme lifts differ by less than $2\eta<1-\eta$, hence by less than $\eta$. This clustering below $1/4$ persists on sufficiently close smooth approximations, by compactness. The odd half-gap calculation of [A60 §4](orders.md) applies unchanged. It uses clustering on the approximation, isolation at half a lap and the smooth square counts, without needing any control of the smaller squares on the original curve. Now the homotopy that moves each forward gap linearly to half a lap keeps circular separation at least $\eta$, so it encounters no square. All sweeps have the same clock degree when using the same $H$. Their windings therefore agree and are odd, a contradiction.

The [exact checker](../FACES.md) illustrates why counting switches matters. On its sample polygon two separate gaps on the same face supply one switch each, both positive. The sum is even. The argument still permits an odd sum of switches on all possible sweeps.

## 5. A square between two prescribed face arcs

If changing the order **at one of the two antipodal pauses** changes the signed sum, the conclusion is local. Take the two closed face arcs on $\Gamma$, including their support points. There is a square with one **side** joining these arcs in the indicated directed order. Its side length is at least the distance between these two disjoint compact arcs.

Indeed at the pause one moves across two consecutive edges of the rectangle given by the product of these arcs in the ordered chord cylinder. The other order uses the remaining two edges. The difference of the two windings is, up to sign, the winding of $f$ along the rectangle boundary. If the boundary already gives a square the conclusion holds directly. Otherwise a nonzero difference forces a zero inside the rectangle. This argument does not require the odd-winding theorem.

For example, on the counterclockwise polygon
$$
      (0,0),(1,0),(10,7),(4,3),(1,7),(-10,7)
$$
the horizontal faces correspond to the arcs from vertices 0 to 1 and 2 to 5. Moving the first arc first or second, with that arc in the first clock, gives respective contributions $1,0$. The two arcs have distance $3\sqrt2$. An exact square has first two times $19/61,202/61$ in edge units and squared side $95305/3721$.
