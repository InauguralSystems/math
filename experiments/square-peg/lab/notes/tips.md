# A66 · A square from height reversals at two tips

Status: Proof draft

Let $p=(0,0), q=(1,0)$ cut a Jordan curve into open arcs $U$ above and $V$ below the chord. Assume that at each tip the whole curve lies in a sector of aperture at most $90^\circ$, and that **no two points of the curve at the same positive distance from that tip make a right angle there**. Strictly acute sectors suffice. Orient positively, so $V$ runs from $p$ to $q$ and $U$ from $q$ to $p$. Every other point has abscissa strictly between 0 and 1 since both sectors contain rays strictly on either side of the chord. A positive cyclic square means a square whose counterclockwise vertex order agrees with the traversal.

The following are necessary if there is **no positive cyclic square**. They apply *simultaneously at a single chosen tip*. Rotate by $180^\circ$ and exchange arc names if necessary to make it $q$. Write $r=1-x$ for horizontal distance from that tip and $u=y$ on $U$, $v=-y$ on $V$. For $B\in V$ put
$$
 \Delta_V(B)=\max_{P\in[B,q]} v(P)-v(B),\qquad
 E_V(R)=\sup_{B\in V,\ r(B)\le R}\Delta_V(B).
$$
The interval in this formula is the tail of that arm to the tip. Thus $\Delta_V$ measures how much deeper the lower arc goes before reaching the tip. Define $\Delta_U,E_U$ likewise using height on $U$.

* Every $A\in U$ has $u<r$. The same holds for $v$ on $V$.
* At every $A\in U$ one has
$$
 r>\sum_{j\ge0} (u-j E_V(2r))_+,\qquad
 E_V(2r)>\frac{u^2}{2r-u}. \tag{1}
$$
  Also, with $s=u/r$, some $B\in V$ with $r(B)<2r$ satisfies
$$
 \frac{\Delta_V(B)}{r(B)}>\frac{s^2}{1+s^2},\qquad
 \sup_{P\in[B,q),\ P\ne q}\frac{v(P)}{r(P)}>\frac{s^2}{1-s+s^2}. \tag{2}
$$
* The same tests hold on interchanging $U,V$.

Consequently it suffices to rule out both tips, using **different** tests or arms if desired. For instance, an inclination of at least $45^\circ$ anywhere as seen from a tip rules it out. So does monotone height of just one arm in a neighborhood of that tip. More generally if an arm has nonzero upper limiting inclination there, the other must have reversals of height comparable to horizontal distance arbitrarily close to the tip. No limits of tangent directions are assumed. The tips may both be cusps, in which case the quadratic comparison (1) still applies.

## 1. A mixed degree with the arm labels retained

Use the triples and suffix of [A54](suffix.md). Write
$$
 D=A+i(B-A),\qquad C=B+D-A .
$$
The three contacts $A,B,D$ occur chronologically. Denote their successive gaps by $x_0=AB, y_0=BD, z_0=DA$. The subscript distinguishes time gaps from plane coordinates. For either $x_0$ or $z_0$ prescribed consider the mod-two degree of triples weighted by the winding $k$ of the suffix $B\to D$ closed by $D\to B$ about $C$. This is defined even if there are other orders of square, since a suffix hit has positive cyclic order.

Equivalently solve the two complex equations for the third contact and for another point on the open suffix at
$$
                         X=C+\lambda(C-A),\qquad \lambda>0 .
$$
Use a sufficiently large finite upper cutoff on $\lambda$ over each compact gap band. The endpoints $B,D$ and the closing chord miss this ray. Its fiber degree is $k$ modulo two by the planar winding formula, as in A54 §§2–3. In particular the total degree for $z_0=1/2$ is one. Here the forward span in A54 is $1-z_0$.

Every mixed zero has $C$ strictly inside the triangle $BDX$, since $A+C=B+D$. Likewise any triple with $k$ odd has $C$ strictly inside the convex hull of the suffix. Thus $B,D$ cannot equal a tip, since one of their perpendicular neighbors is strictly inside the full hull. Nor can $A$ equal a tip, by the equal-radius assumption. We may therefore split the mixed degree by the assignments of $A,B,D$ to the open arms. These assignments are clopen on the mixed zero set, even though they can change at triples of weight zero. The split mixed degrees are the corresponding sums of triple degrees weighted by $k$, by the same product argument as in A54 §3. In more detail, only triples with a mixed hit need neighborhoods, their assignments persist there, and triples without any hit have zero fiber degree. Excision and homotopy on compact gap bands give constant split degrees.

A nonzero entry has a connected family spanning the entire prescribed gap, with fixed arm assignments and odd $k$, by A54 §4. Its two prescribed endpoints cannot belong to the same open arm. Their positive directed gap would then be confined either to the length of that arm or to values at least the complementary length, according to their fixed order there. As the gap approaches 0 and 1 the endpoints coalesce at the two *different* tips. Indeed the only possible limits lie in the intersection of the closed arms, and each order of the two arms specifies which tip gives which limit. The third contact coalesces with them by the square equations. By connectedness **each** of the three labels covers its assigned open arm.

The case with $A$ alone on its arm is impossible. For example if $B,D\in U$, take $B$ at the largest upper height. Then $C_y=B_y+D_y-A_y>B_y$ contradicts hull containment. The lower case uses the least ordinate.

## 2. Matching the two prescriptions at the same tip

Take simple polygonal approximations with the two marked tips unchanged, the same strict open half-plane assignments and **strictly acute** sectors. They can be obtained by fine linear interpolation on each arc, loop erasing if needed. The surviving pieces stay in their original order, and erased time intervals shrink uniformly by injectivity of the limiting arc, as in [A52](sectors.md). Parametrize the remaining polygon in that order with arbitrarily small time error, for example by allowing pauses on erased intervals first and approximating the resulting nondecreasing surjection by increasing homeomorphisms. A slight vertical compression makes both sectors strictly acute, since the two angular extrema at each tip are strictly on opposite sides of the chord. All retained vertices satisfy the original sector constraints by convexity. We may take polygonal parametrizations.

For gap $1/2$ the split mixed degrees agree with those of sufficiently close approximations. Indeed the compact domains have a common upper cutoff, and at all limiting mixed zeros the three marked contacts miss the tips. The boundary exclusions and isolating neighborhoods persist uniformly. All positive cyclic squares of such a polygon occur in parameter intervals shorter than $1/4$ and shorter than either open arm, by compactness and the assumed absence of such a square on the limit.

On the polygon increase the prescribed gap continuously from $1/2$ toward 1. Every mixed zero, including those on the face $\lambda=0$, avoids the tips at its three contacts by the strict sectors. At gaps sufficiently close to 1 there are no mixed hits. For $z_0$ close to 1, the short arc $A,B,D$ meets at most one polygon bend. Normalize $A=0,D=1,B=-i$. If $B$ is on the final edge then the suffix is straight. Otherwise the bend is on the ray from $A$ through $B$ and the suffix has real part at most 1, whereas the probe has real part $1+\lambda$. For $x_0$ close to 1 reverse traversal and reflect, interchanging $B,D$ to get the same argument. The proof also excludes $\lambda=0$ since real part 1 occurs only at $D$ in the bend case.

As in A54 §2, summing boundary degrees on the prism therefore expresses each initial split degree as the sum of the corresponding square-face degrees, with no regularity required of the zeros. Root a small positive cyclic square of the polygon just after its unique long exterior gap. For $z_0$ the rooted chronological reading is $A,B,C,D$ and for $x_0$ it is $B,C,D,A$. In each case exactly one labeling per orbit contributes. Indeed $C$ is in the suffix, and the specified gap exceeds $1/2$ precisely when it is the long gap. The two counts on any fixed rooted arm string agree modulo two by cyclic relabeling, which changes coordinates and the two complex residuals invertibly. This argument uses only the odd total mixed degree on the original curve, with no separate polygonal parity assumption.

An all-one-arm reading has zero degree by §1. Any mixed reading crosses a unique tip. Write $T$ for its incoming arm and $S$ for its outgoing arm. The assignments are listed in the order $A,B,D$.
$$
\begin{array}{c|cc}
\text{rooted arms}&z_0&x_0\\\hline
 TSSS&TSS&STS\\
 TTSS&TTS&STS\\
 TTTS&TTS&STT
\end{array}
$$
In the first row $TSS$ occurs only there in its column, including both possible choices of the tip. Thus that row has degree zero by the singleton $A$ exclusion. The last row likewise has degree zero by its $x_0$ column. Since the total degree for $z_0$ is odd, exactly one of the two tips has odd degree for $TTSS$. At that same tip both prescriptions have odd split degrees, $TTS$ for $z_0$ and $STS$ for $x_0$.

## 3. Horizontal steps toward the chosen tip

Take that tip to be $q$, so $T=V$ and $S=U$. By §1, every $A=(a,u)$ on $U$ belongs to a triple from the $x_0$ family with $B=(b,-v)$ on $V$ and $D$ on $U$. The suffix is precisely the union of the tails from $B$ and $D$ to $q$. Write $w=u+v$, $\delta=b-a$. Then
$$
 D=(a+w,u+\delta),\qquad C=(b+w,-v+\delta).
$$
If $r=1-a$, the new upper point $D$ has distance $r'=r-w>0$ and height $u'=u+\delta>0$. In particular $u<r$. Since $C$ is strictly inside the suffix hull,
$$
               u'>u-\Delta_V(B),\qquad r(B)=r-\delta<2r.       \tag{3}
$$
The $z_0$ family gives exactly the reversed roles by reflecting in the horizontal axis, reversing the traversal and interchanging the labels $B,D$. In particular $v<r(B)$ throughout $V$.

Iterate (3) starting at any $A$. The successive horizontal distances strictly decrease to zero. Otherwise the upper points stay in a compact portion of the open arm separated from both tips and the positive heights bound every decrement away from zero. Thus the heights tend to zero too. At each step $w>u$, and all losses of height are bounded above by $E=E_V(2r)$ using the initial $r$. The sum of all decrements $w$ is $r$. This proves the series inequality (1), with $E>0$. The sum dominates $u^2/(2E)+u/2$ by the trapezoidal upper bound on the integral of the convex function $(u-Et)_+$ on the half-line. This proves the second inequality.

For (2), fix $s=u/r$ from the initial step. Somewhere along the iteration one must have $\delta\le-s w$. Otherwise the quantities $u_j-s r_j$ would be strictly increasing from zero but tending to zero. At the first such step let $R$ be the current distance and $k_*=-\delta$. Then $w>sR$ since the current height is at least $sR$, so $k_*>s^2R$. We have
$$
 r(B)=R+k_*<2R,\qquad \Delta_V(B)>k_* .
$$
This proves the first comparison in (2). For the second put $c=\sup_{P\in[B,q)}v(P)/r(P)\le1$. The suffix lies in the half-plane $-y\le c(1-x)$ because its remaining half is on the upper arm. Strictness at $C$ gives
$$
 v+k_*<c(R+k_*-w).
$$
Consequently $(1-c)s^2+cs<c$, using $v>0$, which gives the asserted inequality.

More generally the **same** $B$ satisfies for every $0\le\lambda\le1$
$$
 \frac{\max_{P\in[B,q]}(v(P)-\lambda r(P))-(v(B)-\lambda r(B))}{r(B)}
  > \frac{s^2+\lambda s}{1+s^2}.
$$
The linear functional $-y-\lambda(1-x)$ has its maximum on the lower tail since the upper tail contributes at most zero and $q$ contributes zero. At $C$ it exceeds its value at $B$ by $k_*+\lambda w$. Divide by $R+k_*$ and use $w>sR$, $k_*>s^2R$ and $\lambda s<1$.

## 4. A numerical consequence and scope

For example suppose the upper arm has a point at $(1/2,1/5)$ while the entire lower depth is at most $1/25$. Both tips are ruled out by (1), since $1/5+4/25+3/25+2/25+1/25=3/5>1/2$. The example allows the two arms to reverse in both coordinates and both to stay below $45^\circ$ from either tip. One may impose the sector bounds $|y|\le(3/4)\min(x,1-x)$ on both, with unrestricted complexity inside. This comparison does not require choosing a transverse graph window or a flat scale at either mark.

The [exact checker](../TIPS.md) uses a polygon with sixteen vertices for this example. It tests the sector assumptions on the entire polygon, then tests the series and both ratios at the specified probe against all possible opposing points. The series alone excludes both tips here.

The proof still permits simultaneous reversals in both arms at successively smaller scales near one tip. No argument that these necessary conditions always fail is asserted.

## 5. When an arm crosses the chord

Keep $p=(0,0), q=(1,0)$, the two sector conditions and the equal-radius exclusions. Assume $0<x<1$ away from the tips. Now allow either arm to cross the chord arbitrarily often. At one of the two tips, rotated to become $q$ as before, write $T$ for the incoming open arm and $S$ for the outgoing one. Put
$$
 m=\max_{\overline T} y,\qquad E=m-\min_\Gamma y.
$$
In the absence of a positive cyclic square, every $A\in S$ with $u=y_A-m>0$ must satisfy
$$
 1-x_A>\sum_{j\ge0}(u-jE)_+. \tag{4}
$$
The analogous bound holds at the **same** tip for $A\in T$ with $u=\min_{\overline S}y-y_A>0$ and $E=\max_\Gamma y-\min_{\overline S}y$.

Here are the changes to the proof. For the polygon approximation truncate locally before interpolation to keep the tips fixed. Take disjoint small disks at the tips. On each incident arm retain the portion after its **last** exit from the closed disk, reading the arm away from that tip, and replace the initial portion by a straight radius. These modifications give simple Jordan curves converging uniformly, since the removed parameter lengths tend to zero and the retained portions stay strictly outside the corresponding disks. For each modified curve interpolate separately on each truncated middle arm finely enough to keep the two middle polygonal paths disjoint, possible by compactness. They might reenter the disks slightly. To prevent unintended intersections with the radial segments, keep one straight segment from each tip to its exit and erase loops on each resulting full arm. For sufficiently fine interpolation the two polygonal arms remain mutually disjoint off the tips. Indeed the closed middle portion of each modified arm is disjoint from the *entire* other modified arm, giving positive separation, and the fixed radial segments on distinct arms only meet at a common tip. Erasing loops preserves these properties, both endpoints and all original sector constraints. A final vertical compression leaves the polygon simple and makes each sector acute. If the slopes at a tip all have one sign, the finitely many slopes are already confined to an aperture less than $90^\circ$. The uniform approximations preserve positive orientation for sufficiently small errors by winding at a fixed interior point.

In §1 omit the singleton $A$ exclusion. The remaining proof gives the same table in §2. At each tip the sum of its three rooted row degrees is the sum of its two assignments in the $z_0$ column, and equally in the $x_0$ column. The two tip sums add to one. Thus at one common tip an assignment survives in each column. This gives a triple with $B\in T$ for every $A\in S$ from the $x_0$ family, and one with $D\in S$ for every $A\in T$ from the $z_0$ family. The location of the remaining contact can be left unspecified.

At $A\in S$ as above, $x_D-x_A=y_A-y_B\ge u$ and $y_D=y_A+y_C-y_B>y_A-E$ by strict hull containment. If $u\ge E$ the new point $D$ must belong to $S$ and the step may be repeated. If $E=0$ and $u>0$, indefinitely many increments of size at least $u$ are impossible. Otherwise take $\lceil u/E\rceil$ steps and use $x_{\mathrm{last}}<1$ to prove (4). For the other bound reverse traversal and reflect across the horizontal axis, interchanging $B,D$.

For example choose the upper arm from $q$ to $p$ through $(1/2,1/5)$, and the other arm from $p$ to $q$ through $(1/4,-1/50),(1/2,1/200),(3/4,-1/50)$, joined linearly. For either candidate tip the excess at the upper peak is $39/200$ and the loss bound $1/40$. Even the first three terms sum to $51/100>1/2$. The chord crosses one of the open arms twice. The example permits arbitrary Jordan modifications within the same height bounds, preserving the orientation, the peak, the sector hypotheses and the strict projection conditions.
