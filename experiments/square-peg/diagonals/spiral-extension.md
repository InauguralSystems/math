# A critical spiral with unequal arms

This is a conditional result about the local parity of inscribed squares. The curve already has a continuous family of squares shrinking to its tip. The point is to isolate a second group of solutions with odd parity away from that collapse.

## Hypotheses and result

Write

\[
 c=\frac{\pi}{2\log 2},\qquad g=1+ic,\qquad q=(1-i)/2,\qquad
 z(r)=\exp(g\log r)\ (r>0),\quad z(0)=0.
\]

A Jordan curve goes out on \(z([0,a])\), along a simple cap from \(z(a)\) to \(iz(b)\), and back along \(iz([0,b])\), with \(a,b>0\). Its only cap contacts with either arm are the specified endpoints. At every point except the origin assume a local strictly monotone linear projection along the curve, including at both joins. Assume the two exact spiral arcs are maximal, meaning the cap makes no initial continuation of either exact spiral at the corresponding join. If an arc continues, incorporate its exact continuation into the arm before applying the result.

Count squares once up to cyclic relabeling. We restrict to squares whose traversal order agrees with geometric boundary order in either orientation. This order condition is open and closed among noncollapsed solutions. Parity means the local count modulo two in an isolating region after a small transverse perturbation.

**Claim.** If \(a\ne\sqrt2 b\), the curve has a compact isolated group of odd parity. The tie \(a=\sqrt2 b\) is covered under additional conditions specified below. We use the planar estimate, arm classification, and local parity argument in the accompanying lens proof. All other computations are given here.

The critical family in geometric counterclockwise order is

\[
 A=z(R),\qquad B=iqA,\qquad C=0,\qquad D=qA,\qquad
 0<R\le \ell=\min(a,\sqrt2 b).
\]

Indeed \(qz(R)=z(R/\sqrt2)\). Call the first join active if \(a=\ell\), and the second active if \(\sqrt2 b=\ell\). For each join parameterize the cap locally by \(t\ge0\), starting at that join and moving away from it into the cap. Write these two subarcs as \(\beta_A,\beta_B\). Use continuous argument lifts such that the deviations

\[
 u(t)=\arg\beta_A(t)-c\log|\beta_A(t)|,\qquad
 v(t)=\arg\beta_B(t)-c\log|\beta_B(t)|-\pi/2
\]
both start at zero. These are separate local lifts.

There are two ways the claim can follow.

1. If every active join satisfies the sign condition \(u\le0\) at the first or \(v\ge0\) at the second throughout an initial interval, use the deformation in section 1.
2. If one active join reaches \(u>0\) or \(v<0\) arbitrarily close to its start, use the crossing in section 2 or 3 respectively. Only in the tie do we impose the additional radial condition in section 4 for this crossing.

Thus the two alternatives exhaust the unequal case. The crossing proof itself only needs a continuous simple cap avoiding the arms and the stated local conditions. It does not need the monotone projections on the rest of the curve.

## 1. Removing the local family from a parity count

At each active join choose a short initial cap interval ending at a point of strict sign. Such points occur arbitrarily near the join. Otherwise a zero phase interval, by continuity, radial injectivity on that spiral, and disjointness from the arm, would be an exact outward continuation. Choose the two intervals disjoint and short enough that the radii on them are near the respective endpoint radii. In particular the cut at the first join, if used, has all radii below \(\sqrt2 a\). We can also require any extended critical square below to have \(D\) in the interior of the first arm and any inactive join to stay strictly beyond the corresponding vertex.

Flatten the two arms near zero, for \(0<\lambda\le\lambda_0\), by replacing \(c\log r\) with \(c\log\max(r,\lambda)\) while retaining their relative quarter turn and their radial clocks. Take \(\lambda_0\) less than one tenth of both endpoint radii and the minimum cap radius. At \(\lambda=0\) keep the original curve. These are Jordan curves varying uniformly since the cap is outside the modified disk and a point moves by at most \(2\lambda\). For fixed positive \(\lambda\) the flattened curve is locally monotone even at the origin and clipping radii, so its full cyclic count is odd by the smoothing and parity argument in the lens proof.

Let \(K_\lambda\) include the critical family with \(\sqrt2\lambda\le R\le\ell\), \(R>0\), and **all recontacts** of the same formulas at \(R>\ell\) where \(A,B\) are on their respective arms or on the chosen short cap intervals. In all these formulas \(D\) is on the first arm. Maximality of a join does not exclude recontacts. Allowing them is necessary to close off the group. For example \(A\) on the first cap interval may equal \(z(R)\) again at isolated times or on a closed set. Neither cap cut point can belong to \(K_\lambda\), by strict sign.

### Isolation near each noncollapsed member

In a neighborhood of each such square in the homotopy, \(A\) is still the unique outer corner. The corners \(A,B\) stay on their indicated arm or permitted cap intervals and \(D\) stays on the first arm. The vertex \(A\) is above the clipping radius. Write \(\chi(w)=\arg w-c\log|w|\) near \(w=1\) with argument near zero. For a nearby solution put

\[
 X=1-iC/A,\qquad Y=1+iC/A,\qquad B=iq AX,\qquad D=q AY .
\]

Then \(X+Y=2\), \(|X|,|Y|\le\sqrt2\). Take phase lifts through the chosen member. Subtract the respective reference phases \(0,\pi/2,0\) for \(A,B,D\) and denote the deviations by \(e_A,e_B,e_D\). Because \(\chi(iq)=\pi/2\) and \(\chi(q)=0\) with compatible lifts,

\[
 \chi(X)=e_B-e_A,\qquad \chi(Y)=e_D-e_A.
\]

Here \(e_A=0\) on the first arm or \(u\le0\) on the cap. At an arm corner \(P=B,D\), its deviation is \(c\log(\max(|P|,\lambda)/|P|)\ge0\). On the second cap interval \(e_B=v\ge0\). Thus both lens phases are nonnegative. By the lens estimate \(X=Y=1\). It follows that \(C=0\) and all three deviations vanish. This forces \(R=|A|\ge\sqrt2\lambda\), and precisely the formulas defining \(K_\lambda\). This argument is local in parameter space, so other parts of the cap need no global radial restriction.

### Parity of this family at a fixed positive clipping radius

The set \(K_\lambda\) is compact for fixed \(\lambda>0\) and has an isolator by the preceding argument. Apply an arbitrarily small radial twist to the entire clipped curve, rotating every point of radius \(r\) by \(p(r)=\delta/(1+r)\) for \(\delta>0\). This is a plane homeomorphism and tends uniformly to the identity on the curve. Both phase differences above become strictly positive near \(K_\lambda\), since \(|B|,|D|<|A|\) and the twist is strictly decreasing. The lens estimate excludes such a square. More formally, any sequence of zeros in the closed isolator as \(\delta\downarrow0\) would converge along a subsequence to \(K_\lambda\), where the indicated arm or cap charts and inequalities apply. Hence the local parity of \(K_\lambda\) is zero. We only use the twist for a local degree computation, so no monotonicity condition on the twisted cap is needed.

### Passing to the original curve

The complementary cyclic squares have odd parity for each fixed \(\lambda>0\). They constitute a compact zero set in the joint homotopy including \(\lambda=0\). To check this, a noncollapsed limit cannot enter \(K_\lambda\) by the local isolation just proved. A collapsed limit away from the origin is excluded by a common strictly monotone projection chart. Such charts are fixed near the cap. At an arm point of positive radius, even at the clipping threshold, projection on its radial direction has positive derivative locally uniformly in nearby clipping parameters because the radial derivative projects to at least \(\cos\eta-c|\sin\eta|\) for small angular deviation \(\eta\). Four cyclic vertices in any such chart contradict equality of the sums of opposite projected vertices. At the origin, all sufficiently small squares with all vertices near zero lie on the two arms. The lens classification on their common initial radial range applies to the clipped phases, whose log-radius slopes are between \(0\) and \(c\). It forces \(A\) on the first arm, \(R\ge\sqrt2\lambda\) and precisely the critical formulas. These are already in \(K_\lambda\).

Consequently the complement stays away from every collision and is separated from the closure of the \(K_\lambda\) family in the homotopy. Local mod-two degree transports its odd parity to \(\lambda=0\). In particular the entire tip family can shrink to zero without consuming the odd count in this case.

## 2. First join, positive excursion

Set \(\kappa=c(1+c^2)>0\). For small \(d<0\) and real \(m\), put

\[
 A=e^{gm}\cosh(gd),\qquad B=iq e^{g(m+d)},\qquad
 C=i e^{gm}\sinh(gd),\qquad D=q e^{g(m-d)} .
\]

These are exact square formulas. To place \(C\) on the first arm require

\[
 \chi(i\sinh(gd))=2\pi k .
\]

With a continuous lift on the negative half-interval the left side is a constant minus \(c\log|d|\) plus \(O(d^2)\), with derivative \(-c/d+O(d)\). Consequently there are simple roots \(d_k\uparrow0\) for every sufficiently large integer \(k\). Their absolute ratios tend to \(1/16\). To place \(A\) on the cap, solve

\[
 m=\log|\beta_A(t)|-\log|\cosh(gd_k)|,\qquad
 u(t)=\chi(\cosh(gd_k))=\tfrac12\kappa d_k^2+O(d_k^4)=:\sigma_k>0 .
\]

When \(a<\sqrt2 b\), take a short interval from the join to a point with \(u>0\), keeping all radii sufficiently close to \(a\). For large \(k\), the other three vertices are in the interiors of the two exact arms for every crossing on that interval. Indeed \(|D|\to|\beta_A|/\sqrt2<a\), \(|B|\to|\beta_A|/\sqrt2<b\) uniformly with strict margins, and \(C\) is nonzero with radius tending uniformly to zero. The corner order along the curve agrees with the geometric cyclic order.

The residual \(u-\sigma_k\) has opposite endpoint signs. Its whole zero group has odd one-dimensional degree even for recrossings or level intervals. This degree is also the square orbit parity. To see this, use the two arm log radii of \(B,D\) as independent coordinates, equivalently \(m,d\). The square equations uniquely determine the predicted \(A,C\). Replace the two matching equations for each by log-radius and lifted phase differences, valid local coordinates away from zero. The radial equations solve for \(m\) and the first-arm radius of \(C\), the phase of \(C\) solves for \(d\) at a simple root, and the remaining scalar equation is the displayed cap crossing. Each elimination has local degree one modulo two. Restrict the lifts to a narrow band about the stipulated phase differences and \(d\) to a small isolating interval about \(d_k\). Compactness and endpoint signs keep the chosen solutions away from its boundary. The unique cap vertex fixes the labeling. Different \(k\) give disjoint groups by the different values of \(|B|/|D|=\exp(2d_k)\). This produces infinitely many isolated odd groups.

## 3. Second join, negative excursion

For small \(h<0\) write

\[
 A=z(R),\qquad
 D=q A e^{gh},\qquad B=iq A(2-e^{gh}),\qquad
 C=-i A(e^{gh}-1).
\]

These also satisfy the square equations identically. Put \(C\) on the first arm by taking a simple root \(h_k<0\) of \(\chi(-i(e^{gh}-1))=2\pi k\). The left side equals a constant minus \(c\log|h|\) plus \(O(h)\) with derivative \(-c/h+O(1)\), so the same limiting ratio \(1/16\) holds. To place \(B\) on the cap solve

\[
 R=\frac{\sqrt2|\beta_B(t)|}{|2-e^{gh_k}|},\qquad
 -v(t)=-\chi(2-e^{gh_k})=\kappa h_k^2+O(|h_k|^3)=:\tau_k>0 .
\]

The sign follows by expanding \(\log(2-e^{gh})=-gh-g^2 h^2+O(h^3)\). If \(\sqrt2 b<a\), the radii near this join give \(R<a\) uniformly and the other first-arm corners lie strictly inside that arm for large \(k\). A short interval ending at a point with \(v<0\) gives odd parity by the same endpoint argument. Here the independent arm coordinates are \(\log R,h\) from \(A,D\). The radial equations solve for \(\log R\) and the radius of \(C\), its phase determines \(h\), and the cap deviation is the remaining equation. The cap vertex again fixes the labeling. The ratio \(|D|/|A|=e^{h_k}/\sqrt2\) distinguishes the infinitely many groups.

## 4. Simultaneous end of both arms

If \(a=\sqrt2 b\), section 1 already handles initial \(u\le0\) and \(v\ge0\). For a crossing in section 2 or 3 only one extra strict inequality is needed. A sufficient condition is the following. Let \(F=u\) at the first join or \(F=-v\) at the second, with corresponding endpoint radius \(r_0=a\) or \(b\). Suppose there are initial intervals \(0\le t\le t_j\) with \(t_j\downarrow0\), such that

\[
 \rho_j=F(t_j)>0,\qquad
 \sup_{0\le t\le t_j}\max(0,\log(|\beta(t)|/r_0))=o(\sqrt{\rho_j}).
\]

This holds for an ordinary differentiable transverse exit with \(F'(0)>0\). For each sufficiently small \(\rho_j\), the corresponding target levels \(\sigma_k\) or \(\tau_k\) include one strictly between \(\rho_j/512\) and \(\rho_j\), since the ratio of successive levels tends to \(1/256\). Thus \(|d_k|\) or \(|h_k|\) is bounded above and below by positive constants times \(\sqrt{\rho_j}\). Use that level on the indicated interval and pass to a subsequence of distinct indices.

In section 2 the missing strict inequality is provided by

\[
 \log(|B|/b)=\log(|\beta_A|/a)+d_k-\log|\cosh(gd_k)|<0 .
\]

In section 3 it follows from

\[
 \log(R/a)=\log(|\beta_B|/b)-\log|2-e^{gh_k}|
 =\log(|\beta_B|/b)+h_k+O(h_k^2)<0 .
\]

Both estimates use the negative root branches. This proves the same odd-group result for these ties. When two tied joins leave the exact spirals tangentially, the angular change may be too small in comparison with the radial overshoot. Unless section 1 applies or one crossing satisfies the stated condition, this argument leaves that case undecided.

## 5. Combining this result with the lens criterion

Here the arms may start out much more general. Use the hypotheses of the lens proof, with unit outer radii and real phases \(f_1(t),f_2(t)\) in log radius \(t=\log r\), both Lipschitz with constant at most \(c\). Assume
\[
 \pi/2\le f_2(t)-f_1(t)\le\pi\quad(t\le0)
\]
and local strict monotonicity of a linear projection on a neighborhood of each point of the whole traversal except the tip, including the cap joins. Add the following endpoint hypothesis. At neither join does the cap start by following an outward continuation of a logarithmic spiral of slope \(+c\) or \(-c\) in log radius. This is automatic, for example, if the cap remains in the closed unit disk.

**Corollary.** Every such curve admits a compact isolated group of odd square parity in cyclic order.

Let \(m>0\) be the minimum cap radius and \(d=\log\sqrt2\), so \(cd=\pi/4\). If the lens criterion succeeds at any \(0<R<m\), its conclusion proves the corollary. Otherwise for every \(t<\log m\) we have
\[
 f_2(t-d)-f_1(t-d)=\pi/2,\qquad
 f_1(t)-f_1(t-d)=cd
 \quad\text{or}\quad f_2(t)-f_2(t-d)=-cd,
\]
where the gap condition is required in both alternatives. In particular the gap is identically \(\pi/2\) on \(t<\log m-d\). Consider the intervals \([t-d,t]\) fully inside that half-line. The two increments on each such interval are identical because the phase gap is constant. Thus the common increment is either \(cd\) or \(-cd\). Saturation of a Lipschitz bound on an interval forces exact affinity throughout it, by applying the bound separately on both sides of any intermediate point. Intervals with overlapping interiors must have the same slope. Chaining these intervals proves that both phases have the same fixed slope on the entire half-line.

If the common slope is negative, reflect in the real axis and interchange arm names, replacing the lifts by \(-f_2,-f_1\). The gap condition persists. A rotation now normalizes the core to \(f_1(t)=ct,\ f_2(t)=ct+\pi/2\). Take the maximal initial exact spiral arcs in the full curve, of radii \(a,b\) as in the extension. By the endpoint hypothesis, \(0<a,b\le1\). For any \(t\le\log a\), choose \(s<t\) inside the core. Then
\[
 ct+\pi/2=f_1(t)+\pi/2\le f_2(t)
 \le f_2(s)+c(t-s)=ct+\pi/2.
\]
Equality throughout implies \(b\ge a\). The cap for the new exact arms consists of the rest of the original curve between these two maximal endpoints. It inherits simplicity, avoidance of the arms, and local monotonicity. Since \(a<\sqrt2 b\), the unequal case applies and proves the claim.

The extra endpoint hypothesis is sufficient. If an outward continuation occurs, the same reasoning still finds the critical core. One may take maximal exact arms in the full curve and use the unequal case or the tied cases above whenever their respective hypotheses hold. The accompanying analytic-tie supplement treats simultaneous analytic departures.

## Scope

The deformation and crossing arguments are direct deductions. The parity background is given in [Matschke, On the Square Peg Problem and Its Relatives, sections 2.2–2.3](https://arxiv.org/pdf/1001.0186#page=5) and [Hugelmeyer, Inscribed Squares and Relation Avoiding Paths, Proposition 1](https://arxiv.org/pdf/2301.01340#page=5). These results do not establish the isolated-group assertion for arbitrary Jordan curves.
