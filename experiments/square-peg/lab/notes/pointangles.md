# One point with a local rectangle test at positive scales

Status: Proof draft

**Scope of the local obstruction.** [L246](spiralpairs.md) gives a square-free open arc passing these tests at every small scale. [L250](cancelturns.md) also retains a bounded alternating turn. Both completed curves have a square elsewhere.

## 1. Statement

Suppose $\gamma$ is a positive period-one Jordan traversal without a square. Its trace $\Gamma$ is null and we normalize open area to $\pi$. Use the action $C$ of [L236](realdiam.md), $a=C(0)$ and $\Theta=\pi/2$. Let
$$
         E=\{0<r<r_0:C'(r)\text{ exists and }p(r)=-C'(r)>0\}.
$$
Here $r_0$ is small enough for [L243](samecomponent.md). By strict decrease and absolute continuity, $E$ has positive measure in every open subinterval. Write
$$
     b(r)=-C(r)-rp(r),\qquad d_P(x,y)=\inf_{k\in\mathbb Z}|x-y-kP|.
$$

**Claim.** There is a single clock $t_*$ with this property. In the interior of every proper closed clock interval $I$ about $t_*$ and at arbitrarily small positive scales, the following test holds for a **positive measure** of $r\in E$. More precisely every $(0,l)$ with $l>0$ contains a compact set $S$ of such $r$ of positive measure, with $p$ bounded away from zero and $\Theta$ on $S$.

* For each $r\in S$ a component $D_r$ of the exact labeled rectangles with squared half-diagonal $r$ and angle $p(r)$ has all four vertex projections in $\gamma(\operatorname{int} I)$. It can be taken to be the component of L243, including its four-loop property.
* Fix such an $r$, **any** neighborhood of $D_r\times\{p(r)\}$ in tuple and angle space and any $\epsilon>0$. There is $\delta>0$ such that the following holds on **every simple polygonal arc** $\eta$ with $\|\eta-\gamma\|_{C^0(I)}<\delta$. For every $|d_1|+|d_2|<\delta$ and even for every period $P$ with $|P-\pi|<\delta$, there are four distinct points on this arc and an angle in the given neighborhood satisfying
$$
 \begin{split}
 m&=(X+Z)/2,\quad v=(X-Z)/2,\qquad
 W=m+e^{-i\beta}v+d_1,\quad Y=m-e^{-i\beta}v+d_2,\\
 B&=f_\eta(W)+f_\eta(Y)-f_\eta(X)-f_\eta(Z),\qquad
                  d_P(B,P b(r)/\pi)<\epsilon ,                  \tag{1}
 \end{split}
$$
  where $f_\eta$ is any **real** primitive of $(x\,dy-y\,dx)/2$ on $\eta$.
* If the neighborhood condition is replaced by $\big||v|^2-r\big|<\epsilon$, $|\beta-p(r)|<\epsilon$, one $\delta$ works for all $r\in S$.

The period in (1) is just a test number on an open arc. No area condition, admissibility bound on smaller arcs or choice of closing path is imposed. Taking $P=\pi$, for sufficiently small $r$ and $\epsilon$ this forces $|B|>a/2$ since $0<a\le\pi/2$ and $b(r)\to-a$. The fixed positive limiting diameter distinguishes this test from following shrinking squares on successive approximations in [L212](localdefect.md). The angle here can be far below $\pi/2$.

## 2. Localization by two dense sets of contacts

For **any** Jordan curve and any clock mesh $\rho>0$, all sufficiently small genuine rectangles can be partitioned into finitely many relatively clopen sets, each with **all four clocks** contained in an interval of length $<\rho$. One partition works across all sufficiently small positive diameters and all positive angles up to the square angle. In particular the clock diameters of the vertex sets of connected components tend uniformly to zero as the upper diameter bound tends to zero.

Indeed choose two finite clock nets of gaps below $\rho/4$, one consisting of contacts with open interior disks and the other with open exterior disks. Both types are dense by taking points of the relevant complementary domain approaching any given boundary point and then nearest boundary points. Let $R>0$ be the least radius in the two finite lists.

Use the labels $A,M,B$ of [L242 §2](localangles.md#2-two-cuts-for-the-middle-point) in short clock order and its long-arc reading $\Delta$ about $M$. Make the short arc have clock length less than $\min(1/4,\rho/4)$ and physical diameter less than $R$ by the uniform continuity argument there. At an interior contact in the first list, $|\Delta|\le\pi/2$ is impossible by L242. At an exterior contact in the second list this principal reading is **necessary**. Indeed the short arc has argument change of absolute value less than $\pi$ about the exterior disk center. The full turn is zero there, so the long arc also has change of absolute value less than $\pi$. If the reading at the contact were nonprincipal, its magnitude would be at least $3\pi/2$. By continuity the change about a point strictly between the contact and center would equal $\pi$ or $-\pi$. As in L242, this places the unique nearest boundary point strictly inside the disk of diameter $AB$, impossible for the third vertex of a rectangle.

Split by clock order and principal versus nonprincipal reading. In the principal class, $M$ must stay in a gap of the interior net on each connected set. In the other class use the exterior net. The choices of gap give a finite relatively clopen partition, and enlarging the gap by $\rho/4$ on each end contains all the clocks. This proves the localization independently of square exclusion.

## 3. A period chosen away from the arc

Suppose a component $D_r$ of L243 has its four projections inside $\gamma(\operatorname{int}I)$. We prove (1) by a sequential argument at this fixed $r$. A failure would give polygonal arcs $\eta_n\to\gamma|_I$, errors tending to zero and periods $P_n\to\pi$ missing the same neighborhood and tolerance.

Choose a closed subinterval $I'$ of $\operatorname{int}I$ with all four compact clock projections in its interior. Complete $\eta_n$ to simple closed polygons converging as positive traversals to $\gamma$, preserving $\eta_n$ exactly on $I'$. To do this take two cut clocks between the respective ends of $I'$ and $I$. Use a simple polygonal approximation of the complementary arc extended a little past the two cuts, for instance by restricting a global polygonal approximation. Join at the two cuts by the first-intersection or trimmed-segment construction of [L212 §3](localdefect.md#3-joining-finitely-many-different-choices). The cuts need no area bound here. The trimmed parts shrink into the cuts by injectivity, so $I'$ is untouched. Denote the polygonal domains by $\Omega_n$. Their indicators converge almost everywhere to that of the original domain $\Omega$ by winding and null trace, and they are uniformly bounded in a fixed disk.

We may prescribe the total area of the completed polygon to be **exactly** $P_n$, retaining $I'$. Here are details to avoid multiplying an unbounded primitive by an uncontrolled area error. Choose a ball meeting the trace and with closure disjoint from $\gamma(I')$. Both $\Omega$ and the exterior have positive area there. There is a smooth compactly supported vector field $V$ in this ball with
$$
                 \int_\Omega \operatorname{div}V\ne0 .
$$
Otherwise the indicator has zero distributional gradient there and is constant almost everywhere on the ball, as seen by local smoothing. Use instead a continuous piecewise affine compactly supported field with the same inequality, by affine interpolation on a fine regular triangular mesh. Its support stays inside the ball and the gradients converge uniformly off the mesh edges by the Taylor bound for the smooth field. Fix this field and call it $V$.

For small real $q$ the map $\mathrm{id}+qV$ is a homeomorphism by the Lipschitz bound and contraction for the inverse, and maps polygons to polygons. Its image of $\Omega_n$ has area
$$
  |\Omega_n|+q\int_{\Omega_n}\operatorname{div}V+
                    q^2\int_{\Omega_n}\det DV .
$$
The linear coefficient tends to a nonzero number and the quadratic coefficients stay bounded. By continuity some $q_n\to0$ gives area $P_n$, since $|\Omega_n|\to\pi$. These maps preserve the original polygonal arc on $I'$ for late $n$ by separation.

Normalize the completed polygons by dilation $\lambda_n=\sqrt{\pi/P_n}$. Apply L243 with errors $\lambda_n d_{i,n}$, shrinking the neighborhood of $D_r\times\{p(r)\}$ and phase tolerance to zero sufficiently slowly along the sequence. This is possible by the fixed-neighborhood assertion for each member of a countable decreasing basis. The four clocks lie in $I'$ eventually by uniform convergence, compactness and injectivity. Undo the dilation. The equations are linear in the spatial points and errors, and the normalized alternating primitive is exactly $\lambda_n^2 B$ modulo $\pi$, since one common additive constant cancels. Thus
$$
           d_{P_n}(B,P_n b(r)/\pi)
                  =\lambda_n^{-2}d_\pi(\lambda_n^2 B,b(r))\to0 .
$$
The tuples eventually lie in the originally requested neighborhood, a contradiction. This proves the second assertion in §1.

## 4. A single clock and positive measure

For each $n$ choose $l_n<1/n$ so small that §2 gives clock intervals of length below $1/(10n)$ for components at $0<r<l_n$. Take $l_n<r_0$. In $(l_n/2,l_n)$ choose a positive-measure compact set $E_n\subset E$ on which $p$ is continuous and bounded away from $0,\Theta$. This is possible by strict drop, measurability, inner regularity, Lusin's theorem and the exclusion of $\Theta$ in L238.

Cover the clock circle by finitely many closed intervals of length at most $1/n$ so that every interval of length below $1/(10n)$ fits in one. For large $n$ these are proper intervals. For each such interval $J$ consider those $r\in E_n$ admitting a **nonempty compact connected subset** of the exact fiber with both properties of L243 and all projections in $\gamma(J)$. **These subsets are closed in $E_n$.** For a convergent sequence take a Hausdorff converging subsequence of the nonempty compact connected witnesses in $\Gamma^4$. The limit is connected, still projects inside $\gamma(J)$ and lies in the exact fiber at the limiting parameters by continuity. This limit set itself has both properties of L243. Indeed, inside a prescribed neighborhood take a smaller one with closure inside it. One sufficiently late witness times its angle lies inside the smaller one, with phase target within half the prescribed tolerance by continuity of $C,p$. Apply its tests with the remaining half tolerance. This proves closedness for the stated subsets. The connected limit need not itself be a whole component.

These closed sets cover $E_n$ by L243 and §2. Choose a $J_n$ giving a closed set $S_n$ of positive measure. For each $r\in S_n$ a full component containing the witnessing subset works and lies within the $1/(10n)$ enlargement of $J_n$ in clock coordinates by §2. Take any subsequential limit $t_*$ of the midpoints of $J_n$. For $I,l$ as in §1 choose one sufficiently late member of this subsequence so that the enlarged interval lies inside $\operatorname{int}I$ and $l_n<l$. Use $S=S_n$.

Finally, if the uniform assertion of §1 failed, take failing arcs, errors and periods approaching the prescribed limits with failing scales in $S$ converging to $r\in S$ after extraction. Use §3 at $r$ with a neighborhood giving both parameter tolerances at less than half the requested size, and half the phase tolerance. Since $p,C$ are continuous on $S$ and $P$ stays bounded, these solutions give the required inequalities also at the failing scales for late terms, a contradiction.

## 5. A sufficient local obstruction

Consequently it would suffice to show that around **every** clock one can choose a proper interval and a small upper scale bound such that for almost every smaller positive scale and every positive angle below $\Theta$, (1) with $|B|>a/2$ fails for some fixed parameter tolerance on arbitrarily close polygonal arcs and arbitrarily small errors. Here use only the angle and scale conditions in (1) and the absolute lower bound in place of its phase inequality. The tolerance can depend on the scale and angle. The arcs may also depend on them.

The selected scales need not form an interval or a fixed fraction of each band. The argument gives neither a common angle bound down to zero nor a square. In particular, localization alone is compatible with all the selected components accumulating at one end of a sequence of separate twisted pieces as in [L239](actiontower.md).
