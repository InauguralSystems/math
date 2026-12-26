# A61 · Convex constraints on interior contact degrees

Status: Proof draft

Let $\Gamma$ be a positively traversed Jordan curve with convex hull $K$ and diameter $L$. A nonsupport arc $J$ is a connected component of $\Gamma\setminus\partial K$. We compare the actual interior degrees of [A60](orders.md) with the preferred interior $I$ of [A58](chambers.md). In the unit model $A=0,B=1,C=1+i,D=i$, the vertices $A,B,D$ are on the curve and $C$ is in its bounded open domain. A preferred contact has chronological order $ABD$, the [triangle mark](marked.md), and the preferred lift of $C$ in the distinguished disk $H$.

**Claim.** Suppose the curve has no square in any order. If each nonsupport arc has diameter at most $L/6$, then the signed degrees of the preferred interior alone are
$$
       \big(m_x(I),m_y(I),m_z(I)\big)=(-W,0,W).
$$
Here $W$ is the odd winding of A60 and $m$ uses its integer sign convention. Every other order and lift class of actual interior contacts has zero degree at **every** gap. This remains true if each arc fails all three convex tests of §3, or if at least three points of the curve have supporting wedges of aperture at most $\pi/2$.

In particular preferred interior contacts occur on connected families spanning each of the two adjacent gaps and on every odd-winding loop of either side. These conditions constrain the possible failure of the square conjecture. We have no contradiction yet for the preferred families.

## 1. Detecting an unsupported vertex

Call a vertex *buried* if it lies strictly inside the convex hull of the whole curve. Being buried is equivalent to lying on no support line. We show that on a connected family of actual interior contacts, if each of $A,B,D$ attains a support line somewhere, even at different contacts, the order is positive, the triangle is marked and the contact is in state $I$ of A58.

First track the real arguments about each of the three vertices along its opposite chronological arc. These increments depend continuously on the triangle. In the unit model their phases are fixed. They are therefore constant in any connected family. Their sum is $\pi$. Indeed use a real lift $\beta_{PQ}$ of the direction from $P$ to $Q$ on the simply connected strip of ordered times less than one lap apart. On the circle $\beta_{QP^+}=\beta_{PQ}+\pi$, and this persists under deformation through embeddings since the difference belongs to $\pi+2\pi\mathbb Z$. For a chronological triple $P,Q,R$, the increments are
$$
 \beta_{PR}-\beta_{PQ},\qquad
 \beta_{QP^+}-\beta_{QR},\qquad
 \beta_{RQ^+}-\beta_{RP^+},
$$
where $+$ advances a time by one. Substituting $\beta_{YX^+}=\beta_{XY}+\pi$ gives the sum. A support point forces the corresponding increment into $[-\pi,\pi]$ by the supporting half-plane, so it must be the principal angle. The principal angles for a negative triangle sum to $-\pi$, impossible if all three support occurrences exist. In fact for any negative family a fixed vertex has a nonprincipal angle. Its opposite arc has that vertex strictly inside its hull because the argument there sweeps more than a half-turn.

For a positive triangle there is a helpful additional test. **If all three increments are principal, even one supported vertex implies the A55 mark.** To prove it cycle the triangle to put a supported vertex first, say $P$, and write $w=(Q-P)/(R-P)$. The lifted class over $w$ is accessible from the standard copy by a path avoiding $(-\infty,0]$. Here are details to justify this with no smoothness of the given curve. Use a deformation of closed disk charts from the circle to the given disk as in A58 §1. Keep the disk parameter of $P$ fixed and temporarily move $Q,R$ to two very close distinct interior parameters. Choose those parameters close enough that all along the deformation their shape with $P$ remains in a small punctured neighborhood of $1$. This follows by uniform continuity and the fixed positive separation of their center from $P$. In the starting disk move from the original boundary parameters to these auxiliary ones by a path of two distinct points, interior except at the start. In the final disk reverse this parameter path. By the parameter square this modified path of shapes gives exactly the original lift. Throughout the two end motions the shapes avoid the nonpositive real ray, since interior points lie strictly in the supporting half-plane at $P$, on the circle and on the given curve. At the boundary endpoints the triangles are noncollinear. The middle motion also avoids the cut.

The slit plane with $1$ deleted has cyclic fundamental group detected by winding about $1$. Compare the preceding path with the standard path through the lower half-plane between the same shapes. The winding difference at $1$ is zero. Along the original boundary deformation the increment about $R$ lifts the argument of $1-w$, and at the two ends it has the same principal branch as on the lower half-plane. Thus the paths are homotopic relative endpoints in the slit plane minus $1$. This proves the mark. In particular principal real increments can only hide a nontrivial triple word on a family **missing all supports**.

Finally consider the interior point $C$ on a marked triangle. Its lift in the preferred disk $H$ is $g\widehat C$ for a unique deck word $g$, locally constant at these contacts. Read $g$ by going along the diagonal from $C$ to an identity whole-diagonal hit of the suffix, then joining that point to $C$ through the actual disk interior. This is a comparison loop by lifting to $H$. Since $C$ is strictly inside the global hull, at any support occurrence the cut from that vertex directly away from $C$ as in [A56 §2](fiber.md) misses that loop. Thus $g$ omits that letter. If all three vertices attain supports, all letters are omitted and $g=1$. This is exactly state $I$.

## 2. Prescribing a gap incident to that vertex

Refine the interior contacts by order, the three increments, the lift of the chronological triple and, for marked positive triangles, the word of §1. These data are locally constant on solutions. At the fixed nonreal triangle shape the fiber of the triple cover is discrete. At a marked triangle, disk charts with the three prescribed boundary points vary locally as in A58 §1. Thus the interior lift word likewise varies locally constantly.

Outside the preferred class choose a fixed vertex $E$ forced off **all** supports. A nonprincipal increment specifies such a vertex. If all increments are principal the order is positive and failure of the mark excludes every support by §1. In the remaining case take a letter in the nonempty word. Refine again by the component $J$ containing $E$. This last label is locally constant because the nonsupport set is open in a circle. Only finitely many labels occur on a compact band of gaps, by compactness of the contacts there.

For each refined class the three signed end degrees sum to zero as in A60 §2. If a degree is nonzero, so is one at a different gap. At least one of these two gaps has $E$ as an endpoint. Apply the connected continuation of [A54 §4](suffix.md) at that gap. We obtain one connected family with the second endpoint $T$ and the same $J$ throughout, spanning the full range of gaps between $E,T$. The other two square vertices are in $K$ and one is strictly inside $K$.

Every point of $\Gamma\setminus\overline J$ occurs as $T$. Indeed the density argument in §3 gives a sequence of $T$ values tending to any such point. The corresponding gaps stay in a compact band since $E$ lies in $J$. Compactness gives a contact in the same refined class at the limit, though possibly outside the chosen connected family. If a point has a supporting wedge of aperture at most $\pi/2$, it cannot be such a $T$. The two side directions of the square there are perpendicular, so both must be on supporting lines, if they fit at all. At least one neighbor is $E$ or $C$, both strictly inside $K$. Only the two ends of $\overline J$ can be support points. This proves the asserted obstruction with three wedges.

## 3. A convex constraint

Let $\Gamma$ be a Jordan curve and $K=\operatorname{conv}\Gamma$. Suppose a connected family of squares has two labelled vertices $E,T\in\Gamma$, with the other two points in $K$. The labels may be adjacent throughout, or opposite throughout. Assume the oriented gap of $E,T$ along $\Gamma$ has infimum zero and supremum one.

Suppose $E$ never attains a supporting line of $K$. It therefore stays in one component $J$ of $\Gamma\setminus\partial K$, an open arc with both endpoints in $\partial K$. Set $P=\operatorname{conv}\overline J$. In fact it suffices to use the convex hull of the closure of the $E$-projection together with just **one** of these endpoints. Write $d=\operatorname{diam}P$ and $L=\operatorname{diam}\Gamma$.

**Claim.** If the labelled vertices are adjacent then $d\ge(\sqrt2-1)L$. If they are opposite then
$$
 d\ge \frac{L}{\sqrt{22+8\sqrt3}}>\frac L6 .                     \tag{1}
$$

Here is also a directional test retaining the full shape of $P$. At **every** $T\in K$ there must exist $E\in P$ such that both remaining corners of this type of square belong to $K$, allowing a collapse when $T=E$. In the adjacent case keep the original direction of completion. This condition is stronger than just checking diameters. For polygonal $P,K$ one can check the vertices $T$ of $K$ by linear feasibility in the two coordinates of $E$.

Indeed the actual $E,T$ together visit all but at most two points of $\Gamma$ by the argument in A55 §5. For a point missed by both, membership in the open forward arc is constant. At most one missed point can always belong and at most one can always fail to belong, by the two gap limits. Thus the union of the two projections is dense in $\Gamma$. Add collapsed configurations at every value of $E$. The set of feasible pairs $(T,E)\in K\times P$ is compact and convex because the two other corners are linear expressions and $K,P$ are compact convex sets. Its projection onto $T$ is therefore all of $K$. No continuous selection of $E$ is needed.

When $E,T$ are adjacent, the opposite vertex to $E$ is $(1\pm i)T\mp iE$. Subtract the equations for a diameter pair of $T$ values to obtain $\sqrt2L\le L+d$, as in A59 §5. This estimate does not need $E$ to avoid supports provided $P$ contains its projection.

## 4. Opposite endpoints

Scale to $d=1$. The presence of a support point in $P$ lets us take $K\subset\{y\ge0\}$ and $(x_0,0)\in P$. Thus every $(u,v)\in P$ has $0\le v\le1$. Translate horizontally so that
$$
 m=\max_P(v+u)=\max_P(v-u).
$$
Then
$$
 m\le\frac{1+\sqrt3}{2}.                                         \tag{2}
$$
In fact, let $(u_1,v_1),(u_2,v_2)$ maximize the two expressions respectively. Put $a=(u_1-u_2)/2\in[0,1/2]$. Average the two squared distances from $(x_0,0)$ to see that $a^2+((v_1+v_2)/2)^2\le1$. Hence $m=a+(v_1+v_2)/2\le a+\sqrt{1-a^2}$, increasing on this range.

For any $T=(x,y)\in K$ choose $E=(u,v)\in P$ as above. Both points
$$
 T_\pm=\tfrac12\big(x+u\mp(y-v),\ y+v\pm(x-u)\big)
$$
belong to $K$. The following estimates hold successively at **every** point of $K$, so each may be applied to both new points.

1. Since their heights are nonnegative, $|x-u|\le y+v$ and consequently $|x|\le y+m$.
2. Apply the first bound to $T_+$ and $T_-$. The two appropriate signed horizontal coordinates minus height are $-x-v$ and $x-v$. Thus $|x|\le m+v\le m+1$.
3. Apply the second bound to $T_+,T_-$. Their horizontal separation is $|y-v|$, so $y\le2m+3$. Their individual horizontal bounds give $x+y\le 2(m+1)-u+v$ and $-x+y\le2(m+1)+u+v$. Hence $|x|+y\le3m+2$.

For any two points write $X,Y$ for their absolute coordinate differences. Using step 1 at the lower point and step 3 at the upper point gives $X+Y\le4m+2$. Altogether (2) gives
$$
 X\le3+\sqrt3,\qquad Y\le4+\sqrt3,\qquad X+Y\le4+2\sqrt3.
$$
The maximum of $X^2+Y^2$ on this clipped rectangle in the first quadrant occurs at a vertex. The two corners on the sloping side give $16+8\sqrt3$ and $22+8\sqrt3$, and the axis endpoints give smaller values than the latter. This proves (1). No optimality is claimed.

## 5. Consequences for the signed degrees

The diameter and convex alternatives of the claim follow by Sections 2–4. Under any of the three hypotheses all nonpreferred refined degrees vanish. Sum at a fixed gap, where there are only finitely many classes. We have $M_{x'}=M_{y'}=M_{z'}=0$ and $M_e=m_e(I)$ for $e=x,y,z$. Apply A60 (1) to get the displayed formula and the continuation assertions.

A weaker test is also informative. If every arc fails both adjacent tests, for instance because all have diameter below $(\sqrt2-1)L$, any nonpreferred class contributing nonzero degree must have its forced vertex $E$ at an **acute** angle. A right vertex would have two incident sides. For an acute vertex, the only possible nonzero entries are the diagonal and the side not incident to $E$, with opposite signs. This follows by eliminating the incident side and using the same end sum. In particular a class with all three vertices forced off supports by §1 contributes nothing in this case.

The [exact tool](../SUPPORTARC.md) treats polygonal hulls and gives witnesses or positive linear combinations certifying infeasibility. In the modified example with upper indentation at $(5,6)$, all three tests fail despite a nonsupport arc of diameter at least 6 in a hull of diameter $10\sqrt2$. In the original example the opposite test survives. This relaxation allows collapsed squares and makes no demand that the other two vertices be on the trace or in its Jordan domain.
