# Closing the simultaneous tie for analytic cap ends

This supplement uses the notation and standing hypotheses of the critical spiral extension. Suppose \(a=\sqrt2 b\) and both cap ends admit injective real-analytic parametrizations extending across the endpoint in the parameter. The parametrizations may have vanishing derivative at the join. The rest of the cap only needs the assumptions of the extension. Then there is a compact isolated group of odd parity, even for higher-order tangency at both joins.

## 1. A scalar sign test at the endpoint

Take independent coordinates \(s,t\) for the two positions near \(A_0=z(a)\) and \(B_0=iqA_0=iz(b)\). For \(s,t\le0\) use \(A(s)=A_0 e^{gs}\), \(B(t)=B_0 e^{gt}\). On the positive sides use the corresponding cap parametrizations starting at their respective joins. In a small disk of the parameter plane define

\[
 D=(1-i)A+iB,\qquad C=(1+i)B-iA,\qquad H(s,t)=\chi(D).
\]

Use the lift \(\chi(w)=\arg w-c\log|w|\) equal to zero at \(D_0=qA_0\). The predicted \(D\) is near the interior of the exact first spiral and \(C\) is near zero. Thus \(H=0\) gives exactly the first incidence. The second requires \(C=0\), or \(\chi(C)=0\) or \(\pi/2\) modulo \(2\pi\). By injectivity and compactness of the traversal, sufficiently small neighborhoods of \(D_0\) and zero have no other possible curve pieces. The labels are fixed by disjoint corner neighborhoods and the unique outer vertex \(A\).

In the negative quadrant

\[
 D=qA(s)(2-e^{g(t-s)}),\qquad
 H=-c(1+c^2)(t-s)^2+O(|t-s|^3).
\]

Hence \(H\) is strictly negative there except on the diagonal \(s=t\). Furthermore \(H=C=0\) occurs locally only on that diagonal with \(s=t\le0\). Indeed \(C=0\) gives \(B=iqA\), \(D=qA\), so both \(A,B\) must lie on their exact spirals. The lifted phase deviations of the two positive cap germs are analytic, vanish at the joins and are not identically zero by maximality. They therefore have no further zeros in sufficiently small positive intervals.

## 2. Structure of the zero arcs

The function \(H\) is continuous and real analytic separately on each closed quadrant, with an analytic extension of each piece. No extension is identically zero. Otherwise on an open product of parameters the image of \((1-i)A(s)+iB(t)\) would lie in a regular spiral. Its two partial derivatives would be parallel throughout a smaller open product on which neither vanishes. Varying one parameter at a time forces both derivatives to have a fixed line direction. The image would contain a nontrivial straight segment, impossible on the spiral.

Apply the local real-analytic plane-curve branch theorem to the product of the four analytic extensions and the two coordinate functions. See Ghomi and Howard, [Lemma A.1](https://ghomi.math.gatech.edu/Papers/tc.pdf#page=26). Near zero its zero set consists of finitely many parametrized analytic half-branches, disjoint off zero after identifying coincident branches and shrinking the neighborhood. To see the latter separation, each nonconstant analytic half-branch has radial distance \(\rho(x)=x^j b(x)\) for \(x\ge0\), with \(b(0)>0\) analytic and \(j\ge1\). Reparametrization by \(\rho^{1/j}\) is analytic. Two branches written in a common fractional power of radius therefore agree or are disjoint for all small positive radii by the identity theorem. The coordinate axes in the product ensure quadrant membership is fixed on each half-branch. Restricting the actual quadrant function to each branch and applying the identity theorem again shows the true zero set of \(H\) is a union of some of these half-branches. Every sufficiently small centered circle meets each such branch once.

On each true zero half-branch other than the negative diagonal, \(C(x)\ne0\) for small positive \(x\). In its analytic parametrization \(C(x)=w x^m(1+O(x))\), where \(m\ge1,\ w\ne0\). A continuous argument gives

\[
 \chi(C(x))=\text{constant}-mc\log x+O(x),\qquad
 \frac{d}{dx}\chi(C(x))=-mc/x+O(1).
\]

The expansions follow from analytic factorization at zero. Each such arc therefore carries isolated spiral crossings accumulating only at the joint endpoint.

## 3. If positive values occur arbitrarily close

The zero half-branches divide a punctured disk into sectors of constant strict sign. The negative quadrant has negative values. If positive values occur arbitrarily close, a half-branch has opposite signs on its two sides. This cannot be the negative diagonal by the expansion in section 1.

Along that half-branch every sufficiently large multiple \(2\pi k\) is crossed at a single point by the preceding expansion. Near each such crossing, use a small rectangle straightening the smooth zero arc, with coordinates \(y\) transverse and \(x\) along it. The two residuals are \(H\) and the local lift \(\chi(C)-2\pi k\). The first vanishes exactly at \(y=0\) and changes sign. The second changes sign on that line at the chosen crossing. To compute parity, deform the second residual to its value at \(y=0\) while holding the first fixed, then deform the first to \(y\) or \(-y\) with the matching signs. Neither homotopy produces a boundary zero. The remaining one-dimensional crossing has odd parity. This argument also covers sign-changing arcs on a parameter axis without a smooth join.

The two-residual degree equals the square degree. The square equations first determine \(D,C\) from \(A,B\) by an invertible linear solve. Matching the two predicted corners to actual arm points eliminates their two radial variables, leaving exactly the phase equations. Both are smooth defining functions at these nonzero arm points. The order along the curve is cyclic, since \(C\) is on the first arm near zero, \(D\) further out on that arm, and \(A,B\) near the two separate joins. These are infinitely many isolated odd orbits.

## 4. If the residual is nonpositive throughout a neighborhood

Extra roots can accumulate on the endpoint even in this case. We include them in a compact group before computing parity.

Flatten both arms below a small radius \(\lambda\) as in section 1 of the spiral extension. The endpoint chart and \(H\) are unchanged, since \(A,B,D\) are bounded away from zero. The incidence condition on the small corner \(C\) may change. Choose a small disk \(U\) in the endpoint chart with \(H\le0\) everywhere on its closure. Pick its radius so the non-diagonal zero arcs do not give any square on \(\partial U\) for the original curve. This is possible by the finitely many branches and the isolated phase crossings. At the finitely many non-diagonal intersections with \(\partial U\) the radii \(|C|\) are strictly positive. Take \(\lambda_0\) smaller than all these radii, if any, and small enough to keep \(A,B,D\) unchanged on the chart. The same boundary exclusion holds throughout the clipping homotopy \(0\le\lambda\le\lambda_0\). The only boundary square is on the negative diagonal.

For each \(\lambda\) take the union of the exact central family \(\sqrt2\lambda\le R\le a\), \(R>0\), and **all** squares in the closed disk chart. This is locally isolated at noncollapsed members in the joint homotopy. The only boundary crossing of the chart belongs to the central family strictly inside the exact arms, where the lens classification applies in a neighborhood. The same classification isolates the central family away from the chart. The union is compact for each fixed positive clipping radius.

Use the radial twist from the extension, writing its angle as \(\delta p(r)\), \(p(r)=1/(1+r)\). For the chart the twisted first incidence residual becomes

\[
 D_\delta=(1-i)A e^{i\delta p(|A|)}+iB e^{i\delta p(|B|)},\qquad
 H_\delta=\chi(D_\delta)-\delta p(|D_\delta|).
\]

The last subtraction accounts for the twist of the exact first arm near \(D_0\). At the endpoint, \((1-i)A_0=2D_0\) and \(iB_0=-D_0\), so

\[
 \left.\frac{\partial H_\delta(0,0)}{\partial\delta}\right|_0
 =2[p(a)-p(a/\sqrt2)]<0.
\]

This derivative is continuous in all three variables, without requiring differentiability across the cap joins in \(s,t\). Choose the disk above small enough for a uniform strict negative derivative for all sufficiently small twists. Since \(H\le0\), the twist excludes **every** chart square, regardless of the small corner. Outside the chart, close to the remaining central family, the lens inequality of the spiral extension excludes all twisted zeros as before. Thus the union has parity zero for each fixed positive clipping radius.

The complementary cyclic squares have odd parity and stay compact along the homotopy. They cannot limit onto the isolated union, and the only possible collapses at the origin are already on the central family by the lens classification. The projection charts handle all other potential collapses as in section 1 of the extension. Transport to \(\lambda=0\) proves the claim.

This proves the tied case under the stated analytic germ assumption. Infinite flatness or infinitely many oscillations at a join could defeat the finite-branch argument.
