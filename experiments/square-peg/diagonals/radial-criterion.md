# A reference point and two diagonals

## What this measures

Let \(\gamma\) be a simple closed plane curve traversed counterclockwise. Fix an interior point \(O\) and translate it to zero. All angles below are modulo \(2\pi\). We count geometric squares once, by identifying the four cyclic choices of starting vertex in **geometric** counterclockwise order. The traversal order of the four vertices on the curve is unrestricted.

Write \(x\) for the center of a square and \(r>0\) for its circumradius. We study the group

\[
\mathcal S_O=\{\text{inscribed squares with } |x|<r\}.
\]

This uses the open circumdisk. Whether the square itself contains \(O\) is a different condition. If no inscribed square has \(|x|=r\), the group is isolated away from collapse. Its parity means local degree modulo two, equivalently the number of nearby solutions modulo two after a sufficiently small transverse perturbation. A continuum of squares may have odd or even parity.

The following results use an interior reference point and directions in the plane. They are invariant under increasing reparametrizations of the curve.

## 1. The exact event on the boundary

Consider a square with \(|x|=r\) and no vertex at the origin. Write \(x=r e^{i\psi}\). Of the four center-to-vertex vectors, exactly one has argument strictly between \(\psi\) and \(\psi+\pi/2\). An endpoint direction would put one of the vertices at zero. Call the unique vertex \(A\) and write

\[
v=A-x=r e^{i(\psi+2\eta)},\qquad 0<\eta<\pi/4,\qquad
\theta=\psi+\eta.
\]

Take \(B=x+iv\), \(C=x-v\), \(D=x-iv\). Direct expansion gives the following angles and radii.

| Vertex | Argument | Radius |
| --- | --- | --- |
| A | θ | a = 2r cos η |
| B | θ + π/4 | b = 2r cos(η + π/4) |
| C | θ − π/2 | c = 2r sin η |
| D | θ − π/4 | d = 2r sin(η + π/4) |

Both diagonals have endpoints on perpendicular rays from the origin. Define \([z]_+=\max(z,0)\) and

\[
P=[a/c-1]_+[d/b-1]_+-2,\qquad Q=a^2+c^2-d^2-b^2.
\]

On the indicated four rays the exact square condition is \(P=Q=0\). Indeed, \(a/c=\cot\eta\) and \(d/b=\tan(\eta+\pi/4)\), whose excesses above one have product two. The two diagonals have the same diameter \(2r\).

Conversely, \(P=0\) implies \(a/c>1\) and \(d/b=(a/c+1)/(a/c-1)\). Recover \(\eta=\arctan(c/a)\), \(r=\sqrt{a^2+c^2}/2\), and \(\psi=\theta-\eta\). Then \(Q=0\) fixes the same radius for the other diagonal. This recovers all four rows in the table. The choice of \(A\) ensures that each boundary square is counted **once**.

## 2. A sufficient test on arbitrary Jordan curves

Let \(R(\phi)\) and \(m(\phi)\) be the largest and smallest radii at which the ray with angle \(\phi\) meets the curve. Every ray meets it, by interiority. These extrema exist and are positive. No continuity of these functions is assumed.

If for every \(\theta\)

\[
\left[\frac{R(\theta)}{m(\theta-\pi/2)}-1\right]_+
\left[\frac{R(\theta-\pi/4)}{m(\theta+\pi/4)}-1\right]_+ < 2,
\tag{1}
\]

then \(\mathcal S_O\) is an isolated group of odd parity. Every member has side at least \(\sqrt 2\,\mathrm{dist}(O,\gamma)\). A simpler sufficient test requires every ordered pair of points on perpendicular rays to have radius ratio strictly below \(1+\sqrt 2\).

**Proof.** The table above rules out boundary squares. Move each point radially toward radius one by replacing its radius \(s\) with \(s^{1-\lambda}\), for \(0\le\lambda\le1\). The rays are fixed, and each positive excess of a ratio above one decreases or stays constant. Hence the separating boundary stays free of squares. At the end the traversal lies on the unit circle and has winding one. An angular lift linearly interpolates this traversal to the ordinary once-around circle. The radii are all one during this second deformation.

The use of a boundary separating the solutions requires a uniform bound away from collapse. When \(|x|\le r\), one of the four radius vectors points within \(\pi/4\) of the direction toward the origin, with the case \(x=0\) immediate. The corresponding vertex has squared distance at most

\[
r^2+|x|^2-\sqrt{2}\,r|x|\le r^2.
\]

Thus \(r\) is at least the smallest radius of any curve point at that stage. The minimum through the homotopy is positive. Since the family is uniformly continuous on the compact parameter domain, distinct corners of these squares have uniformly separated traversal times. The local degree therefore cannot escape to the diagonal. The details of the parity argument and circle value appear in section 5.

**Controls.** A radial graph with period \(\pi/2\) has both ratios equal to one regardless of its radial range. The product test also accepts an arbitrary outward bump on a unit circle supported in an angular interval shorter than \(\pi/4\). Both numerator rays cannot lie inside the bump. One individual radius ratio can be arbitrarily large.

The strict threshold has a boundary example. Pick a continuous positive radial graph equal to one except for two disjoint narrow peaks at \(0\) and \(-\pi/4\), each attaining \(1+\sqrt2\). The product never exceeds two. At \(\theta=0\) it equals two and \(Q=0\), so a square lies exactly on the separating boundary. This prevents replacing the strict sign by a weak one in the claim that the boundary is clear.

## 3. Exact winding for a radial graph

For \(\gamma(\phi)=\rho(\phi)e^{i\phi}\) with continuous positive \(\rho\), use the table's four angles to form

\[
(a,b,c,d)=
\big(\rho(\theta),\rho(\theta+\pi/4),\rho(\theta-\pi/2),\rho(\theta-\pi/4)\big),
\qquad Z(\theta)=P+iQ.
\]

A zero gives a square explicitly by section 1. Otherwise

\[
\boxed{\ \mathrm{parity}(\mathcal S_O)=1+\mathrm{wind}(Z,0)\pmod 2.\ }
\tag{2}
\]

To see why, deform the circle to the given graph through positive radial functions. Parity can change only at a square with \(|x|=r\). These events are precisely zeros of \(Z(\theta,\lambda)\) on the parameter cylinder. Each regular event contributes once. The number of such events modulo two is the difference of the winding numbers of its two boundary loops modulo two. The unit circle has \(Z=-2\) and parity one. Section 5 justifies the event count, including nontransverse and continuous cases.

## 4. Controls with nonzero winding

Set \(\delta=\pi/32\) and

\[
h(s)=\max\{1-\mathrm{dist}(s,2\pi\mathbb Z)/\delta,0\}.
\]

For a set \(J\subseteq\{0,\pi\}\) take

\[
\rho(\theta)=1+2\sum_{j\in J}
\big[h(\theta-j)+h(\theta-j+\pi/4-\delta/4)\big].
\]

A positive real ray crossing or a zero requires \(P\ge0\) and \(Q=0\), in particular \(a>c\ge1\) and \(d>b\ge1\). Thus both numerator rays must meet open peak supports. The centers and support widths force \(\theta\) near some \(j\in J\), with \(s=\theta-j\) in \((-3\delta/4,\delta)\). There

\[
b=c=1,\qquad a=1+2h(s),\qquad d=1+2h(s-\delta/4).
\]

The only equality \(a=d\) in this overlap is \(s=\delta/8\). The sign of \(Q=a^2-d^2\) changes from negative to positive there and \(P=4(7/8)^2-2=17/16>0\). Hence the loop has no zero and has exactly one upward positive real ray crossing per \(j\).

| Peak pairs | Winding | Parity of the chosen group |
| --- | --- | --- |
| None | 0 | Odd |
| At 0 | 1 | Even |
| At 0 and π | 2 | Odd |

These are exact counts. The last two curves violate (1), and both have a largest-to-smallest radial ratio of three. In all cases a square with its vertices on the unit circle at angles \(\pi/8+j\pi/2\), \(0\le j<4\), survives untouched by the peaks. Here its circumradius is one and its side is \(\sqrt2\). The even outcome therefore coexists with actual squares.

## 5. Parity proof and extension to many points on each ray

The following gives an intrinsic version for any simple closed curve. It also supplies the transversality details used earlier.

Let \(A,B,C,D\) denote the values of the traversal at four labeled times. On the four-time torus define the torus-valued angular residual

\[
U=(\arg B-\arg A-\pi/4,\ \arg C-\arg A+\pi/2,\ \arg D-\arg A+\pi/4).
\]

Use \((a,b,c,d)=(|A|,|B|,|C|,|D|)\) in \(P,Q\). Since the four prescribed ray directions are distinct, no times coincide on \(U^{-1}(0)\). Just as before, \(U=0\) and \(P=Q=0\) give the exact boundary event. For a generic smooth traversal, \(L=U^{-1}(0)\) is a compact one-dimensional manifold. If there is no boundary event, the formula is

\[
\mathrm{parity}(\mathcal S_O)
=1+\sum_{K\text{ component of } L}
\mathrm{wind}\big((P+iQ)|_K,0\big)\pmod2.
\tag{3}
\]

Either orientation on each component gives the same parity. For a radial graph, \(L\) consists of exactly the single loop in section 3.

**How to read (3) for continuous curves.** When there is no boundary square, the simultaneous residual \((U,P,Q)\) stays a positive distance from zero by compactness. Replace the traversal by a sufficiently close smooth one, transverse to the angular constraint. Compute the sum there. Two sufficiently close choices are joined by a small homotopy avoiding the simultaneous zero. After making the homotopy transverse to \(U=0\), the preimage is a surface with the two angular preimages as boundary. The circle-valued map \((P+iQ)/|P+iQ|\) on this surface has total boundary degree zero modulo two. Thus the sum is well defined. The same argument works under small changes of \(O\) for which the simultaneous zero stays absent.

**Why each event contributes once.** In the space of four plane points, noncollapsed counterclockwise squares form a smooth submanifold of real codimension four. For instance, they are parametrized by \((x,v)\), where the four vertices are \(x+i^jv\), \(0\le j<4\), \(v\ne0\). The additional condition \(|x|^2-|v|^2=0\) is regular there because \(x\ne0\) on that boundary. For the representative singled out in section 1, the same boundary submanifold is locally defined by \(U=0,P=Q=0\). The three angular constraints have rank three. In the positive radial variables the map to

\[
(a/c,\ d/b,\ a^2+c^2,\ d^2+b^2)
\]

is a smooth coordinate change with a smooth inverse. At \(P=Q=0\) the first two coordinates exceed one. Consequently the positive part introduces no nonsmoothness there, and the last two equations have independent derivatives. The two descriptions have precisely the same regular crossings. Restriction to the unique sector avoids a spurious factor of four.

**Transport of the count.** A degree-one loop avoiding zero is homotopic to the ordinary circle through loops avoiding zero, by interpolating log radius and lifted angle. The intermediate loops may cross themselves. Use a nearby noncircular ellipse for a transverse starting point. Perturb the smooth homotopy to be transverse to the square, angular and boundary-square submanifolds above, with transverse endpoints. This is an application of parametric transversality. At four distinct times, independent variations of the four plane values are realized by bump functions with disjoint time supports. In the radial graph calculation, independent variations at four distinct angles suffice for the two radial conditions. The uniform lower bound in section 2 keeps the selected solutions away from collisions. The angular preimage also stays away from collisions because the four angles are distinct and radii are bounded below.

In the quotient by cyclic relabeling, the squares with \(|x|\le r\) along this homotopy form a compact one-manifold. The boundary consists of the endpoint counts and the transverse events \(|x|=r\). The total number of boundary points is even. Independently, on the compact surface \(U=0\) in four times and one homotopy parameter, the number of zeros of \(P+iQ\) is the sum of the endpoint winding numbers modulo two. This follows by deleting disks around the regular zeros and counting degrees on the remaining boundary. This proves (3) for smooth generic endpoints. Uniform approximation and local degree invariance on an isolating neighborhood pass it to continuous endpoints. In particular, a sequence of squares from the selected group cannot escape that neighborhood under arbitrarily small perturbations. A converging subsequence would give a selected square of the original curve, by the lower bound on radius and the absence of boundary events.

**Starting parity.** An ellipse close to the unit circle has winding sum zero because (1) holds. Its only inscribed square is centered at the origin. Indeed the inverse affine map to the circle sends any such square to a parallelogram on the circle, necessarily centered at zero. Write the ellipse equation as \(y^TMy=1\), with distinct positive eigenvalues. Subtracting opposite vertex equations forces \(x=0\) by two independent linear constraints. For the unit diagonal vector \(e\), the remaining equations fix the radius and require \(e^TMe=(ie)^TM(ie)\). The difference is a nonzero constant times the cosine of twice the diagonal angle in principal coordinates. Its simple zeros give a single transverse orbit modulo quarter turns. Thus the initial parity is one.

## 6. Limits of the winding test

The winding test is exact for the specified group whenever its boundary is clear. We have no proof that every Jordan curve has an interior reference point with both a clear boundary and an even total winding. A boundary event itself gives a square but need not certify a persistent group. An odd winding gives even group parity, leaving its cardinality undecided. A full proof must address those cases or establish the existence of a suitable choice of reference point.

The background method of local parity under perturbation appears in Benjamin Matschke, [On the Square Peg Problem and Its Relatives, lemma 2.5](https://arxiv.org/pdf/1001.0186#page=5). The radial tests and controls here are direct deductions. No priority claim is made.

## 7. Central symmetry and an obstruction to isolation

Suppose the reference point is a center of symmetry of the Jordan curve, so that the translated curve satisfies \(-\gamma=\gamma\) as a subset of the plane. It is enough to assume here that the symmetry center is interior, as in the earlier sections. Inversion through the center sends a square with center \(x\) to one with center \(-x\).

**Fixed-axis theorem.** Every compact isolated group of inscribed squares that is invariant under this inversion and contains all centered squares has odd parity. In particular, for any \(t>0\), if no square satisfies \(|x|=tr\), the group with \(|x|<tr\) has odd parity. This applies to arbitrary continuous centrally symmetric Jordan curves and requires neither a radial graph nor convexity.

### Spatial formulation of local parity

Parameterize the geometric squares by

\[
(x,r,\theta),\qquad v=r e^{i\theta},\qquad
x\in\mathbb C,\quad r>0,\quad \theta\pmod{\pi/2}.
\]

Use signed distance \(f\), negative inside the Jordan curve. The four entries of the residual are

\[
a_j=f(x+i^jv),\qquad j=0,1,2,3.
\]

Increasing a representative of \(\theta\) by \(\pi/2\) cyclically shifts the entries by one. Thus they define a section of a real vector bundle of rank four over a four-dimensional base. Here a section can be viewed as a list of four real functions on angular charts with the stated transition rule. Its zeros are precisely the unlabeled inscribed squares.

The spatial local degree modulo two agrees with the four-time local degree used in the report. For a smooth regular embedding and transverse solutions, both counts enumerate the same orbits. More precisely, the product of four copies of the curve and the four-dimensional manifold of geometric squares in the eight-dimensional space of ordered vertices meet transversely exactly when either formulation is regular. The square equations give independent normal coordinates to the square manifold, while the four signed distances give independent normal coordinates to the product of the curves. Each orbit contributes one after quotienting by cyclic relabeling.

For a continuous Jordan traversal, use generic smooth embeddings uniformly close on the original time circle. Such approximations may be obtained by simple polygonal approximation followed by rounding and a small generic perturbation. They need not preserve the symmetry for this comparison. Signed distances converge uniformly. Indeed unsigned distances change by at most the uniform displacement, and the inside or outside sign is unchanged for points farther away than that displacement by homotopy of winding numbers. At points in the remaining thin band both distances are small.

The two solution spaces on the original curve correspond homeomorphically, by the continuous inverse of its parametrization on the curve. Choose isolating neighborhoods of the same compact group in the two formulations, each with compact closure away from collapse. For sufficiently close approximations the neighborhoods count the same solutions. Otherwise, a subsequence of disputed solutions converges in both descriptions, since in either neighborhood their limiting size is positive. The limit in the closed neighborhood belongs to the chosen group and hence is interior to the corresponding neighborhood in the other description. This is a contradiction. Local degree invariance under small perturbations proves equality. The same reasoning shows that the fixed-axis calculation below computes the desired four-time parity even though its perturbations of sections need not be curves.

### Counting the fixed zeros

Under inversion, spatial coordinates transform by \((x,r,\theta)\mapsto(-x,r,\theta)\), and the residual entries shift by two since \(f(-y)=f(y)\). The fixed base is \(x=0\). Split the entries into their two opposite-pair averages and their two opposite-pair half-differences. Under inversion the averages remain fixed and the differences change sign. On the fixed base the latter vanish, and the two averages are

\[
(f(v),f(iv)).
\]

A quarter turn interchanges these two entries. At small radius both are negative and at large radius both are positive. On a closed radial interval \([r_-,r_+]\) with these endpoint signs, their total degree modulo two is one. Choose \(r_-<r_0<r_+\) and \(0<\varepsilon<\min(r_0-r_-,r_+-r_0)\). Interpolate the pair linearly to

\[
(r-r_0+\varepsilon\cos 2\theta,\quad
 r-r_0-\varepsilon\cos 2\theta).
\]

The interchange rule is preserved and neither endpoint can acquire a zero. The displayed model has exactly one transverse zero modulo quarter turns. This proves odd parity on the fixed base and, in particular, existence of centered squares.

### Passing from the fixed base to the full group

Take an invariant isolating neighborhood with compact closure. Intersecting an isolator with its inverted copy suffices. Its fixed portion contains all centered zeros, so excision gives the fixed degree just computed. Perturb the averages slightly on this fixed portion to be smooth and transverse, keeping the isolating boundary free of zeros. They now have finitely many zeros of odd total count. A perturbation supported near the fixed base extends equivariantly to the full neighborhood by using a cutoff in \(|x|\). One can first approximate the full section by a smooth equivariant section there by smoothing in bundle charts and averaging with the involution. All of this is done sufficiently close to keep the boundary clear.

At each of the finitely many remaining fixed zeros, choose a local angular chart. The derivatives of the averages in fixed directions are already invertible. The normal variable \(x\) and the two half-differences both change sign. Add to the half-differences a small linear function of \(x\) times an invariant bump function, making the normal derivative invertible. Such an adjustment exists because invertible real two-by-two matrices are dense. Symmetry makes the two mixed derivative blocks vanish on the fixed base. Each fixed zero therefore becomes a transverse zero in all four dimensions. No global choice of angular chart for this step is required.

There is now a neighborhood of the fixed base in the compact isolator with no other zeros. On its complement the involution acts freely. Perturb to transversality there using paired disjoint charts, or equivalently on the free quotient, leaving the fixed zeros unchanged. All off-axis zeros occur in pairs. The full local degree modulo two is consequently one.

For the threshold claim, points with \(|x|\le tr\) satisfy \(\mathrm{dist}(O,\gamma)\le|x|+r\le(t+1)r\). Thus collapse is impossible in the selected group. The clear boundary makes it isolated, and inversion preserves it.

### What a failure of odd isolation would force

All square centers and radii are bounded. Take the closure of the geometric zero set in a compact box of centers, radii and angles allowing \(r=0\), and identify the entire zero-radius face to one point \(\ast\). Include that point even when no sequence degenerates. The result is a compact metric space consisting of the exact noncollapsed squares and \(\ast\). Its set of centered squares is compact and stays away from \(\ast\).

If the component of \(\ast\) misses all centered squares, there is an open-and-closed subset containing the centered squares and avoiding \(\ast\). Indeed components in a compact Hausdorff space equal quasi-components. Separate each centered square from \(\ast\) by such a set and take a finite union by compactness. Intersect with the inverted copy. The resulting invariant set is a compact isolated group away from collapse. The theorem makes it odd.

Therefore, if no isolated odd group exists on a centrally symmetric curve, a single connected compact set in this compactification must contain both a centered square and the collapse point. This need not be a path. The continuous function \(|x|/(|x|+r)\), extended by one at \(\ast\), takes all values between zero and one there. Continuity at collapse follows from \(|x|+r\ge\mathrm{dist}(O,\gamma)>0\). Every positive ratio \(|x|/r\) would occur. The converse is not established. Neither the obstruction nor the fixed-axis theorem proves the general isolated-group conjecture.
