# A positive measure of diameters with two rectangles on the original Jordan curve

Status: Proof draft

## 1. Statement and limits

**If a Jordan curve has no positive square, for every $d>0$ the set of diameters in $(0,d)$ admitting at least two geometrically distinct inscribed rectangles on the curve has positive Lebesgue measure.**

A diameter is the full length of either diagonal. The two four-point sets differ. They need not have different shapes. No hypothesis on length, smoothness or the location of the exceptional points is imposed. The set in question is measurable by compact exhaustion with lower bounds on the side lengths and the distance between the two four-point sets.

Thus to force a square it suffices that for some $d>0$ almost every diameter in $(0,d)$ has at most one rectangle. [L260](densepair.md) already gives density in an interval starting at zero. Here the positive measure assertion is for each interval **starting at zero**. The proof uses this in [L264](roughset.md). It does not give full measure, a uniform density, or a solution of the square peg problem.

## 2. One diameter

Assume square exclusion and almost everywhere uniqueness in $(0,d)$. Normalize the enclosed area to $\pi$ and adjust $d$. Choose a small open band as in [L261 §5](peakbands.md), using the sharp selectors of [L257](twoangles.md). Recall why we have a common positive angular reading throughout the band up to a null set. The gap $U-L$ must be constant by L257, and is strictly positive by [L256](sharpcompare.md). Strict decrease gives a common differentiability point with $-L'>0$ and just one geometric rectangle. The one-sided cluster intervals of L257 there must both be singletons. Thus on a neighborhood the negative derivatives are bounded below by a positive constant at differentiability points. At almost every diameter there the rectangle is unique with that opening. The hypotheses of L261 §5 apply.

By L264 the complement $K$ of the open set $G$ of local winding control is perfect and nowhere dense. Choose the two local clock products and a diameter $D$ as in [L265](levelslices.md) and [L266 §6](slicemean.md). Their choices allow all the preceding almost everywhere requirements simultaneously. Write
$$
                   r=D^2/4,\qquad p=-L'(r)=-U'(r)>0 .
$$
The unique rectangle has opening $p<\pi/2$. Each diagonal has one vertex in $K$ and one in $G$. Denote its two input and two output clock intervals in the clockwise acute convention by their diagonal groups, numbered $1$ and $2$. Either ordering of the two points of a single diagonal is allowed. In each product use the exceptional end first when defining the midpoint set $M_i$. The sets meet only at the unique midpoint $o$.

## 3. Moving the two midpoint sets

The compacta $M_1,M_2$ satisfy [L267](gatecross.md). In detail L265 gives nullity, the component classification and finiteness of large components. For a singleton at $o$, L266 excludes arbitrarily small circle components nearby. Each set has a compact totally disconnected part coming from first ends in $K$. Its complement in the plane is open and meets every nontrivial subarc of the principal component. Use those two open sets for the good neighborhoods of L267.

Choose a sequence of support disks $U_j$ about $o$ with radii tending to zero. We will also need a translated copy $U'_j$ disjoint from both midpoint sets, with closures of the two disks disjoint and both disks tending to $o$. Choose the auxiliary center first near $o$ outside the two compact null sets, then make both radii sufficiently small. Use L267 to obtain smooth area-preserving maps $h_{1j},h_{2j}$ supported in $U_j$. Either the moved sets are disjoint or all pairs
$$
           u\in M_1,\quad v\in M_2,\quad h_{1j}(u)=h_{2j}(v)    \tag{1}
$$
have $u,v$ in their respective single open rectangles of affine motion.

We make one extra choice inside that construction. At the prescribed good point on each principal arc, both recovered vertices are in $G$, by L265. Choose small open clock intervals about them with closures in controlled patches so that **all** subarcs of these intervals have absolute winding integral below $1/j$, and their physical diameters are below $1/j$. This is possible by the definition of $G$ in L260 §3. The inverse midpoint map is continuous on $M_i$. Thus we can take the prescribed neighborhood about the good point so small that every recovered pair there uses those intervals. Make this choice before choosing the straight parts of the cuts in L267. Hence in (1) all four vertices are in four corresponding prescribed small intervals. The intervals can depend on the stage.

## 4. A small Hamiltonian cost

Put $H_j=h_{2j}^{-1}h_{1j}$ on the midpoint plane. A generating Hamiltonian for this map need not have small cost just because the support shrinks. Use the commutator of [L223](localenergy.md). Let $\chi_j$ translate $U_j$ onto $U'_j$, using a linear Hamiltonian centered at $o$ cut off on a disk containing the swept region. Its absolute supremum tends to zero since both the translation and the size of the region tend to zero. Put
$$
                     T_j=H_j\chi_j H_j^{-1}\chi_j^{-1}.
$$
The first three factors are generated by conjugating the path of $\chi_j$ by $H_j$, with the same cost. Thus $T_j$ has generating paths with integrated absolute suprema tending to zero. Spatially it is $H_j$ on $U_j$, the conjugated inverse of $H_j$ on $U'_j$, and the identity elsewhere. In particular it converges uniformly to the identity. The equation $T_j u=v$ on $M_1\times M_2$ is exactly (1). The extra disk has no inputs and outside the two disks there was no intersection.

Lift this map to the physical product by keeping the half-difference fixed, as in [L263 §2](mixsteps.md), with a common cutoff in the half-difference outside the working range. Denote the lifted translation increment in the symmetric gauge by $b_j$. On the working range it depends only on the midpoint. If $u,u'$ are in the first affine rectangle inside $U_j$, and $v=T_j u$, $v'=T_j u'$ are in the second one, then
$$
                        b_j(u')-b_j(u)=o(1) .                   \tag{2}
$$
Indeed on $U_j$ the map is $h_{2j}^{-1}h_{1j}$. The differential of the increment is, up to sign, twice the difference of the pulled-back and original plane Liouville forms. On the connected disk this determines it up to one additive constant. Thus differences are obtained by subtracting the two separate affine-patch increments of L267 §1 evaluated at $u,u'$ and $v,v'$, with a factor of two. Their differences tend uniformly to zero as the support disks shrink. All the rectangles can be taken inside $U_j$. This uses no estimate for the absolute contact increment of an arbitrary disk map.

## 5. Choosing polygons after the maps

At fixed $j$ use the original four closed clock intervals. Test pairs of diagonals of **exact** length $D$ there whose midpoints obey $T_j u=v$. On the original curve these are precisely the solutions of (1), with recovered vertices. The corresponding solution set is compact. Thus on every sufficiently close polygon as a traversal, all solutions in these clock intervals still use the two affine rectangles and the four small clock intervals of §3. If there was no solution at this stage, absence persists. These assertions follow by taking limits at fixed $j$ and use the openness of all the requirements.

Take one such polygon at each stage using the contour approximation of L51 followed by sufficiently fine polygonal approximation as in L260 §7. Require the traversal errors to tend to zero. On the designated four small clock intervals all primitive differences tend uniformly to zero in the limit $j\to\infty$. Indeed we can first choose the intervals with a little room in slightly larger intervals having the same small bounds of §3. The endpoint correspondence errors of L51 can be made smaller than this room at each stage. Its winding comparison error and the interpolation error for the fixed contour can each be taken below $1/j$. The straight chord contribution tends uniformly to zero by the diameter bound. Use local clock lifts, or work modulo the polygon area.

If these polygons enclose areas $A_j\to\pi$, normalize them by dilation of factor $\lambda_j=\sqrt{\pi/A_j}\to1$. The physical equation still refers to the original length $D$. On the normalized polygons take $r_j=\lambda_j^2 r$ and conjugate the midpoint maps by the same dilation. This multiplies the generating Hamiltonians in rescaled coordinates and the differences in (2) by $\lambda_j^2$. All costs and convergence properties persist.

## 6. Two levels must agree

Use L263 (3) on this sequence at $r_j$ with $q=p/2$, for each of $C=L,U$. The angular set with zero adjoined at $r$ is $\{0,p\}$, so (1) of that result holds. We obtain two selections satisfying
$$
                    -B_j-r_j P_j+\lambda_j^2 b_j(u_j)
                            \longrightarrow C(r)\pmod\pi,       \tag{3}
$$
where $B_j$ is computed on the normalized polygon and $u_j$ is the input midpoint in original units. The output map preserves the half-difference. Thus both diagonals have length exactly $D$ in original units, with midpoints related by $T_j$.

Since the maps tend to the identity and the angles exceed $p/2$, every limit is a genuine rectangle at $D$ on the original curve. It is the unique one, so both openings tend to $p$. Since $p$ is positive and strictly below a right angle, the clockwise acute convention fixes the input diagonal unambiguously. Both solutions eventually lie in the prescribed four original clock intervals, up to simultaneous exchange of the two ends. In particular the disjoint alternative in §3 cannot occur infinitely often.

The small-interval conditions of §5 now give a difference tending to zero modulo $\pi$ between the two alternating primitives. The two angular terms also differ by a quantity tending to zero. Finally both solutions satisfy the hypotheses of (2), so their two translation increments approach one another. Equation (3) gives $L(r)=U(r)$ modulo $\pi$. Both lie strictly between zero and $\pi$, contradicting the positive gap of §2.

This proves the statement. The construction changes the approximations and the midpoint maps after the unique diameter is chosen. It does not show that two preassigned polygonal selections always have different limits.
