# L12 · When has the chord actually returned?

**Research note · 25 December 2026**

Follow the forward boundary arc and return by a bent line. The winding of this loop about a missed interior point stays fixed through strict motion, single contacts and double contacts. Bending just one test segment excludes the capped spiral, even after a matched uniform perturbation of up to 0.01. A polygon shows how a single interior observer can record a full turn, apparent closure, equal length at the join and as many alternating 45° returns as desired, all without a traversal. Two simultaneous readings give an exact way to recognize a traversal. The argument does not exclude one on an arbitrary Jordan curve.

## 1. A connector that works at every stage

Let $\gamma:\mathbb R/\mathbb Z\to\mathbb C$ trace a Jordan curve $\Gamma$ counterclockwise, with interior $\Omega$. Write
$$
P=\gamma(t),\quad Q=\gamma(t+g),\quad d=Q-P,\quad R=P+id,\quad S=Q+id .
$$
We use $0<g<1$. The square has order $P,Q,S,R$. A weak chord has $R,S\in\overline\Omega$. A strict chord has both in $\Omega$. A double contact has both on $\Gamma$. Nothing requires the segments of the square to stay inside. A traversal is a continuous family of noncollapsed chords parametrized by an open interval, with forward gap tending to 0 at one end and 1 at the other. Backtracking and drifting endpoint locations are allowed.

In the [proof of Theorem 1, p. 6, of Cole Hugelmeyer's paper](https://arxiv.org/pdf/2301.01340#page=6), a square-free Jordan curve yields a strict traversal before the outward perturbation. This is the direction used here. A square elsewhere on a curve would not establish double contact on a specified family.

**Connector lemma.** Fix any continuous path $K:[0,1]\to\mathbb C$ from 0 to 1. On a connected family approaching both gap ends, the paths $P+dK$ jointly cover $\Omega$. In fact one can assign a continuously varying path between $P$ and $Q$ to each chord, provided its diameter tends uniformly to zero at both ends on that family. No eligibility hypothesis is needed in this lemma.

**Proof.** If the connectors all miss $z\in\Omega$, follow the forward boundary arc $P\to Q$ and the reversed connector. Its winding about $z$ is a continuous integer, hence constant. At gap zero the whole loop has diameter tending to zero and contains a boundary point at distance at least $\operatorname{dist}(z,\Gamma)>0$ from $z$. Its winding is eventually 0. At gap one subtract it from the full boundary. The complementary arc plus connector now shrinks, so the original winding is eventually 1. This is a contradiction. For fixed $K$ the connector diameter is $|d|\operatorname{diam}K$. The argument also works with a continuously varying observer staying in a compact subset of $\Omega$. $\square$

This supplies a single integer during strict motion and contacts whenever an observer can avoid the connectors. Its parity is enough to distinguish the ends. One can also apply the fixed-path version to a compact connected set including collapsed points, by extending the winding to those points by 0 and 1. The extension is continuous by the same estimates.

For the earlier 45° construction, choose $C=R$ or $S$ and use $T_C(X)=C+\lambda(X-C)$, where $\lambda=1+i$ for $R$ and $\lambda=(1+i)/2$ for $S$. Then $T_C(P)=Q$. For any continuous choice of a shrinking path $B:Q\to C$, the path $B$ followed by the reverse of $T_C^{-1}B$ joins $Q$ to $P$. Some $B$ must therefore meet $z$ or $T_C(z)$. A boundary arc at a contact cannot hit the interior point $z$. A strict interval can supply either hit. Using a fixed bent path avoids having to splice arc choices at switches.

### What the observer measures

In the square's frame let
$$
w_z=\frac{z-P}{Q-P},\qquad L(w)=\frac{w-1}{w},\qquad L(w_z)=\frac{z-Q}{z-P}.
$$
The moving point $w_z$ avoids 0 and 1 and tends to $\infty$ at both collapsed ends. A genuine traversal thus gives a loop on the Riemann sphere. Its $L$-image has winding $+1$ about zero. Indeed the change $\Delta_z$ of boundary argument about $z$ along the forward arc is a continuous lift of the phase of $L$. A continuous argument of $\gamma(t)-z$ on the real line is $2\pi t+h(t)$ with $h$ continuous and periodic. Thus $\Delta_z=2\pi g+h(t+g)-h(t)$ tends uniformly to 0 and $2\pi$.

Equivalently, every fixed path from 0 to 1 must meet this observer track. For any closed track of nonzero $L$-winding this intersection follows because a path missing the track would contract the ratio loop to a constant. Explicitly, deform $(w-1)/w$ to $(w-0)/w=1$ by replacing 1 with the moving point of the missed path, with value 1 at infinity. Section 3 shows why meeting every such path at one observer is insufficient.

## 2. A bent path excludes the full capped spiral

Take $b=5/2$, $c=11(1+i)/20$, $U(s)=e^{-(1+ib)s}$. Follow $U$ from the tip at $s=\infty$ to $s=0$, the cap $a(u)=1+u(c-1)$ from $u=0$ to 1, then $cU$ back to the tip. Use these fixed coordinates. The observer and the path are
$$
\boxed{z=0.77-0.05i,\qquad K=[0,i/2]\cup[i/2,1].}
$$
In physical coordinates this is $P\to M\to Q$ with $M=(P+R)/2$.

**Claim, with finite arithmetic certificate.** For every Jordan parametrization within matched uniform distance $1/100$ of this spiral, $z$ is interior and every weak chord's bent path misses $z$. The distance is greater than $0.00081$. Consequently there is no weak traversal or compact weak crossing. This improves the previously checked perturbation radius $1/200$ for this example. It is a sufficient bound, with no optimality claim.

**Why the straight path fails.** Untwist by the plane homeomorphism $x\mapsto x\exp(-ib\log|x|)$, fixing 0. It preserves radius and orientation. The two arms become rays with angles 0 and $\phi=\pi/4-b\log |c|\in(0,\pi/2)$. On the cap the untwisted phase $T=\arg x-b\log|x|$ increases strictly since
$$
|a|^2 T'=\Im c-b(\Re(c-1)+u|c-1|^2)\ge0.4125.
$$
This gives a Jordan domain with one outer radius at each intermediate phase. The cap stays at radius greater than $0.77$. The observer angle is between 0 and $T(a(1/2))$ and $|z|<|a(1/2)|$. The radius decreases up to $u=1/2$, proving interior membership.

The chords $U(s)\to cU(s)$ have extra corners $(0.45-0.45i)U(s)$ and $0.1iU(s)$, strictly inside by the phase and radius tests. Points on their bases are $a(u)U(s)$. Multiplication by $U(s)$ keeps phase fixed and decreases radius through every smaller value. These bases alone cover the entire interior. Their gaps start at the positive cap fraction, then approach one. They supply only one end. The bent path detects the missing connection.

### How the continuous check works

The script L12_joint.py covers all nine ordered pairs of boundary pieces, including the tip and all endpoints. Each spiral arm uses $r=e^{-s}\in[0,1]$. Its map is $r\exp(ib\log r)$ or $c$ times that map, extended at 0. The speed bounds for the outgoing arm, cap and returning arm are $2.693,0.711,2.095$ respectively. The bounds extend over the tip by continuity. A closed subinterval is enclosed in a disk centered at a rounded midpoint evaluation, of radius at least the speed bound times half the parameter width plus the evaluation error.

For disks for $P,Q$ with centers $p,q$ and radii $f,h$, each box must pass one of the following checks.

1. **The bent path misses.** At the centers compute exact squared distances to the two segments, allowing for rounding at $z$ and the bend. A bound for the change of the path from the centers is $\max(h,1.119 f+0.5h)$, since $|1-i/2|<1.119$. Accept if the distance after this allowance is greater than $0.017$. An additional endpoint perturbation of $\epsilon=0.01$ moves the path by at most $1.619\epsilon$. This leaves more than $0.00081$.
2. **A corner is exterior.** Take the completed corner at the disk centers. Certify exterior membership on the original curve by an excluded phase, radius above one or $11x+9y>11$. The support inequality holds with equality on the cap. On the two arms the functional is $e^{-s}(11\cos(bs)-9\sin(bs))$ and $e^{-s}(11\cos(bs)+1.1\sin(bs))$. For $s\le0.30$ use $\cos(bs)\le1$, $0\le\sin(bs)\le bs$ and $1+s\le e^s$. Thereafter $0.75\sqrt{202}<11$ suffices. Independently bound the corner's distance from every boundary piece by recursive disk exclusion. Demand distance greater than $1.415 f+h+3.415\epsilon$ for $R$, or $f+1.415h+3.415\epsilon$ for $S$. These bounds pay for the uncertainty, the corner's motion and the boundary's motion. Deform both linearly to the perturbed geometry. They never meet, so the winding stays zero. Similarly, a direct disk exclusion at $z$ preserves its interior winding.

Unresolved boxes split. A depth cap in the distance routine can only decline a certificate. An unresolved chord box at the final depth aborts the run. The logarithm, sine and cosine enclosures use outward rounding at scale $2^{-72}$ and series remainder bounds in the code. The parameters were selected by numerical exploration before verification.

| Check | Count |
|---|---:|
| Parameter boxes including parents | 1,549 |
| Terminal boxes certified by a miss | 462 |
| Terminal boxes certified by an exterior corner | 317 |
| Unresolved terminal boxes | 0 |

A box count measures computational work. The disk estimates supply coverage between evaluations. Uniform perturbation here means a bound at corresponding parameter values. A Hausdorff estimate by itself is a different hypothesis.

## 3. An apparent full turn with arbitrarily many exact returns

Fix $z=0$ and a second point $y=i$. Start and finish at
$$
(P_0,Q_0)=(-8-i,-1/4+2i),\qquad (P_1,Q_1)=(-8+i,1/4+2i).
$$
For these two distinct chords $Q=-iP/4$. Both give
$$
w_z=(16-4i)/17,\quad L(w_z)=-i/4,\quad |Q-P|^2=1105/16.
$$
The second reading distinguishes them because
$$
|w_y(1)-w_y(0)|=\left|\frac{1}{Q_1-P_1}-\frac{1}{Q_0-P_0}\right|=\frac{8}{65\sqrt{17}}>0 .
$$

The path of $Q$ goes around a chamber containing 0. Close $Q$ by a horizontal segment and $P$ by a vertical one. The closed $Q$ path winds once about 0 and $P$ stays on the line $x=-8$. On the two closing segments $Q=-iP/4$ under corresponding affine parametrizations. Their contributions to the angle of $Q/P$ cancel. Thus the observer records an exact loop of degree one. Every normalized connector hits that observer somewhere on this family, even when the join also has to match the side length.

### Polygon and track, for any finite number of pairs

For $N\ge0$ put $\delta=1/(4(N+1))$, $v_j=4j\delta$ for $1\le j\le N$. Use linear interpolation between consecutive knots throughout. Write $P=(-8,f)$ and $Q=(x,u)$. Start with the following $(f,x,u)$ triples
$$
(-1,-1/4,2),\ (1,-2,2),\ (1,-2,-2),\ (1,2,-2),\ (1,2-\delta,-1).
$$
On the right wall write $x=2-h$ and $f=1+t$. Add these triples in the order **$(u,t,h)$** for each $v=v_j$.

| Pair | First | Strict midpoint | Second |
|---|---|---|---|
| Odd $j$, return of $R$ | $(v,0,0)$ | $(v+\delta/2,\delta/2,\delta)$ | $(v+\delta,\delta,\delta)$ |
| Even $j$, return of $S$ | $(v-\delta,-2\delta,-\delta)$ | $(v-\delta/2,-\delta,0)$ | $(v,0,0)$ |

Between successive pairs add $(v+2\delta,0,\delta)$ in the same coordinates. Finish with $(f,x,u)=(1,2-\delta,3/2),(1,2,2),(1,1/4,2)$.

Trace the polygon through
$$
(-8,-2),(-6,-2),(-6,3),(-1/4,3),
$$
then the entire $Q$ track, then $(1/4,3),(6,3),(6,13)$. Follow the roof leftward to $(-13,13)$, descend to $(-13,3)$, continue to $(-8,3)$ and close. In the roof insert a triangular notch at each of the following tips $(a,b)$, in descending order of $a$.
$$
(-7-v_j,11)\ \text{for odd }j,\qquad (3-v_j,10+v_j)\ \text{for even }j .
$$
A notch runs through $(a+\delta,13),(a,b),(a-\delta,13)$. The intervals are disjoint. The left leg, the right chamber with its monotone right wall, the narrow neck and the roof occupy disjoint regions except for shared joins. This is a simple counterclockwise polygon. Its chamber contains both observers.

**Verification over the full path.** The upper body starts at height 3. The added corners are
$$
R=(-8+f-u,8+x+f),\qquad S=(x-u+f,8+x+u).
$$
The knots and convexity give $-13<R_x<-4$, $3<R_y\le11$, $-5\le S_x<6$, $3<S_y\le12$ and $S_x+S_y\le13$. Thus $R$ can touch only a left tip and $S$ only a right tip. Indeed on a right notch the roof lies strictly above $x+y=13$ except at its tip. On the modified wall the two relevant inequalities reduce to $t\le h$ and $t\le2h$. The strict intermediate knots prevent any interval of unintended contact. At the original right corners with equality in the inequalities, the horizontal coordinates miss all tips. On the two unmodified horizontal stretches equality is possible only at the right corners.

For an odd pair $\Delta P=i\delta$ and $\Delta Q=(-1+i)\delta=(1+i)\Delta P$. For an even pair $\Delta P=2i\delta$ and $\Delta Q=(1+i)\delta$, so $\Delta P=(1-i)\Delta Q$. The appropriate tip is visited exactly twice. All other stages are strict. There are $2N$ single-contact times and no double contact on this path. Taking $N=0$ gives an entirely strict version. These visits are genuine returns along this path. They need not be unavoidable on every other path between its endpoints.

**Adding apparent collapse.** From the starting configuration hold $Q=Q_0$ and move $P$ via $(-8,-2),(-6,-2),(-6,3)$. Raise $Q$ to $(-1/4,3)$ and slide $P$ along the bottom edge toward $Q$. Throughout the first movements the two extra corners have heights between $3.75$ and $9.75$ and horizontal coordinates strictly between $-13$ and 6. On the last slide they stay above 3 and below 9 until collapse. The true gap tends to zero.

In the one-observer image, reverse this tail from infinity, go around the chamber, identify the two equal readings, then reuse the tail out to infinity. This is continuous in the recorded image, even with the length recorded. It has degree one and visits infinity only at the ends. It cannot be read as a continuous ordered-chord traversal. Both physical tails go to gap zero and the putative join changes the actual chord. The older corner windings also agree there by continuity on this family.

There is no weak traversal elsewhere on this polygon either. For clarity, close the forward boundary arc by $Q\to P$ and let $k_R,k_S$ be its winding numbers just inside the domain at the corresponding corners. These are locally constant through contacts as proved in Section 5 below. On each sufficiently short polygonal subarc a rotation makes the boundary a graph with the interior above it. At gap zero an upward ray from either inward-displaced corner misses the short graph and the base, giving $(0,0)$. At gap one this would force both complementary windings to be 1. The closed convex hull of the short complementary graph would contain both corners. Its horizontal extremes occur uniquely at the base endpoints, and $S-R=Q-P$ spans the full width. This forces the corners to be the endpoints, impossible. The argument uses a subsequence at each end and allows different graph charts.

**Scope.** This defeats the sufficiency of a fixed observer's entire collection of path tests, including a turn through apparent collapse. It does not show that every observer on this polygon is fooled. Nor does it produce one continuous family with the required physical ends.

## 4. How to recognize a genuine traversal on any Jordan curve

Keep two distinct fixed interior points $z,y$ and record **simultaneous** readings $W=(w_z,w_y)$. For a specified set $E$ of noncollapsed chords form $D_E=W(E)\cup\{*\}$ inside the product of two Riemann spheres, where $*=(\infty,\infty)$. Each ordered chord is recovered continuously away from $*$ by
$$
d=\frac{y-z}{w_y-w_z},\qquad P=z-dw_z,\qquad Q=P+d .
$$
The curve's inverse parametrization gives the gap. Also $W\to *$ exactly when $|d|\to0$, equivalently $\min(g,1-g)\to0$, by compactness and injectivity. Thus all finite readings keep the full ordered chord, while the one added point identifies the two kinds of collapse.

**Exact path criterion.** A traversal in $E$ exists if and only if $D_E$ contains a continuous closed path on which $L(w_z)$ has nonzero degree. Set $L(\infty)=1$. Take $E$ to be the weak set with double contacts deleted to test precisely the question of a double-free traversal. One may also take just strict chords or just single contacts.

**Proof.** A traversal supplies a loop of degree one by Section 1. Conversely a loop avoiding $*$ has a continuous argument $\Delta_z$ on its image, so its degree is zero. Start a nonzero-degree loop at $*$ and lift the phase continuously along the time interval. At every visit to $*$ the lift is an integer multiple of $2\pi$. Some complementary open time interval must have different multiples at its two ends. Otherwise extend the integer on the closed visit set constantly over each complementary interval. This gives a continuous integer on the full interval, contradicting nonzero degree. On the chosen excursion the ordered chord is continuous. Near either end it remains on one side of $g=1/2$ and tends to a single gap end. Its lifted phase differs from $\Delta_z$ by a constant multiple of $2\pi$ there and throughout the excursion. The distinct endpoint values therefore force different gap ends. Reverse the excursion if necessary. $\square$

This criterion avoids any assumption that the loop is simple, visits collapse only finitely often or has limits of its base locations. Separate plots for $z$ and $y$ lose the simultaneity used in the inverse formula. The theorem gives no minimality claim for the amount of extra data.

### A version that recognizes connected sets

For the compact weak set $K$ in the **closed** cylinder include the two whole end circles and take $E$ to be its noncollapsed part. Extend $W$ by $*$ at both ends. Then there is no connected weak crossing if and only if $L(w_z)$ admits a single continuous real argument on $D_E$.

If the ends lie in different components, separate them by a continuous bit $B$ on $K$ taking 0 and 1 respectively. Such a bit exists because components of a compact metric space are intersections of clopen neighborhoods. Directly, the sets reachable from a point by chains of jumps shorter than $1/n$ are clopen. Their nested intersection is connected, since a separation into two compact pieces would eventually confine the chains to two separated neighborhoods. Now $\Delta_z-2\pi B$ vanishes at both ends and descends to $D_E$ by the continuous compact-to-Hausdorff quotient. Conversely any argument on $D_E$ pulls back to equal values at both ends. Its difference from $\Delta_z$, divided by $2\pi$, is a continuous integer separating them.

Equivalently there is a resolution $\eta>0$ such that every finite cyclic chain of readings in $D_E$ with successive distances below $\eta$ has zero summed principal phase increments. Use any compatible metric on the compact product. A continuous argument gives this by uniform continuity. Conversely take $\eta$ small enough that local increments have magnitude below $\pi/2$. Within each chain class fix a starting phase and sum increments to reach any point. Zero sums give path independence and short final jumps give continuity. This is a condition on **all** chains, so a finite point cloud alone cannot establish it. The compact statement does not automatically carry over after deleting double contacts. Failure of a global argument alone need not provide the continuous loop required above.

## 5. A further winding number using both moving corners

There is a cheaper partial test than retaining the whole chord. For a noncollapsed weak chord close the forward arc by $Q\to P$. Use the winding numbers $k_R,k_S$ of that loop at the two added corners, evaluated just inside $\Omega$ when necessary. Join $R$ to $S$ by any path $\alpha$ whose open part lies in $\Omega$ and close it by the segment $S\to R$. Let $j_P,j_Q$ be this second loop's windings about the base endpoints.

**These four integers are well defined and locally constant.** The base misses both added corners by a whole side length. In a disk chart for the Jordan domain, a small relatively open neighborhood of a boundary corner has connected interior part avoiding the base. Winding agrees on that interior part and a common nearby observer works for nearby chords. This handles the $k$ values. For the $j$ values use a homeomorphism of the closed disk onto $\overline\Omega$ supplied by the Jordan–Schönflies theorem. The image of a disk chord gives a continuous choice of $\alpha$. Interpolation in the disk homotopes any two choices relative to the endpoints while keeping their open parts interior. The completed loop misses $P,Q$ even at a double contact.

**Relation and restriction.** Define
$$
F=k_S+j_P=k_R+j_Q.
$$
To see equality, first use strict corners and write $A_P,A_Q$ for the changes of argument along $\alpha$ about $P,Q$. The difference $\Delta_S-\Delta_R=A_Q-A_P$ follows by lifting the angle of the difference between a point on the forward boundary arc and a point on $\alpha$ on their product rectangle. The closing base turns through $-\pi/4$ about either upper corner. The closing top turns through $+\pi/4$ about either base endpoint. Thus $k_S-k_R=j_Q-j_P$. At contacts truncate the interior path just short of its endpoints and take a limit. The base turns converge to the same angles, the inside windings stabilize, and the argument about $P,Q$ extends continuously to both ends.

On any connected family approaching both gap ends,
$$
\boxed{F\in\{k_R,k_S\}.}
$$
Choose three distinct boundary points on supporting lines of the convex hull. The two endpoints of a diameter and a point maximizing nonzero transverse distance suffice. If all three were missed by both base endpoints, the number in the open forward arc would be locally constant. Near gap zero it is at most one and near gap one at least two. Thus $P$ or $Q$ attains a support point. At that point the entire loop $\alpha$ plus $S\to R$ lies in a closed half-plane through the point and avoids it, giving zero winding there. This proves the restriction. In particular if $k_R=k_S$, both $j$ values must vanish. If the $k$ values differ, at least one of the base endpoints must avoid every support point.

**Independence test.** Close the polygon with vertices
$$
(-2,0),(20,0),(20,2),(2,2),(2,24),(-4,24),(-4,-4),(28,-4),
(28,24),(16,24),(16,16),(24,16),(24,-2),(-2,-2).
$$
For the horizontal bases $0\to20$ and $8\to9$ on the real axis both old pairs are $(0,0)$, since their boundary arcs retrace their closing segments. Both completions are strict. For the first base use the interior path from $(0,20)$ through $(-3,20),(-3,-3),(26,-3),(26,20)$ to $(20,20)$. Its closure winds once about each base endpoint. For the second, the straight top is interior and gives zero. Thus $F=1$ rules out the first chord in any crossing whereas $F=0$ leaves the second undecided. The script checks these paths and the polygon with exact arithmetic.

**Why this still stops on the spiral.** On the across-cap family $F=0$ by evaluating at $s=0$, when the cap is a supporting line and the forward arc is straight. For a family approaching gap zero take $P=cU(s)$ and $Q=U(s+2)$ for $s\ge1$. In coordinates divided by $P$, set $q=U(2)/c$, $a=1+i(q-1)$ and $b'=q+i(q-1)$. The bounds $0.15<\Re q<0.16$, $0.08<\Im q<0.09$ put $a,b'$ in the fourth quadrant below height $-0.75$. The normalized forward arc runs down $U(r)$ to 0 and out along $qU(r)$. Its height is at least $-0.75$ by $|\sin(2.5r)|\le2.5r$ up to $r=0.30$ and exponential decay thereafter, and $|q|<0.18$. The segment back to 1 also satisfies that bound. Thus both $k$ values vanish. Join the two corners by
$$
P\exp((1-u)\operatorname{Log}a+u\operatorname{Log}b'),\quad 0\le u\le1
$$
with principal logarithms. The radius stays below $0.77$ and the unwrapped phases interpolate between two values in $(0,\phi)$. The endpoint bounds and the sector test are included in the script. In normalized coordinates the path and closing segment lie below the real axis, giving $j_P=0$. Both families therefore have the same three integers. The bent connector still separates them.

## 6. An exclusion at one length, and its limit

This independent check needs no smoothness. Fix a length $\ell>0$. Let $B$ consist of the interior points having distance greater than $\ell/2$ from the boundary. One may enlarge $B$ to **all** interior points lying on no weak base segment of length at most $\ell$. Use either choice with $B$ nonempty.

**Necessary obstruction.** On any weak traversal, for each added corner $X$ there is a stage of length exactly $\ell$ such that every path in $\Omega$ from sufficiently near $X$ to any point of $B$ must intersect that one base segment. Different corners may use different stages.

Indeed every $b\in B$ misses every base of length at most $\ell$ because a base point is within half its length of an endpoint, or by the enlarged definition. The winding of the forward arc closed by the base about $b$ must change from 0 to 1. A stage longer than $\ell$ is necessary. At the first length-$\ell$ stage every point in $B$ has winding 0 and at the last every such point has winding 1. Choose the first if $k_X\ne0$ and the last otherwise. Sufficiently near $X$ all interior points have winding $k_X$, which differs from the common value on $B$. Inside $\Omega$ only the base can interrupt constancy.

This also holds for compact weak crossings. In the closed weak set let $A$ be the sublevel of lengths at most $\ell$. Its two end components are distinct by the winding at any $b\in B$. Each component has the corresponding common winding on all of $B$. If neither component supplied a mismatch at level $\ell$ for a chosen $X$, take disjoint clopen neighborhoods in $A$ of these components avoiding the respective compact mismatch sets at level $\ell$. This uses the compact chain argument in Section 4. Assign 0 and 1 on those neighborhoods and $k_X$ elsewhere. At the level where a neighborhood can touch the complement of $A$, the values agree by construction. This gives a continuous integer separating the ends of the full weak set, a contradiction.

**A sufficient geometric test.** Suppose every $z\in\Omega$ can reach $B$ by some path in $\Omega$ on which
$$
\operatorname{dist}(w,\Gamma)\ \ge\ c_0|w-z|
\quad\text{whenever}\quad
0.99\ell\le |w-z|\le1.42\ell,\qquad c_0>1/\sqrt5 .
$$
Then no weak crossing exists. In particular it suffices that the paths can be chosen to stay at distance less than $0.99\ell$ from their starting points. The rest of the geometry can be arbitrarily irregular.

To see this, use the obstructing base for $R$ and take interior starts $z\to R$. Choose a hit $P+x(Q-P)$ for each path and a subsequence with $x\to x_*\in[0,1]$. The limiting displacement is $\ell\sqrt{1+x_*^2}$, strictly within the stated collar. The maximum boundary clearance there is bounded by the nearer endpoint distance. Thus
$$
c_0\le\frac{\min(x_*,1-x_*)}{\sqrt{1+x_*^2}}\le\frac1{\sqrt5}.
$$
The last maximum is at $1/2$. This proves the exclusion. No assertion is made that the constant is optimal among all possible tests.

**Negative control at every scale.** Return to the unperturbed capped spiral. Put $D=|1-c|$. For $\ell\ge D$ even the enlarged $B$ is empty by the straight-base coverage in Section 2. For $0<\ell<D$ the across-cap family reaches that length from gap one through smaller lengths with $k_R=k_S=0$. Its gap-one tail gives winding 1 at all points in $B$ at that stage. The compulsory barrier to $B$ therefore really occurs, for both corners, at each scale where $B$ is nonempty.

There are also matching stages on the other end. Take $P=cU(s)$ and $Q=U(s+1.7)$ for $s\ge0$. Their base lengths run from more than $0.74$ continuously down toward zero. At $s=0$ the first added corner has radius below $0.941$ and untwisted phase between 0 and the phase at $a(0.075)$, where the cap radius still exceeds $0.967$. The second corner has radius below $0.56$ and phase in the sector. The whole family is strict by contraction at fixed phase. In coordinates divided by $P$ both corners have height below $-0.70$ and $|Q/P|<0.235$. The first arm has height greater than $-0.60$ since the largest positive value of $e^{-r}\sin(2.5r)$ occurs at $\arctan(2.5)/2.5$ and is less than $0.60$. Hence both indices are zero here too. At each length up to $D$ the gap-zero tail gives winding 0 on $B$.

Thus all those separate tests at the two ends can be satisfied by different families. The bent connector rules out connecting them on the very same curve.

## 7. The remaining question

For a universal exclusion it would suffice to give, for each Jordan curve, an interior observer and a continuously assigned shrinking connector missing it on the double-free set. Section 1 explains why. Section 3 shows the risk in using a predetermined observer with connectors fixed in the normalized frame. Section 4 detects the precise jump it misses, at the cost of retaining enough data to reconstruct the chord. The unresolved step is proving that the joint image cannot carry the nonzero loop while avoiding double contact, or realizing such a loop on an actual Jordan curve. Repeated matches alone do not settle this.

**Reproduction.** Run **python3 -I L12_joint.py** with Python 3.10 or later and assertions enabled. It uses the standard library. The script checks the spiral, the independent winding example and the polygon for $N=0,1,2,7,16,32$. The general proofs are mathematical arguments for review. The HTML view illustrates the polygon path from the first reading to its return, without the extra tail to collapse, and part of the across-cap spiral family. Its floating-point drawings do not certify any exclusions. No priority or formal verification claim is made.
