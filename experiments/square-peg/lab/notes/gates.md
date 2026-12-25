# A38 · Counting separating intervals on both sides of a Jordan curve

Status: Proof draft

Start with a simple polygonal crosscut through the interior, as in [A30](crosscuts.md). At every generic vertical line color the contacts with the Jordan curve according to which of the two boundary arcs they belong to. There are only **finitely many changes of color** on this line, even when the line sees an uncountable set of contacts. The open intervals at the changes are crosscuts separating the two original endpoints, in either the interior or the exterior. We will count these intervals in order of increasing height.

The result is a signed criterion for Liouville regularity and a quantitative obstruction for the ordinary inner length distances on **both** sides, at the same pair of boundary endpoints. In particular a square-free curve would have a single point where the inner diameter from each side is infinite in every neighborhood. The paths measuring those diameters may leave the neighborhood. The argument below does not assume zero area of the boundary.

## 1. Interior crosscuts for arbitrary trace area

Write $\Gamma$ for a positively oriented Jordan curve, $U_+$ for its bounded open domain, and $U_-$ for its open exterior. Let $E_+$ denote the endpoints admitting straight access from $U_+$, and let $\beta$ be a simple polygonal path between distinct points $a,b$ of $E_+$ with the open part in $U_+$. Write $I(\beta)=\int_\beta y\,dx$ in the original frame.

**Observation.** For any Jordan curve, Liouville regularity is equivalent to uniform convergence $I(\beta)\to0$ as $\operatorname{diam}\beta\to0$. This part of A30 does not require a null trace.

For necessity use the closing argument of A30 §2 with the short parameter arc $C$ between the endpoints, traversed from $a$ to $b$. Given a limiting primitive $f$, the approximating simple loops have total integrals tending to $f(v)-f(u)-I(\beta)$, where $u,v$ are the lifted endpoint times for this traversal. Here we need only
$$
 |f(v)-f(u)-I(\beta)|\le (\operatorname{diam} C+\operatorname{diam}\beta)^2. \tag{1}
$$
Indeed for this fixed crosscut and arc the loops converge uniformly after retiming to the loop made of $C$ and the reversed crosscut. Each integral in absolute value is the area inside the approximating loop and is at most its squared diameter. When trimming at the two joins, first fix the radii $r$ of the two disks. The original pieces outside the disks of radius $r/2$ are disjoint compact sets. Take the approximation error below half their separation and $r/2$ before trimming at $r$ and inserting the two chords. Then take $r\downarrow0$. This proves (1) without identifying any limit winding on $\Gamma$. The shorter parameter arc shrinks with the crosscut by continuity of the inverse parametrization.

For sufficiency use the inside approximants $P_R$ and their straight bridges in [A28 §2](depth.md). That construction, including uniform parametrized convergence, uses no trace area hypothesis. If the curve is nonregular, the approximant primitives are not equicontinuous by the compactness argument of A28 §3. Thus some shrinking subarcs of $P_R$ have absolute integral bounded below, with $R\to0$. Attach the two bridges to obtain paths between points of $E_+$. The change in the integral is $O(R)$, and the diameters still tend to zero. Coincident terminal points would give a small simple closed loop with vanishing integral by Green's theorem, so they can be excluded. Otherwise these are simple interior crosscuts made of straight and circular pieces, since the open bridges miss $P_R$ and are pairwise disjoint. Replace by polygonal crosscuts, preserving the endpoints and approximating the integral arbitrarily closely. For clarity, subdivide all pieces, keeping the straight segments. On a sufficiently small neighborhood of a join the two outgoing arcs lie in disjoint convex angular sectors apart from the join whenever the outgoing tangent rays differ. At a bridge the outgoing radius points strictly inside its disk, whereas an incident exposed arc points tangentially or outwards from that disk. At two circular pieces the circles are transverse. On one circular piece sufficiently short chords form a simple inscribed path. Compact nonincident portions have positive separation. Thus sufficiently fine interpolation is simple, and all replacements of the compact $P_R$ portion stay inside $U_+$. The integrals converge by ordinary piecewise smooth approximation. This proves the observation.

One can retain the countable choice of A30 even here. Any two small interior crosscuts with the same ordered endpoints and diameters at most $d$ have integrals differing by at most $4d^2$. Indeed close each by the same directed boundary arc in the opposite direction. Off the traces the difference of their windings has magnitude at most one, by the identical orientation of the two simple loops (as shown in §2). Their difference equals the winding of the polygonal difference loop, so this bound extends by local constancy off the two polygonal paths, because the Jordan boundary has empty interior. The polygonal difference loop has support in a box of area at most $4d^2$. To replace one endpoint by a selected nearest point use the short polygonal connector of A30 §3. For each fixed polygonal crosscut take the connectors in disjoint balls so small that only the first or last edge of that crosscut meets the corresponding ball. Trim the connector from the new endpoint at its first contact with the old path, retaining the old middle and doing the same at the other end. Distinct new endpoints stay distinct by the disjoint balls. The integral changes by arbitrarily little, by the connector length estimate and the vanishing lengths of the discarded end pieces. If a new endpoint equals the old one leave that end unchanged. The new crosscut itself ensures some $k\to\infty$ are available along any shrinking sequence. The same-endpoint estimate transfers the test to the representatives of A30.

## 2. A finite signed sum on each line

Fix a proper directed boundary arc $C$ from $a$ to $b$ in the positive direction, with endpoints in $E_+$. Let $Q$ be its complementary arc, and $K=\operatorname{conv} C$. Use any positively oriented orthonormal coordinates $X,Y$. For $s\ne X(a),X(b)$, color contacts with $\Gamma$ on the line $X=s$ by $C$ or $Q$. They form two disjoint compact sets. A **transition** is a bounded complementary open interval $G=(l,u)$ along this line whose lower and upper endpoints have different colors. It lies in one of $U_+,U_-$. Give it sign $\tau_G=+1$ if its lower endpoint belongs to $C$, and $-1$ otherwise.

There are finitely many transitions. When both colors occur, each interval has length at least the positive separation of the two colored compact sets. The signs alternate in height order, because any two contacts of different colors have a transition between or at them. Put
$$
 S_\sigma(s,y)=\sum_{G\subset U_\sigma,\ (l+u)/2<y}\tau_G,
 \qquad \sigma\in\{+,-\}, \tag{2}
$$
summing only over transitions. At the two excluded levels set the sums to zero. These functions are Borel. For example, enumerate the rational heights and list each bounded open gap using the first rational height it contains. The previous and next contact ordinates at each rational height are extended semicontinuous functions of $s$ by compactness, with infinite defaults when a contact on the required side is missing. Check that the rational height is off $\Gamma$, discard unbounded gaps and repeats, and test endpoint colors by membership in the closed arcs. The side of a gap is given by membership at its rational sample point.

Take any interior polygonal crosscut $\beta$ from $a$ to $b$. Such paths exist by A30 §2, and can be chosen of diameter tending to zero with $|a-b|$. Denote its winding after straight closure by $n_\beta$. We claim almost everywhere
$$
 |n_\beta-S_+|\le2,\qquad |n_\beta+S_-|\le3. \tag{3}
$$

To prove this, the loops $B=C-\beta$ and $B'=Q+\beta$ are simple. Both bounded regions lie in $U_+$, since the connected exterior misses the loops, and every point of $\Gamma$ is in the closure of the exterior. Off their traces the two windings sum to $\mathbf1_{U_+}$, so both have positive sign and their interiors partition $U_+$ off $\beta$. In particular near each open point of $C$ the winding of $B$ in $U_+$ is one, since $B'$ and its interior miss a neighborhood of that point. Near each open point of $Q$ it is zero.

Avoid vertex levels of $\beta$ also. Write $k(s,y)$ for the signed count of crossings of the line by $\beta$ below $y$, positive for motion to increasing $X$. On an interior gap $G$ of $\Gamma$ the change of $k$ is the negative of the change of the winding of $B$. In fact its sole jumps there are transverse crossings of the reversed polygonal part of $B$. Thus between the two ends of $G$ its net change is
$$
 \mathbf 1_{(s,l)\in C}-\mathbf 1_{(s,u)\in C},
$$
and over any partial gap it changes by at most one in magnitude. On an exterior gap there are no crossings of $\beta$. As $\beta$ has just finitely many crossings, this accounts for all changes, even if the vertical trace section has positive measure. Consequently $|k-S_+|\le1$, including within a transition, where $S_+$ has already or has not yet made its single step. The straight closing chord costs at most one. Also $|S_++S_-|\le1$ by alternation. This proves (3).

Both sums are bounded almost everywhere for each fixed $C$, by the edge count of any one $\beta$ plus three. Outside $K$ the winding $n_\beta$ has magnitude at most one, by comparison with $C$ closed by the same chord, whose winding vanishes there. Its support lies in the convex hull of $\beta$. Writing $H(a,b)$ for the forward chord integral in the original frame, we obtain
$$
 \left|H(a,b)-I(\beta)-\int_K S_+\right|
 \le 2|K| + (\operatorname{diam}\beta)^2. \tag{4}
$$
Here $|K|$ is area. The same estimate with $-S_-$ uses $3|K|$. Thus an equivalent test for regularity is uniform convergence $\int_K S_+\to0$ on shrinking positively oriented $C$ with endpoints in $E_+$. In one direction choose shrinking crosscuts for such arcs. In the other use the shorter boundary arc for each shrinking crosscut, reversing the crosscut if necessary so that the arc is positive. Use (4), the vanishing chord term and §1. Either side works for the signed test. The frame can be fixed or chosen separately for every arc, since the error is uniform.

## 3. Four kinds of separating intervals are necessary

For each $s$ let $h(s)$ be the length of the vertical slice of $K$, zero on empty slices, and let $M(s)$ be the smallest of the four numbers of transitions **wholly contained in $K$** classified by side and sign. This is measurable by the same enumeration. For almost every $s$,
$$
 |S_+(s,y)|\le M(s)+3. \tag{5}
$$
In fact the total signed sum of all interior transitions at $s$ is $k(s,+\infty)$ by the proof of (3). Its magnitude is at most one because the path starts and ends on prescribed sides of that line. Suppose the prefix of transitions used in (2) has interior sum $m>0$. The exterior sum in the prefix is at most $1-m$ by alternation. The interior sum in the suffix is at most $1-m$, and the exterior sum in the suffix is at least $m-2$, again by alternation. Thus each of the four counts before restriction to $K$ is at least $m-2$. For negative prefix sum reverse all signs. Discarding gaps not contained in $K$ costs at most one for each sign: each transition has one end on $C$, and going out of the slice at the bottom requires sign $-1$, at the top sign $+1$. This proves (5). In particular
$$
 \int h(s)M(s)\,ds\ge \int_K |S_+| - 3|K|. \tag{6}
$$

Every one of these transitions separates $a$ from $b$ in its own domain. For a bounded interval in $U_-$ use the exterior disk on the sphere, including infinity. The vertical interval with endpoints appended is a crosscut, and its endpoints alternate on $\Gamma$ with $a,b$. The crosscut theorem in a disk gives the separation, also for interior points sufficiently close to $a,b$ respectively. Passing back to the plane can only remove possible routes.

For $\sigma=+,-$ let $d_\sigma(x,z)$ be the infimum of lengths of polygonal paths inside $U_\sigma$ between two points of that domain. No restriction to small neighborhoods is made. Define
$$
 D_\sigma(a,b)=\liminf_{x\to a,\ z\to b,\ x,z\in U_\sigma} d_\sigma(x,z).
$$
This uses no straight access from the exterior. Let $x_j\to a,z_j\to b$ through the indicated domain and take arbitrary polygonal paths $\alpha_j$ there from $x_j$ to $z_j$. On each fixed generic line the finitely many separating intervals of that side inside $K$ must all be hit for every sufficiently large $j$. The vertex levels of the countable collection of paths can be excluded. Hence the number of crossings by $\alpha_j$ in $K$ has lower limit at least $2M(s)$. Integrating edge by edge and using Fatou gives
$$
 \liminf_{j\to\infty}\int_{\alpha_j\cap K} h(X)\,|dX|
 \ge 2\int h(s)M(s)\,ds
 \ge 2\int_K |S_+|-6|K|. \tag{7}
$$
Here the path integral counts traversals with multiplicity. This is a cost forced **inside the convex hull of the short boundary arc**, even if the competing paths can make arbitrary detours. In particular take the vertical direction parallel to a minimum-width projection, of length $w(C)$. Since $h\le w(C)$ we have for each side when $w(C)>0$
$$
 w(C)D_\sigma(a,b)\ge 2\int_K |S_+|-6|K|. \tag{8}
$$
The right side is zero for a segment. No existence or regularity of shortest paths in the domain is used.

## 4. Consequences

If $\Gamma$ is not Liouville regular, take from §1 a sequence of shrinking $\beta_n$ with $|I(\beta_n)|>c>0$. Choose the short positive boundary arcs $C_n$ between their ends and order the crosscuts accordingly. Pass to a subsequence converging to one boundary point $p_*$. The diameters of $C_n$ tend to zero by the boundary homeomorphism and its inverse. For **every** choice of frame, (4) yields $|\int_{K_n} S_+|>c/2$ eventually, with a single uniform threshold in $n$. Thus the four counts in (6) are forced on these same arcs in every direction, and
$$
 w(C_n)\min\{D_+(a_n,b_n),D_-(a_n,b_n)\}>c/2
$$
for all sufficiently large $n$, by taking the width direction in (8). In particular both distances tend to infinity at the same pairs of endpoints.

Consequently if at each boundary point there is a neighborhood where **either** side has bounded diameter in that side's global intrinsic length metric, the curve is Liouville regular and inscribes every rectangle shape by [Asano–Ike, Theorem 1.1](https://arxiv.org/abs/2609.11598v3). The chosen side can vary with the point. In particular finite inner diameter of the bounded domain suffices, as does a uniform bound on the exterior inner distances of points in a fixed bounded neighborhood of the curve. The same conclusions follow if $w(C)\min_\sigma D_\sigma(a,b)\to0$ on shrinking arcs with the stated endpoint access and positive width. A square-free curve would fail these tests.

The argument forces many changes between two boundary arcs along a line, of both types and in both domains. It still permits the separating intervals to be very short and the two arcs to fold many times around each other. It gives no four-point configuration on its own.

[Exact counts in polygonal domains](../GATES.md)
