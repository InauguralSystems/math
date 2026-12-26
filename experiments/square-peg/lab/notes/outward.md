# A100 · Outward hits above a strict side

Status: Proof draft

Let $\Gamma$ be a positive Jordan traversal, with bounded domain $\Omega$ and period one. A strict side $AB$ has $d=B-A\ne0$ and both $D=A+id$, $C=B+id$ in $\Omega$. Normalize by $z\mapsto(z-A)/d$. The two outward rays at height one are
$$
 R=\{1+\rho+i:\rho>0\},\qquad L=\{-\sigma+i:\sigma>0\}.
$$
Write $\alpha$ for the forward boundary arc $A\to B$, $\beta$ for $B\to A$. A spanning family has forward $AB$ gaps of infimum zero and supremum one.

**Claim for both parity cases.** Suppose there is no inscribed square in any order. There is a strict side component $H$ containing a connected spanning family with equal indices $k_D=k_C=j$, by [A65 §6](common.md). On one fixed arc, throughout $H$, the system asking for a right hit $Y$ followed by a left hit $Z$ has **odd degree**. One can retain these two marks on a connected spanning family. The top chord $YZ$ is parallel to the base at distance $|d|$, and strictly longer.

**Further claim when the side count is odd.** Assume also $S=1$ in [A81](route.md). We may choose $H$ with zero endpoint defects. This component supports a connected spanning family for every continuous prescription
$$
 \frac{\delta(D)}{\delta(D)+\delta(C)}=\lambda_*(A,B)\in(0,1),
 \qquad \delta(Z)=\operatorname{dist}(Z,\Gamma).
$$
This is [A74 §4](bridge.md). One of the following alternatives applies throughout that **same** $H$.

* In the ordinary case, every chord has hits $Y=1+\rho+i$ and $Z=-\sigma+i$ on $\beta$ in the order $B,Y,Z,A$. The degree of these ordered hits is $+1$. Even after requiring the lifted directions in (3) below to agree with the convex trapezoid, the degree is $+1$.
* In the exceptional case, every chord has at least four ordered hits alternating between the rays on $\alpha$, and at least two alternating hits on $\beta$. Each arc has a fixed alternating list of nonzero degree. A fixed endpoint stays in one nonsupport arc $J$ of diameter **strictly greater** than $(\sqrt2-1)\operatorname{diam}\Gamma$. At every chord of $H$ every access from this endpoint to infinity through the exterior meets the segment $[D,C]$.

In either case one may retain the stated hits on a connected spanning family for each prescription. In the exceptional case the two lists can be retained simultaneously. Consecutive opposite hits give a parallel chord at distance $|d|$ from the base, strictly longer than $|d|$. In fact every subarc between successive marked points of either list, including the initial and final subarcs to its endpoints, has endpoint distance strictly greater than $|d|$. This follows immediately from the ray coordinates.

The alternatives are uniform even if one tries to exclude them using different essential loops of base chords. Section 5 treats general endpoint defects. Section 6 gives a limitation on iterating the longer chords.

## 1. Two words and exterior access

Use the free group of the plane punctured at $D=i,C=1+i$. Read $R$ positively upwards and $L$ positively downwards, multiplying in travel order. Close $\alpha$ by the straight segment $BA$ and $\beta$ by $AB$, and call their reduced words $U,V$. Identify the two basepoints along the bottom segment. The cuts give the usual free basis, since the complement of both closed rays is simply connected. For arbitrary continuous arcs one uses a nearby transverse polygonal path with the same endpoints, or just the homotopy class. The words are locally constant on strict chords by uniform continuity and avoidance of both punctures. The connector of [A4](free-group.md) uses a different punctured plane.

At a supported $A$ the open downward vertical ray from $A$ is exterior. Indeed an inward supporting normal $(a,b)$ has $a\ge0,b>0$ by the positions of $B,D$. At a supported $B$ the same argument gives $a\le0,b>0$. Consequently
$$
  A\text{ supported somewhere on }H\ \Longrightarrow\ UV=RL,
  \qquad
  B\text{ supported somewhere on }H\ \Longrightarrow\ VU=RL.       \tag{1}
$$
For instance take the boundary loop based at $A$ out to a large positive circle with access along the downward ray. These based loops agree by the exterior annulus between the Jordan curve and the circle. The access misses the cuts and the circle reads $RL$. The proof at $B$ uses the boundary starting at $B$.

The corresponding identity also follows from **any** exterior access to infinity from that endpoint avoiding $[D,C]$. Truncate the access at a large circle containing the disk, and adjust its final point on the circle to the downward access point. Changing access conjugates the based circle by a loop in the complement of $[D,C]$. Its image in the twice-punctured plane is a power of $RL$, which leaves $RL$ unchanged.

At least one endpoint reaches a support on any connected spanning family. Indeed a boundary point missed by both endpoints is either always or never on the open forward arc, by connectedness. At most one point is always there and at most one is never there, by taking the two gap limits. There are at least three distinct support points.

For the defects $(r,u,p,v)$ of [A65 §1](common.md), the exponent sums in the order $L,R$ are
$$
 \operatorname{ab}U=(v-r,p-u)=(k_D,k_C),\qquad
 \operatorname{ab}V=(1-k_D,1-k_C).                              \tag{2}
$$
These are just the windings about the punctures. A support at $A$ forces $r=u=0$, one at $B$ forces $p=v=0$ by A65 §7.

## 2. Ordered crossings with degree

A block is a maximal nonempty power of a single generator in a reduced word. Given a nonempty reduced word of an arc, request one ordered hit per block, using its ray irrespective of sign. The integer degree is the **product of the signed exponents of its blocks**.

Indeed in the open simplex of ordered arc times use the equations $\Im z_j-1=0$ for $R$ and $1-\Im z_j=0$ for $L$, imposing the corresponding strict horizontal inequalities. There is no boundary zero. The endpoints are at height zero, the punctures are avoided, and adjacent requested rays are disjoint even after closing them. This holds uniformly on compact homotopies in the punctured plane fixing the endpoints. Homotope to a path crossing once transversely for each letter of the reduced word and nowhere else, by joining crossings through the cut complement. There are as many requested hits as blocks, so each choice uses exactly one crossing in each block. Summing the diagonal Jacobian signs proves the formula. For two arcs use the product of the two degrees.

Here is the continuation detail. Over any compact connected set of base chords in $H$ the ordered-hit locus is compact. A component of it projects onto the whole base if the degree is nonzero. Otherwise each component has a clopen neighborhood missing the fiber over some base point, since components of a compact metric space are intersections of clopen neighborhoods. Refine a finite subcover to a disjoint clopen partition. The degree restricted to each piece is locally constant on the base by isolation and homotopy in a small neighborhood of each base chord. More explicitly, isolate the piece on one fiber by a fixed open set of hit times. Compactness keeps the same restriction on nearby fibers and the equations on its boundary free of zeros, so ordinary degree stability applies. Each piece misses a fiber, making all its degrees zero, a contradiction. The proof also works for any extra locally constant selection of the hits.

For the stated depth prescription the locus in $H$ is closed in the open cylinder. A noncollapsed limit has weak targets and cannot have a single contact by the prescription or a double contact by square exclusion. A strict limit remains in $H$. The spanning family of A74 gives compact connected crossings on arbitrarily wide closed gap bands, by taking its closure in the compactified cylinder and restricting to subcrossings. Lift these compact crossings as above. On nested smaller bands take nested compact connected subcrossings, then a diagonal subsequence of Hausdorff limits as the outer bands exhaust $(0,1)$. The union of the nested limits is connected and spanning, with every prescribed condition retained on compact bands. Here the subcrossing fact for a continuum follows by separating the two end fibers by a clopen partition of the band restriction if no component meets both, which would disconnect the original continuum.

## 3. Zero defects

Suppose $r=u=p=v=0$. If $U=1$, (1) gives $V=RL$. This gives the ordinary hits by §2.

Otherwise both exponent sums of $U$ vanish, so each of its two generators must occur in at least two blocks. Both exponent sums of $V$ are one, so it too contains both generators. This gives the two lists in the exceptional case. If both identities of (1) held then $U$ would commute with $RL$. In the free basis $RL,L$ the centralizer of $RL$ consists of its powers, as is seen by stripping initial and final powers of $RL$ from a reduced word. Its only power with both exponent sums zero is the identity. Thus exactly one identity holds. The endpoint for the other identity has no exterior access avoiding $[D,C]$, and in particular never reaches a support.

Call that endpoint $E$ and the other $T$. Connectedness confines $E$ to a single nonsupport arc $J$. Use the equal-depth spanning family. Lift the clock $e$ of $E$ into $J=(a,b)$ and write $t=e+q$ for the other endpoint, with $q$ the forward gap from $E$ to $T$. If this reverses the given side, the complementary gap still spans. This connected set of $t$ values has infimum at most $b$ and supremum at least $a+1$. Thus the closure of the $T$ projection contains every support point, including a diameter pair. At every noncollapsed limit both targets are interior by equal depth and square exclusion. At a diameter pair of $T$ values write $W$ for the corner opposite $E$. As in [A61 §3](supportarc.md),
$$
 W=(1\pm i)T\mp i E,\qquad
 \sqrt2\operatorname{diam}\Gamma\le |\Delta W|+|\Delta E|.
$$
The sign is fixed. If either configuration is noncollapsed then $|\Delta W|<\operatorname{diam}\Gamma$ since one of the two $W$ values is interior. If both collapse then $|\Delta E|=\operatorname{diam}\Gamma$. Either way $\operatorname{diam}J>(\sqrt2-1)\operatorname{diam}\Gamma$.

## 4. Keeping the convex lifts in the ordinary case

For boundary points $P,Q$ use a continuous real lift $b_{PQ}$ of the direction from $P$ to $Q$, with $Q$ on the next positive lap from $P$. Extend to interior $Q$ by lifting in the closed disk punctured at the boundary point $P$, as in [A74 §1](bridge.md). Take all starting times on the lap beginning at $A$ and put $\gamma=b_{AB}$. The additional conditions in normalized coordinates are
$$
 \begin{aligned}
 b_{AY}-\gamma&=\arg Y,&b_{AZ}-\gamma&=\arg Z,\\
 b_{BY}-\gamma&=\arg(Y-1),&b_{BZ}-\gamma&=\arg(Z-1),\\
 b_{YZ}-\gamma&=\pi,\\
 b_{YC}-\gamma=b_{YD}-\gamma&=\pi,&
 b_{ZC}-\gamma=b_{ZD}-\gamma&=2\pi .
 \end{aligned}                                                    \tag{3}
$$
The four arguments on the right lie in $(0,\pi)$. This is a clopen selection on the ordered-hit locus since the differences from the stated values are integral turns. It is independent of the common choice of lift and of the lap by the lift identities of A65 §3.

We give details of an isotopy used to evaluate this restricted degree. At a chord where one endpoint $P$ is supported, put $Q$ for the other endpoint and let $I$ be the closed downward ray from $P$. If $U=1$, the normalized curve can be deformed from the positive rectangle $[-1,2]\times[0,2]$ through Jordan curves fixing $A,B,C,D$ as marked points, with $C,D$ always interior. This assertion concerns a deformation of curves, without any square exclusion along the deformation.

First choose an orientation-preserving plane homeomorphism $F$ carrying the marked rectangle to the marked disk, fixing $I$ pointwise and equal to the identity outside a large circle centered at $P$. On the boundary match $A,B$, then extend inside by Schönflies and move the two interior marks into place by homeomorphisms supported in the interior. To see the exterior extension, cut each outer annulus by the part of $I$ in it and a disjoint second crosscut, matching the two ends on each boundary. For the given curve take the second cut radially out from a point farthest from $P$. On the rectangle take its corresponding point, go radially out from $P$ and bend in the outer empty annulus to the same outer endpoint without crossing $I$. A radial exit along a flat part of the rectangle can instead start in a strictly outward direction. The cuts split each annulus into two Jordan disks, so the remaining extensions follow from Schönflies.

The Alexander isotopy $F_t(z)=P+t(F(P+(z-P)/t)-P)$ from the identity to $F$ fixes $I$. We explain the corrections to fix the marked points throughout. In the open slit plane $X=\mathbb C\setminus I$ the ordered pair $F_t^{-1}(C,D)$ is a loop based at $(C,D)$. It is homotopic relative endpoints to a pair loop inside the open rectangle. Indeed $X$ is a plane, and the fundamental group of ordered distinct pairs in a plane is cyclic, generated by a small turn of one point about the other with an approach path. Such a generator can be taken in the rectangle, as is also seen by winding of the difference vector.

Lift the pair loop to homeomorphisms $g_t$ supported in $X$, starting at the identity, taking $(C,D)$ to $F_t^{-1}(C,D)$ and ending in a map fixing the rectangle boundary pointwise. For clarity, first lift the representative loop inside the rectangle by small supported point motions. Then lift its based homotopy to the desired loop in successive narrow strips of the homotopy parameter, composing with small motions from the old pair to the new pair. The motions can be translations cut off in disjoint small disks, continuous in the old and new positions and the identity for zero displacement. Compactness gives uniform disk radii and sufficiently small steps. This keeps the maps at the two time endpoints unchanged. Thus $F_t g_t$ fixes $C,D,P$ and takes the marked boundary to the required one at the end.

The remaining point $Q$ follows a loop in $X\setminus\{C,D\}$. Sweeping the forward arc $\alpha$ shows this loop is null in the twice-punctured plane, since its initial arc is the straight bottom segment and $U=1$ at the end. This holds whether $Q$ is the initial or final endpoint of $\alpha$. It is null in the punctured slit plane as well, since the same two outward cuts give a free basis there. Lift a based null homotopy as above, starting from the constant loop, to realize the motion of $Q$ by homeomorphisms fixing $I,C,D$ and equal to the identity at both time ends. Postcompose $F_t g_t$ by their inverses. This proves the required deformation.

On the rectangle there is a single transverse ordered pair on $\beta$, with degree $+1$. It satisfies (3), since the inward directions point up on the bottom edge, left at $Y$ and right at $Z$, tracking one positive turn. Along the deformation the ordered hits stay isolated from the boundary of their time domain, and (3) stays clopen by lifting secant angles continuously over the deformation. The restricted degree is therefore $+1$ at this supported chord. The same degree holds throughout $H$ by local constancy. This proves the stronger ordinary assertion, including its continuation by §2.

## 5. Other angle defects

For any strict component containing a connected spanning family, (1) holds on at least one side and (2) always holds. We first compute the degree $N(W)$ for ordered hits of $R$ then $L$ on an arc with word $W$. For a transverse path count all such ordered pairs of letters, multiplying their two crossing signs. They need not be consecutive. This computes the degree for arbitrary paths by the compact homotopy argument of §2. Adjacent inverse letters cancel in this sum. Splitting the pairs at the join gives
$$
 N(UV)=N(U)+N(V)+\exp_R(U)\exp_L(V),
$$
where $\exp$ denotes signed exponent sum. When $k_D=k_C=j$, either identity of (1), using the corresponding order of multiplication, gives
$$
 N(U)+N(V)=1-j(1-j)\equiv1\pmod 2 .                             \tag{4}
$$
The two integers on the left are constant on $H$. Exactly one arc has odd degree.

Under square exclusion, apply this to the family of [A65 §6](common.md). Its construction gives a relatively closed set $K$ of strict chords in the open cylinder and nested compact connected crossings in $K$ spanning successively wider closed bands. Their union lies in one $H$. Use §2 on each crossing for the odd arc and take nested limits as there. On each closed subband all limits are in $K$ and remain in $H$, which is relatively closed in the strict locus. This proves the first claim.

The following word alternatives on a spanning component do not use square exclusion.

* If $k_D=k_C=j$, one fixed arc carries both hits. For $j=0$ the defects all vanish by (2) and the support occurrence, giving the ordinary or exceptional lists. For $j=1$ exchange $U,V$ in the block argument. If $V=1$ then $U=RL$, otherwise $V$ has at least four alternating blocks and $U$ at least two. For every other $j$ each of $U,V$ has at least two alternating blocks.
* With arbitrary indices, unless $(U,V)=(R,L)$ or $(L,R)$, some fixed arc has a right hit followed by a left hit. Here signs of letters do not matter. Indeed if neither word has such a subsequence then $U=L^aR^b$ and $V=L^{1-a}R^{1-b}$. If $UV=RL$, neither $b$ nor $1-a$ can vanish, since either would give $LR$. The reduced product then forces $a=0,b=1$. For $VU=RL$ interchange the two words. To continue the ordered pair when it exists, use the full block list in §2 and retain the appropriate two hits. The degree of the shorter list by itself need not be nonzero.
* In the two split cases one hit on each arc has joint degree $+1$. For $(R,L)$ only $A$ can be supported and the defects are $(0,0,1,0)$. For $(L,R)$ only $B$ can be supported and they are $(-1,0,0,0)$. The other endpoint again has no exterior access avoiding $[D,C]$. These are necessary alternatives from the words, without any assertion of realizability on a square-free curve.

Any nonzero endpoint defect excludes support at that endpoint throughout the component. The strict diameter bound in §3 applies whenever such a component has an equal-depth spanning family under square exclusion. For a general spanning family the same estimate gives the non-strict bound.

## 6. Can the longer chord belong to the same component?

For any opposite hits $Y,Z$, the downward completion of $Y\to Z$ has targets
$$
 (1+\rho,-\rho-\sigma),\qquad(-\sigma,-\rho-\sigma).
$$
If $A$ or $B$ is supported, at least one is strictly outside the supporting half-plane, by the normals in §1. Thus at some base on every connected spanning family this orientation is not even weak. In the ordinary order the opposite orientation $Z\to Y$ has strictly larger forward gap than $AB$.

Here is a terminal bound for **both** orientations under square exclusion. Put $M=\sup_H|B-A|$. For any $0<q<M$ the weak sides of length at least $q$ form a compact set and
$$
 \epsilon_q=\min\big(\delta(C)+\delta(D)\big)>0
$$
on it, since a double contact would be a square. In physical units every such top chord has length
$$
 |Y-Z|=|B-A|+|Y-C|+|Z-D|\ge |B-A|+\epsilon_q .
$$
In particular whenever $|B-A|>\max(q,M-\epsilon_q)$ neither orientation belongs to $H$, for **any** choice of opposite hits. Starting at length at least $q$, a chain of longer chords staying in $H$ has at most $\lfloor(M-q)/\epsilon_q\rfloor$ steps.

The local geometry does permit an upward successor in the same component. In the open trapezoid
$$
 0<y<4,\qquad -y/2<x<1+y/2
$$
use the horizontal sides from $(-t/2,t)$ to $(1+t/2,t)$ for $0\le t\le1$. Both added corners at height $1+2t$ are interior throughout. At $t=0$ the outward pair on $\beta$ is $Y=(3/2,1)$, $Z=(-1/2,1)$ and the chord at $t=1$ is $Z\to Y$. This example only tests strict-component membership and has no square-free hypothesis. Neither the passage to a longer chord nor the terminal estimate supplies a contradiction for an arbitrary Jordan curve.

[Exact ray and lift checker](../OUTWARD.md)
