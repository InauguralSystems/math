# A25 · Signed returns on selected subarcs

Status: Proof draft

The end estimates of [A19](passages.md) and [A23](returncost.md) use integrals along returns to a vertical line. Overlapping regions can cancel. Here we retain this cancellation even when the sum of the individual areas is unbounded.

Use the same two separated Jordan passages $A,B$, strip height $H$, three tested slabs and gaps $d_i,D_i$ as A19, without the end graph assumption. At $x=x_-,x_+$ the two possible abscissa windows are
$$
 J_x^-=[x-D_x/2,x-d_x/2],\qquad J_x^+=[x+d_x/2,x+D_x/2].
$$

## Claim

For each passage $\gamma$ with horizontal coordinate $X$, select finitely many disjoint compact parameter intervals in the interior of its domain, on each of which $\gamma$ is Liouville regular with a chosen Liouville primitive $f$. For each window $J$, require that **all visits** $X^{-1}(J)$ on that passage lie in the interior of one of the selected intervals. Distinct windows may use the same interval. No regularity is assumed on the complementary pieces. For each such window put
$$
 S_\gamma(J)=\max\{|f(v)-f(u)|: X(u)=X(v)\in J\},
 \qquad E_x=\sum_{\gamma=A,B}\big(S_\gamma(J_x^-)+S_\gamma(J_x^+)\big).
$$
Here a Liouville primitive is a uniform limit of normalized integrals of $y\,dx$ along uniformly convergent $C^1$ embeddings, as in [Asano–Ike, Definition 1.5](https://arxiv.org/abs/2609.11598v3). The maximum exists since the visits lie in a compact interval with a continuous primitive. Then the two passages contain a square with two consecutive vertices on each and center abscissa between the two end tests if
$$
 d_0^2>\max_{x=x_-,x_+}(D_x^2+2E_x)
$$
or
$$
 D_0^2<\min_{x=x_-,x_+}(d_x^2-(D_x-d_x)^2-2E_x).
$$

This version keeps cancellations. The all-visits hypothesis applies only on the four windows on each passage. In particular the middle passage may have no continuous primitive. The signed test can succeed when every area bound of A23 is infinite, as in §3 below.

## 1. Approximating only the required portions

We give some details because arbitrary approximations outside the selected intervals need not control primitives. On each selected interval retain a smaller compact subinterval whose interior still contains all its assigned visits. Choose $C^1$ approximating embeddings on the original selected interval with positions and normalized primitives converging uniformly to the specified ones. Approximate each complementary arc by simple inscribed polygons by Asano–Ike Lemma 3.2. These also converge uniformly, including on the two exterior pieces which keep their original outer endpoints and have interiors strictly inside the vertical sides of the strip.

For each of the finitely many joins choose a small closed disk centered at its true join point. Choose the disks disjoint, strictly inside the two vertical sides, avoiding every nonincident piece and every retained smaller subinterval. Use approximations sufficiently close to be mutually disjoint outside the disks, possible by compactness and disjointness of the limiting images away from the joins. More explicitly, truncate the original pieces to the compact preimages of the complements of the concentric half-radius disks. Distinct truncated images are separated by a positive distance. Keep the uniform approximation error smaller than one third of that distance and than half the smallest radius. Endpoints at joins are now inside their disks. The arcs approximating the selected intervals stay strictly inside the vertical sides by their own compactness.

Cut each arriving arc at its first contact with the join disk and the departing arc at its last contact, and join the two distinct boundary points by a straight chord. The surgery can be done at all joins in order, since the preimages of shrinking disks on the respective limiting pieces shrink to their common join times by injectivity. Taking the approximation errors sufficiently small and the disks shrinking preserves this property for the approximations. Use the original parameters on retained pieces and linear interpolation in the intervening gap. The resulting embedded arcs converge uniformly, stay within a strip of height $H+o(1)$ centered on the horizontal axis, and agree with the original chosen approximations on the retained smaller intervals. Their normalized primitives converge there **up to separate additive constants**, which suffice for differences. Any differences coming from outside are immaterial.

For each fixed stitched arc its length is finite. If polygonal arcs are preferred, interpolate on a sufficiently fine simple inscribed partition. Such interpolations converge uniformly with length bounded by that of the fixed arc. Their primitives converge uniformly by integration by parts and the bounded variations, so we can arrange errors tending to zero on the retained intervals. The original lateral endpoints and strict side conditions are preserved by convexity. Keep the two passages disjoint by choosing the errors smaller than their positive mutual separation.

## 2. The end inequalities

Use these polygons in the end-critical-point argument of A23 §2, with their own strip heights and slab tests. In the absence of a required square on the limiting pair, sufficiently close polygons have no such square, by compactness and the uniform positive separation of the two passages. The new lower gaps have lower limits at least the old ones, and the upper gaps have upper limits at most the old ones. Thus the moving corner windows lie in shrinking neighborhoods of the original windows.

At any end critical configuration split each passage integral between its two specified corners into a complete crossing and a return on each side, exactly as in A23. The crossing estimate is unchanged. A return at a line of abscissa $s_n$ with $\operatorname{dist}(s_n,J)\to0$ has absolute integral at most $S_\gamma(J)+o(1)$ uniformly over its two endpoint times. Indeed, otherwise choose a subsequence of violating returns with $s_n$ and both times converging. Their limiting points have equal abscissa in $J$, so both times belong to the interior of the same retained interval. The normalized primitive differences there converge, proving the stated bound. If the polygonal end configuration comes from smoothing a fixed polygon first, take that smoothing limit as in A23 §2 before passing to these varying polygonal passages.

Consequently the upper and lower end-action inequalities in A23 (3) hold in the limit with the displayed $E_x$. The relative-degree conclusion of A19 §6, equivalently its consequence for polygonal end critical actions in A23 §2, contradicts either strict comparison. This proves the claim.

## 3. Example with infinite return costs at every offset

Use the construction in the appendix with $\epsilon=10^{-3}$ and translate independent copies into the two passages in the end slabs of the example below. Fix $H=8$, $l=-40$, $r=40$, and tests at $-20,0,20$. In the intervals $[-25,-15]$ and $[15,25]$, place one copy scaled by the similarity of factor 10 along each horizontal baseline of height $-1$ and $1$. Use the two passages of heights $-3,3$ on $[-4,4]$ and join the baselines and middle pieces by straight connectors in the remaining gaps, extending to the exterior sides at heights $-1,1$. The resulting arcs are disjoint inside the strip. The end tests have $d_x\ge1.98$ and $D_x\le2.02$, and the middle test has $d_0=6$. Every possible corner window is strictly inside its corresponding copy, with all visits there on an interior compact portion of that copy. The other portions of the passage have no visits to those abscissas.

Each $S_\gamma(J)$ is at most $2\epsilon\cdot10^2=.2$, because a vertical translation adds a constant times the horizontal displacement to the primitive, which cancels on a return. Thus $E_x\le.8$ and $36>2.02^2+1.6$. The signed test succeeds. Every exact-offset hull sum in those windows is infinite by the appendix. One may freely change the passages away from the windows within separated strips, even without Liouville regularity, provided the three slab inequalities and the placement of all visits remain as stated.

**Limitation.** The signed estimates require compatible local primitives on the portions carrying the relevant returns. They give no direct bound for passages without such local control.

## Appendix · A passage with large absolute sums on every vertical line

For every $0<\epsilon<1$ there is a Jordan passage $\gamma:[0,1]\to[0,1]\times[-\epsilon,\epsilon]$ from $(0,0)$ to $(1,0)$ with $0<X(t)<1$ in its interior, uniformly within $\epsilon$ of $(t,0)$. It is Liouville regular with a normalized primitive $f$ satisfying $\|f\|_\infty<\epsilon$. Nevertheless:

1. For **every** vertical line $X=s$, $0<s<1$, the supremum in A23 (1) is infinite even at zero tolerance and with only genuine individual excursions. The interiors of the counted intervals miss the line.
2. For almost every unit normal $u$, the same holds for **every** $s$ strictly between the minimum and maximum of $u\cdot\gamma$ on the arc. In particular it holds for almost every affine line meeting the passage.
3. With the shrinking tolerance used in A23 it holds for every single line meeting the image, including support lines. Thus even selecting a generic orientation or averaging over a small open interval of offsets cannot bound that cost for general Jordan passages.

This example concerns only the two ways of bounding end integrals. It makes no claim of square-freeness.

### 1. A modification in one disk

Take a disk of radius $R$ centered on an interior point of a simple polygonal arc where the portion inside the disk consists of two radial segments from boundary points through the center. The point may be a vertex, or the middle of a straight edge. No other part of the polygon meets the closed disk. Fix $.99<\kappa<1$ and any integer $n>0$. Replace the two segments by a simple polygonal path with the same endpoints and interior inside the open disk. We require the following robust property, simultaneously for all line directions:

> Every line at distance at most $\kappa R$ from the disk center has finitely many distinct excursions on the replacement with total convex hull area greater than $n$. The same holds for every parametrized path uniformly sufficiently close to the replacement.

In addition, for every prefix of the replacement the integral of $(y-c_y)\,dx$ has absolute value at most $25R^2$, where $c$ is the disk center. This bound is independent of the number of excursions.

Translate and rescale to the unit disk and measure angles from the outgoing radius. Let the incoming radius have angle $\alpha\in(0,2\pi)$. Fix
$$
 0<\chi<\min(10^{-4},(1-\kappa)/16)
$$
and take $0<\beta<\chi$ sufficiently small that $\beta<\alpha<2\pi-\beta$. On $[\beta,2\pi-\beta]$ choose a fine angle partition including $\alpha$, and approximate the unit circle by its linear interpolation in angle, with error below $\chi$ and gaps below $\pi/4$. Call the resulting polygonal path $P$. Its polar angle increases strictly, its length is at most $2\pi$ and all homothetic copies of it of distinct positive scales are disjoint.

Choose an even integer $N$ and radii $1>\rho_0>\cdots>\rho_N>1-\chi$. Enter radially at angle $\alpha$ down to $\rho_0$, follow $\rho_0P$ backwards to angle $\beta$, then go radially to the first track $\rho_1P$. Traverse the tracks $\rho_iP$, $1\le i\le N$, alternately forward and backwards, with short radial joins at their shared end directions. Finish from the inner endpoint at angle $\beta$ by a straight segment to the outgoing unit point at angle zero. The open final segment is in the unused sector $(0,\beta)$. Along with the strict angle ordering and the separated radii, this proves simplicity.

In physical coordinates centered on the disk, the full tracks contribute alternating terms $\pm R^2\rho_i^2 I$, where $I$ is the integral of the centered form on the base path in the chosen orientation of the axes, $|I|\le 2\pi$. Their partial sums have absolute value at most $2\pi R^2$ since the magnitudes decrease. An incomplete track costs at most $2\pi R^2$, the outer partial track at most $2\pi R^2$, and the initial radial segment, all radial joins and the final straight segment together cost at most $4R^2$. This proves the stated prefix bound.

To verify the robust property, allow a future uniform perturbation of size at most $\chi R$ on this time interval. Each track still comes within $4\chi R$ of every point of the radius-$R$ circle, including in the omitted sector. Its projection therefore takes values on both sides of every designated line. Group the tracks into consecutive disjoint triples. For a given line choose a unit normal $e$ so that the line has equation $e\cdot(z-c)=s$ with $s\le0$. The sector with angular distance at most $\pi/3$ from $e$ has length $2\pi/3$. Removing the gap around angle zero leaves, in $[\beta,2\pi-\beta]$, a component of length at least $(2\pi/3-2\beta)/2>\pi/4$. On the middle track of a triple take a subinterval of that sector of angular length $\pi/4$. It stays strictly on the positive side of the line, since the projection on the reference circle is at least $R/2$. Its two endpoints and angular midpoint span a triangle of area at least $R^2/100$. Indeed on the reference circle the area is $R^2\sin(\pi/8)(1-\cos(\pi/8))>.02R^2$, and moving the three vertices by at most $3\chi R$ changes the area by less than $.003R^2$ by the determinant formula.

The preceding and following tracks each meet the line. Use the last hit before this positive subinterval and the first hit after it. The resulting excursion lies inside the triple, and its hull contains the triangle. Distinct triples give disjoint interiors. Choosing $N$ so that $\lfloor N/3\rfloor R^2/100>n$ proves the property, including for the perturbed path. The number of required tracks is finite for each chosen disk.

### 2. Disk chains covering projected intervals

Start a stage with a simple polygonal passage having no horizontal edge. Retain arbitrarily short portions at the two global endpoints, each of diameter less than $2^{-n}$. Call the remaining middle polygon $P_*$, cutting the first and last edges in their interiors. We can choose $\kappa'<1$ sufficiently close to one that every edge direction $v$ satisfies $|v\cdot(1,0)|<\kappa'$ and the set of unit directions $u$ for which some unit edge direction has $|v\cdot u|\ge\kappa'$ has arc length less than $2^{-n}$. This uses finiteness of the edge set. Call the remaining directions good. Fix $\kappa$ strictly between $\max(.99,\kappa')$ and 1 and choose $\tau>0$ with $(1+\tau)\kappa'<\kappa$.

Make a finite collection of disjoint closed disks as in §1, all strictly inside $0<X<1$, of radii below any prescribed positive cap. First center small disks at all the interior vertices of $P_*$, small enough that they meet only their two incident edges in radial segments and leave positive edge lengths between disks. The projection of the replaced portion in each vertex disk differs from the projected center by at most $\kappa'R$ for every good direction.

Each remaining compact straight portion has length $l>0$. Choose a large integer $m$, split into $m$ equal pieces, and center a disk of radius $R=l/(2m(1+\tau))$ at the middle of each piece. Along that edge these disks are disjoint from each other and from the adjacent vertex disks. All other separations follow by choosing $m$ large enough, since the finitely many trimmed straight portions are mutually disjoint compact sets and avoid the nonincident edges and disks. At the outer cut ends the omitted parts of the adjacent edge lie along its straight continuation. For every good direction the entire projection of each equal piece is within $\kappa R$ of its disk center in that direction. Hence every line normal to a good direction and meeting $P_*$ lies within the designated range of at least one disk. The same collection works for all good directions.

### 3. The limiting Jordan passage

Begin with a very shallow two-edge tent over the horizontal interval, linear in time on each edge, with endpoint positions $(0,0),(1,0)$ and vertex at time $1/2$. At stage $n$ make the disk replacements on the polygon of the preceding stage, using the same time intervals for old and new pieces, and any piecewise affine increasing timing inside each replacement. The result is still a simple polygonal passage. The position changes by at most twice the radius cap.

The sup norm of the change in the normalized primitive is arbitrarily small as well. On any completed replacement the translation term $c_y\Delta x$ agrees at the two ends, and the original centered integral costs at most $2R^2$. Hence the net change is bounded by $27R^2$. For any prefix there is at most one additional unfinished disk, whose translation term changes by at most $2|c_y|R$. Since the removed polygonal pieces have lengths $2R$ and disjoint time interiors, the sum of their squared radii is at most the radius cap times half the length of the preceding polygon. Choose the cap small enough for the desired position and primitive tolerances **before** choosing the number of tracks in each disk.

If necessary perturb the finitely many interior polygon vertices slightly to avoid horizontal edges at the next stage. The perturbation can be made arbitrarily small in both position and normalized primitive since it concerns a fixed finite polygon. The initial and final endpoints remain fixed. Simplicity and interior strip containment persist for sufficiently small perturbations. Keep the perturbation below half the tolerance from §1 on each disk.

Choose all stage errors summably small, in both norms, so the tent and all changes together stay within the stated $\epsilon$ bounds. Also impose two tail conditions on position errors after each stage $n$. Keep their total smaller than the unused tolerance in §1 for every disk of stage $n$, and smaller than one third of the minimum separation on the current polygon of pairs with parameter gap at least $1/n$. This latter minimum is positive by compactness and simplicity. Impose the analogous bound using the minimum distance to the strip sides for parameters in $[1/n,1-1/n]$ when this interval is nonempty. Such choices are possible by taking each subsequent error smaller than a geometric fraction of the finitely many previous budgets.

The limiting arc is then injective and remains in the open strip except for its two prescribed endpoints. The primitives converge uniformly to a continuous limit. Rounding the simple polygons with vanishing position and primitive errors by Asano–Ike Lemma 2.5 gives the claimed Liouville regularity.

For every normal which is good at all sufficiently large stages, each offset interior to its limiting projection range is covered at all sufficiently large stages by §2, using uniform convergence and the short omitted ends. Section 1 gives return costs exceeding $n$ on the limiting path itself. The normal $(1,0)$ is always good, and the exceptional directional sets have summable measures, so almost every normal is eventually good. This proves assertions 1 and 2. For any line meeting the image and any prescribed tolerance, approximate its normal by an eventually good one and its offset by one interior to the new projection range. The projection extrema depend continuously on the normal, and the arc is noncollinear by the robust triangles. Compactness makes all contacts with the approximating line fall within the prescribed tolerance of the given one. This proves assertion 3.

[Exact signed return test for polygons](../SIGNED.md)
