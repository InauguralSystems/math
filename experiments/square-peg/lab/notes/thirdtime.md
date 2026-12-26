# A120 · The order of the third corner

Status: Proof draft

Count triangles on conformal levels, using the time of their third vertex as a variable. At a fixed time the count is holomorphic and has one sign. Keeping the fourth corner inside gives an exact correction by the signed squares of [A119](levelgap.md). It also forces a strict order between two contacts on the original curve, even when no intermediate time cleanly separates their two sets.

## 1. One holomorphic variable

Use either conformal map $f$ of A119 §2 and write $\sigma=+1$ for the exterior and $\sigma=-1$ for the interior. The pole of the interior clock can be **any** interior point. Put $E_t=\exp(2\pi i t)$, $z=\rho E_r$ and fix $0<q<1$, $q\ne1/4$. As before
$$
 R=f(z),\quad X=f(E_q z),\quad Y=X+i(X-R),\quad H=R+i(X-R).
$$
The forward time $s$ of a third vertex from $R$ belongs to one of the two intervals $I=(0,q)$ or $(q,1)$. For each interval work separately with
$$
           G(z,s)=\frac{f(E_s z)-f(z)}{f(E_q z)-f(z)}-a,\qquad
           a=1+i\ \text{for }Y,\quad a=i\ \text{for }H.
$$
The denominator never vanishes. Use the closed unit disk in $w=z^{-\sigma}$. The function is holomorphic in its interior after removal of the singularity at zero, with value there
$$
                      \frac{E_s-1}{E_q-1}-a.
$$
This is nonzero. Indeed on the unit circle either completed corner has modulus different from one at the chosen gap, by A119 §2. Also $G$ is continuous up to the boundary, and uniformly nonzero near either end of $I$. At a fixed $s$ without boundary contacts there are finitely many disk roots. Count each with its positive complex multiplicity.

For the two faces write $P$ for the chosen corner, $Q$ for the other, and $\eta=+1$ for $P=Y$, $\eta=-1$ for $P=H$. At $\rho=1$ count entries of $P$ without the factor $\eta$. Equivalently take the degree of $G$ in $(r,s)$. Multiplication by the nonzero denominator does not change the local degree. For a smooth positive curve resolve the vector $f(E_s z)-P$ in the positive tangent and inward normal. The $s$ derivative points along the tangent. The inward residual is minus the inward displacement of $P$. Thus the sign is the positive entry sign. This also holds on a Jordan curve by a boundary collar, or by taking nearby smooth levels. For the latter, the zeros stay in any prescribed isolating neighborhood, signed distances converge uniformly by convergence of the parametrized curves, and selected entry degrees survive by homotopy. A boundary hit determines $s$ uniquely.

## 2. A balance on a time interval

Take $[u,v]\subset I$, with no boundary contacts of $P$ at either cut. Let $E$ count all boundary entries of $P$ in this strip, and $N(t)$ all open disk roots at $s=t$. Then
$$
                       \sigma E=N(v)-N(u).                       \tag{1}
$$
Indeed the oriented boundary of the $(r,s)$ cylinder gives the initial winding minus the final winding. On the boundary $w=E_{-\sigma r}$, so the argument principle gives (1). In particular the signed entry count from the start of $I$ to a clean cut has sign $\sigma$ or is zero. The total on $I$ is zero.

Now exclude boundary squares in the closed strip and level squares at the two cuts. Denote by $E^+$ the entry sum with $Q$ inside and by $N^+(t)$ the disk roots with $Q$ inside **their own level**. Let $D$ count level squares with $s\in(u,v)$, oriented exactly as in A119 by $(\rho,r)$ and residuals $(\delta_\rho(Y),\delta_\rho(H))$. Then
$$
                 \boxed{\eta D=\sigma E^++N^+(u)-N^+(v).}        \tag{2}
$$
In particular if the boundary has no triangle contact throughout the strip, a change in the number of roots with the other corner inside forces a level square. No assumption on other gaps is needed.

For a proof take $(\rho,r,s)$ in that order and impose $G=0$ with $\delta_\rho(Q)\ge0$. The round end contributes no roots. The degree of $(\Re G,\Im G,\delta_\rho(Q))$ equals the boundary degree of $G$ where the last coordinate is positive. This follows by orienting the regular zero curve of $G$ by its two normal rows followed by the tangent. Each positive crossing of the last coordinate starts a positive portion. Count the final boundary ends minus the initial ones, using a small regular perturbation as in A119 §1. Compactness and the cut conditions permit this argument even with nonsmooth boundary data.

The original curve contributes $-\sigma E^+$ because it is the lower radial end for the exterior and the upper end for the interior. The cuts give $N^+(v)-N^+(u)$, since $(\rho,r)$ is a positive complex chart on either side. At an interior square, replace $G$ by its numerator after clearing the denominator. In a local chart of the level the first coordinate eliminates $s$ in column three with positive sign, and the remaining rows are $-\delta_\rho(P),\delta_\rho(Q)$ up to positive factors. More explicitly, use the local inverse of the regular contour parametrization extended by the inward normal, subtract the two chart coordinates, and use its orientation-preserving derivative to identify the local degree. This works on a whole compact square set by using short clock differences in a uniform collar. Hence the degree is $-\eta D$, proving (2).

One can retain the four endpoint defects of A119 throughout (2). They are defined on the whole selected set, including $Q$ on the contour. In (1) and (2) one may also fix the lift of the triangle shape in the universal cover of $\mathbb C\setminus\{0,1\}$. Indeed $G+a$ omits these punctures and lifts on the disk times $I$. Count at one preimage of $a$. In local positive complex charts nothing changes, and the lifted map is holomorphic in $w$. For (1) use a disk coordinate of the universal cover. Only finitely many labels occur on compact sets of contacts.

## 3. A strict comparison without a clean cut

Partition the boundary contacts in $I$ into two relatively open and closed sets $A,B$. Let $d_A$ be the entry degree in $A$. If $\sigma d_A>0$, there are contacts with
$$
                           s_A<s_B .                             \tag{3}
$$
If $\sigma d_A<0$, there are contacts with $s_B<s_A$. Their starting times $r$ may differ. More precisely, a continuous path of **exact** triangles joins these two boundary contacts on levels strictly off the boundary at every intermediate time, with $s$ strictly increasing from the earlier end to the later one. Both contacts thus have the same triangle lift.

To see this, truncate $I$ beyond all disk hits at both ends. Regard $G$ as a function of $w,s$. Replace $w$ by $\lambda w$ for $0<\lambda<1$ tending to one and shift the target by a small constant tending to zero. Choose a common regular value for the smooth disk-cylinder map and its side restriction by Sard's theorem. Uniform approximation confines the boundary hits to disjoint neighborhoods of $A,B$ and preserves their degrees. No roots appear near either time end or at the disk center.

At each regular root the complex derivative in $w$ is nonzero, since otherwise the real rank would be at most one. Thus the compact regular zero set consists of arcs that are graphs over $s$, with two ends on the side of the cylinder. Indeed projection to $s$ has no critical points there, excluding circles. At an endpoint of a graph $w(s)$ the sign in $(r,s)$ is that of
$$
          \det(-\sigma i w,-w'(s))
                =-\sigma\operatorname{Re}(\bar w w'(s)).
$$
The omitted factors are positive. The lower end has sign $\sigma$, the upper end $-\sigma$. Arcs with both ends in the same set cancel on that set. A nonzero $d_A$ therefore forces a joining arc with the indicated direction.

Pass to a Hausdorff limit of these compact arcs along a subsequence. Each time slice of the limit is connected. Given two points on a slice, take approximating points on each arc and pass to a further limit of the subarcs between them. Monotonicity keeps the limit in that one slice. But each fixed-time zero set is totally disconnected. Interior roots are isolated since the center is not a root. Boundary roots contain no circular arc, since reflection across such an arc of zero values would force the function to vanish identically. Thus each nonempty slice is a singleton. The limit is the graph of a continuous function by compactness. Its endpoints are in disjoint sets, hence the times are strictly different. Stop at the first occurrence of the final set and start at the last occurrence of the initial set before that. The intervening graph lies in the open disk and misses zero, as required.

## 4. Two opposite orders on the same curve

Suppose the curve has no square at the chosen gap. Take $A$ to mean that the other corner $Q$ is strictly inside, and $B$ that it is strictly outside. The sets are relatively open and closed. If $d_A\ne0$, the graph of §3 passes through an actual square on a finite intermediate contour by the sign change of $\delta_\rho(Q)$. If $A$ is further restricted by the four angle defects, use all remaining contacts as $B$. The first loss of strict interior, starting at the end in $A$, still gives a square with those defects. Indeed while $Q$ stays inside the defects are constant.

Assume now global square exclusion. For each face $P$ and each of the two chronological intervals, the entry degree with $Q$ inside is independent of the gap and positive clock. Interpolate their real lifts and gaps. The two intervals cannot exchange contacts because collisions are impossible at a fixed nondegenerate chord, uniformly on compact gap bands. The inside test cannot change at a contact. These degrees are intrinsic.

By A119 (6) and (1) of that note, the sum for $P=Y$ over both intervals is odd. For $P=H$ the sum is its negative, by following the portion of the starting circle with both corners inside and counting its two kinds of ends. Choose for each face an interval whose degree has the sign of that face's total. There is one fixed choice of interval for each face, valid at **every** gap other than a quarter. For positive total on the $Y$ face, the forced orders of the two witness contacts in increasing $s$ are
$$
 \begin{array}{c|cc}
     &\text{exterior clock}&\text{every interior clock}\\\hline
 P=Y &\text{inside, outside}&\text{outside, inside}\\
 P=H &\text{outside, inside}&\text{inside, outside}
 \end{array}
$$
Here inside and outside describe $Q$. For negative total reverse all four entries. These are existence statements. Other pairs can have the opposite order.

Consequently a sufficient square test is the following. On one face, for **each** chronological interval, find an exterior gap and an interior gap where the same weak ordering separates all inside contacts from all outside contacts. Either weak ordering is allowed independently for the two intervals. Use nonquarter gaps. If any square is already present the conclusion holds. Otherwise in each interval the same weak ordering rules out one strict direction in both clocks, forcing its degree to vanish by (3). This contradicts the odd total.

The comparison of (3) uses no parity theorem. Only the last application needs oddness. The two orders refer to different boundary clocks and do not yet imply the open equality of [A81](route.md). The [exact tool](../THIRDTIME.md) checks the restricted identity on explicit strips of conformal levels.
