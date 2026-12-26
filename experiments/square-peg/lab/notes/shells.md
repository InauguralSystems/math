# A59 · A square from tests on outer annuli

Status: Proof draft

We use the outward passages of [A56](fiber.md) to force a square of positive size. The tests on each arc leave a central disk unrestricted. They need to hold only on a cover, and the centers of the disks can be off the curve.

## 1. Windows and conclusion

Let $p:\mathbb R/\mathbb Z\to\mathbb C$ be a positive Jordan traversal. Put
$$
 \kappa=\sqrt2-1.
$$
A window is a proper closed parameter interval $J=[l,r]$ with an interior split time $m$, a center $O$ and a radius $R>0$. Its endpoint images $H_-=p(l)$ and $H_+=p(r)$ lie on the circle of radius $R$ about $O$. The open interval maps strictly inside the disk, with $|p(m)-O|<\kappa R$.

On the two branches from $m$ toward $l$ and $r$, retain **all** visits at radii in $[\kappa R,R]$. Write $E_-,E_+$ for the respective sets of retained points. Use the following tests.

1. On each branch the retained radii are nondecreasing in order from the split toward the corresponding endpoint.
2. The two endpoint directions satisfy
$$
 \begin{aligned}
 (H_--O)\cdot(P-O)&\le0 &&(P\in E_+),\\
 (H_+-O)\cdot(P-O)&\le0 &&(P\in E_-).
 \end{aligned}                                                       \tag{1}
$$

**Claim.** If the interiors of such windows cover the parameter circle, there is an inscribed square in positive traversal order, distinguished in the sense of A56. For any finite subcover let $\tau$ be the smallest cyclic separation between distinct endpoint marks of its windows. Then some such square has side at least
$$
 \frac1{\sqrt2}\min_{\operatorname{dist}_{S^1}(s,t)\ge\tau}|p(s)-p(t)|>0 .   \tag{2}
$$
Here the distance on $S^1$ is the shorter separation in laps. There are at least three distinct marks, since with just two marks neither could lie in any window interior. Hence $\tau\le1/3$. The lower bound is positive by compactness and injectivity.

For example one may center each disk on a boundary point and take the two first hits moving away from that point. Neither the radius nor the order of directions in the open core of radius $\kappa R$ needs any control. The [polygon checker](../SHELLS.md) uses rational comparisons for both tests.

## 2. What a window excludes

Consider a forward interval from $A$ to $D$ contained in $J$, with at least one endpoint equal to the corresponding endpoint of $J$. We claim it cannot have the following configuration. There is a point $B$ strictly between the endpoints in time, and after $B$ and before $D$ there are hits $X,Y,Z$ of the suffix, with no order required between these three. In the original coordinates the two other corners are
$$
 B=A-i(D-A),\qquad C=D-i(D-A).
$$
In the normalization $A=0,D=1$ the hits have the forms
$$
 X=\rho(1-i),\qquad Y=1+t-i,\qquad Z=1-i(1+s),
 \qquad \rho>1,\quad t,s>0.                                          \tag{3}
$$
These are a diagonal hit and the two extreme directions of the far passage. In particular $C$ is strictly inside the triangle $B,D,X$. From now on write $q(P)=|P-O|$, using the same similarity on all positions and radii if we normalize. Thus $q(C)<R$.

If $A=H_-$ then $q(B)<R$ and $q(D)>\kappa R$. Indeed $B+iD=(1+i)A$ also holds after translating the center to zero. This gives $q(B)+q(D)\ge\sqrt2 R$. If $D=H_+$ then $q(A)>\kappa R$ by $C=(1-i)D+iA$ and $q(C)<R$. In this case the opposite-corner identity gives
$$
 q(B)^2-q(A)^2=q(C)^2-q(D)^2<0.                                    \tag{4}
$$
In particular at either type of endpoint contact, $q(B)<q(A)$ and both $A,D$ are retained.

**Crossing the split.** In the normalization of (3) write $O=u-iw$. Since $q(B)<q(A)$ we have $w>1/2$. Hence
$$
 (A-O)\cdot(D-O)=(u-1/2)^2+w^2-1/4>0.
$$
This contradicts (1) if the two endpoints are on opposite branches. Neither endpoint can be the split itself.

**Outgoing branch.** If the whole interval is after the split then $D=H_+$. Equation (4) violates the radius order from $A$ to $B$. Even if $B$ is in the core, continuity forces a retained point of smaller radius after $A$ since $q(A)>\kappa R$.

**Incoming branch.** If the whole interval is before the split then $A=H_-$. Since $q(D)>\kappa R$, all intervening points have radius at least $q(D)$ by the same continuity argument in reverse. In particular $B,Y,Z$ are retained and their radii are at least $q(D)$. We will put $O$ strictly inside the hull of $A,B,D,Y,Z$. This contradicts (1), which puts all five points in one closed half-plane through $O$.

In normalized coordinates $q(B)\ge q(D)$ gives $u\ge w>1/2$. From $q(Y),q(Z)\ge q(D)$ we get
$$
 t(2+t-2u)\ge 2w-1>0,\qquad s\ge2w-1.
$$
In particular $t>2(u-1)$. The point $C$ is interior to the hull, being in the open segment $BY$ with $D,Z$ on opposite sides. The hull also contains the whole square.

* If $u\le1$, then $O$ is inside the square or on the side $DC$ away from $D$, hence interior to the hull.
* If $u>1$ and $w\le1$, the segment $DY$ at ordinate $-w$ has abscissa $1+wt>u$. The point at abscissa 1 on this horizontal is already interior to the hull, proving the assertion.
* If $w>1$, then $(u-1)/t+(w-1)/s<1$. Thus $O$ is a convex combination of $C,Y,Z$ with positive coefficient on the interior point $C$.

This proves the exclusion.

## 3. A loop and the size estimate

Remove from the finite subcover any windows contained in others and suppress duplicates. Order the remaining intervals by their left endpoints, using lifts $[l_j,r_j]$ to the real line repeated periodically by integer translations. Their right endpoints increase strictly, since a failure would give containment. We also have $l_{j+1}<r_j$ since the interiors cover. Thus
$$
 l_j<l_{j+1}<r_j<r_{j+1}.
$$
In the strip of forward intervals form a path from $(l_j,r_j)$ to $(l_{j+1},r_j)$ to $(l_{j+1},r_{j+1})$ by moving one coordinate at a time. It descends to a winding-one loop of chords. Every interval on the loop lies in one of the windows and shares one of its endpoints. Each gap is in $[\tau,1-\tau]$ since the extreme gaps occur at pairs of distinct marks.

Suppose no distinguished square has two times at cyclic distance at least $\tau$. Then every distinguished square has all its parameters in one interval of length strictly below $\tau$. Indeed lift the other three times to within $\tau$ of the first. The spread is strictly less than $2\tau\le1-\tau$, so the cyclic distance condition on the extreme times makes the spread strictly less than $\tau$. Each orbit has exactly one labeling with forward span $A$ to $D$ below $\tau$. Its other labelings have span above $1-\tau$, since each omits just one of the three short gaps. Thus no distinguished square has span in the closed band of our loop.

For clarity, the mixed degree of A56 §4 is one modulo two on this whole band, even though the curve might have short distinguished squares. Along the smooth deformation tail used there, all distinguished squares on sufficiently close approximations still have their times in intervals shorter than $\tau$. Otherwise take a converging subsequence. A collision forces total collapse and containment in a short interval, while a noncollapsed limit is still distinguished by continuity of the four-point lift. Both cases contradict the choice. On a close approximation use the prism from a tiny gap to $1/2$. Exactly one labeling of each distinguished orbit occurs on the square face and the quotient count is odd. The mixed degree at $1/2$ thus passes to the given curve and continues over the band. Only distinguished square hits in that band would interfere with this continuation.

Pull back to the loop, deforming it to the standard gap-$1/2$ loop within the band. The mixed product calculation now forces a marked triangle of identity count $k_1=1$ somewhere on the loop. The passage argument of A56 gives all three hits (3) at that triangle, since no distinguished square occurs on the loop. This contradicts §2. Some distinguished square must therefore have two times separated by at least $\tau$. Its diameter is its side times $\sqrt2$, giving (2).

## 4. Relaxations

Keep (1). The incoming radial test can be dropped if no two points on $E_-$ give equal-length nonzero perpendicular vectors from $H_-$. Indeed in the incoming case $B,D$ are retained by the first-hit inequalities alone. Likewise the outgoing radial test can be dropped if no pair on $E_+$ gives a strictly obtuse angle at $H_+$. To see this, in the outgoing case $D=H_+$ we also have $q(X)>\kappa R$. From $X=A+\rho(1-i)(D-A)$ and the triangle inequality,
$$
 q(X)\ge \left(\sqrt2\rho-\sqrt{2\rho^2-2\rho+1}\right)R>\kappa R.
$$
The coefficient is strictly increasing for $\rho\ge1$ by differentiation. But $(A-D)\cdot(X-D)=-(\rho-1)|D-A|^2<0$, as excluded.

If these two angle tests are both satisfied with the **union** $E_-\cup E_+$ in place of the two separate sets, one can drop both radial tests and (1). The same inequalities now exclude even intervals crossing the split. These versions permit arbitrary backtracking on the retained portions subject to the stated pair tests.

There is also a limiting version for crossing the split. At a parameter take windows centered and split there along a sequence of radii decreasing to zero. Use the one-sided tests just proved, retaining a closed half-plane through $O$ for $E_-$ if using the incoming radius test. Instead of (1) suppose both retained portions fit in sectors about $O$ with apertures tending to zero and the angle between the two sectors bounded below by a positive constant. Then some window in the sequence excludes all the boundary contacts of §2 and may be used in §3.

Indeed, if crossing contacts persisted, center at $O$, scale by $R$ to the unit disk, and take limits along a subsequence. The two retained portions limit to subsets of two distinct rays at radii between $\kappa$ and 1. The points $A,D$ stay a positive distance apart, so $\rho$ is bounded and has a subsequential limit at least one. Use capital letters for limits as well.

If $A$ is a first hit and $B$ lies on its limiting ray, $D-A$ is perpendicular to that ray, impossible for another point of the unit disk. If $B$ lies on the ray of $D$, then $A$ lies on the circle of diameter $BD$, whose only possible unit point is its farther endpoint. This too is impossible. If $D$ is a first hit and $X$ lies on its limiting ray, $X-D$ is nonzero and radially inward. Its dot product with $A-D$ is positive, contradicting the limiting nonpositive dot product. If instead $X$ lies on the ray of $A$, then $D=A+(1+i)(X-A)/(2\rho)$ belongs to the disk of diameter $AX$. Again its only possible unit point is the farther endpoint, a contradiction.

## 5. Both endpoints must move

There is a related necessary condition on a family of contacts with (3). Let it be connected with gaps tending arbitrarily close to zero and with all its forward spans contained in a common proper parameter interval. Write $I_A,I_D$ for the closures of the start and end projections in those interval coordinates. These are intervals meeting at any limiting collapse time. Thus $I=I_A\cup I_D$ is an interval containing each entire span. For diameters measured on the images under $p$,
$$
 \min(\operatorname{diam}p(I_A),\operatorname{diam}p(I_D))
 \ \ge\ (\sqrt2-1)\operatorname{diam}p(I).                            \tag{5}
$$

Indeed put $K=\operatorname{conv}p(I)$ and $d=\operatorname{diam}K=\operatorname{diam}p(I)$. Both $B$ and $C$ lie in $K$ at every contact. To include all mixed pairs, augment the family for this calculation by a collapsed configuration at each parameter of $I_A$, putting all four points there. Then the set of resulting $D$ values is dense in $p(I)$ and all $A$ values remain in $p(I_A)$. For any two configurations
$$
 \sqrt2|D_1-D_2|\le |C_1-C_2|+|A_1-A_2|
 \le d+\operatorname{diam}p(I_A)
$$
by $C=(1-i)D+iA$. Taking the supremum gives the first bound. Use collapses at $I_D$ and $B=(1+i)A-iD$ for the other one. The two projections are also at Hausdorff distance at most the minimum width of $K$, since each contact square is in $K$ and its side cannot exceed any width.

These results give sufficient tests and restrictions on families. Existence of a qualifying cover has not been shown for arbitrary Jordan curves.
