## What is counted

Take just one arm of the proposed double spiral, in units where its first turn starts at radius one. Time is measured in turns.

\[
z(t)=t^{-1/2}\exp(2\pi i t),\qquad t\ge 1.
\]

A square means four distinct vertices on the curve. The edges may leave the enclosed region. We give the vertices names A, B, C, D in counterclockwise geometric order, starting with the one reached earliest on this arm. The visit order along the arm is a separate observable.

**Proposed quantitative result.** For every positive multiple N of 50, the portion from \(N/2\) through \(3.02N\) contains at least \(2(3N/50)^3\) distinct squares. In the specific cells defined below each integer triple gives exactly two, both transverse. The other cells were not counted. Each of the two branches has a separate stability argument under continuous perturbation. This is a draft deduction, with no claim of priority or peer review.

| N | Time interval | Integer triples | Squares guaranteed |
|---:|---:|---:|---:|
| 50 | 25 to 151 | 27 | 54 |
| 100 | 50 to 302 | 216 | 432 |
| 500 | 250 to 1,510 | 27,000 | 54,000 |
| 1,000 | 500 to 3,020 | 216,000 | 432,000 |

The different time intervals overlap. Do not sum the rows. At fixed N the side lengths of the two certified classes obey

\[
 .75 < \ell_-\sqrt N < 1.85,\qquad
 .085 < \ell_+\sqrt N < .48 .
\]

The minus sign refers to the opposite vertex having negative real coordinate after normalizing A to 1. Other squares could fill the gap between these classes. At N = 50 at least 27 squares have side greater than 0.106. This single finite interval is enough to prevent total loss of size in uniformly close approximations of an embedding containing it.

## How the four variables separate

For the exact spiral set \(t_1=Nu\), where \(1/2\le u\le2\). Put \(t_j=t_1+k_j+e_j\) for \(j=2,3,4\). The three k's are integers. In the exact calculation \(0\le e_j\le1\). Use

\[
 .30N\le k_2,k_4<.36N,\qquad .96N\le k_3<1.02N .
\]

Write \((a,b,c)=(k+e)/N\) componentwise in the order 2, 3, 4. Divide every vertex by the complex number \(z(t_1)\). The first becomes 1. Put \(s_j=|z(t_j)/z(t_1)|^2\). Every square satisfies the necessary identity

\[
 G=1+s_3-s_2-s_4=0 .
\]

This follows by expanding the squared distances of opposite vertices about the square center. It leaves the following two possible completions.

\[
 y=(s_2-s_4)/2,\quad x=\pm\sqrt{s_3-y^2},\quad C=x+iy,
\]
\[
 B=(1+C+i(1-C))/2,\qquad D=(1+C-i(1-C))/2.
\]

Indeed the two predicted squared lengths are \((1+s_3)/2\pm y\). Therefore they match exactly when G vanishes. The three remaining constraints are agreement of the polar angles of B, C, D with the actual relative angles. This is the squared-radius and phase construction used in Jandhyala's preprint, specialized here to squares and explicit ranges.

## Uniform bounds and an allowance for error

The estimates also work for a continuous perturbed arm

\[
 Z(t)=r(t)\exp(2\pi i(t+\psi(t))),\quad
 |t r(t)^2-1|\le .005,\qquad |\psi(t)|\le .05 .
\]

Here r is positive and ψ is a continuous real phase error in turns. Use the same normalization with Z in place of z. For the perturbed minus branch take the original cube \([0,1]^3\). For the perturbed plus branch take the shifted cube \([-.25,.25]^3\). This avoids cutting the positive branch at phase zero. The exact count in the original unshifted cells is proved separately below.

In either cube \(a,c\in[.295,.36]\) and \(b\in[.955,1.02]\), since \(N\ge50\). Write \(q_j=t_j r(t_j)^2\). For instance \(s_3=(q_3/q_1)u/(u+b)\). Keeping the common denominator when taking signs gives

\[
 \left.q_1G\right|_{u=.5}\ \ge\
 .995(1+.5/1.52)-1.005(1/.795)=46847/805600>0 ,
\]
\[
 \left.q_1G\right|_{u=2}\ \le\
 1.005(1+2/2.955)-.995(4/2.36)=-2877/2324600<0 .
\]

Everywhere in the box the ratios are bounded by substituting the endpoints in the same formulas. In particular

\[
 .575<s_2,s_4<.881,\quad .325<s_3<.684,\quad
 |y|<.153,\qquad .549<|x|<.828 .
\]

The predicted B and D have real parts \((1+x\pm y)/2\) and imaginary parts \((y\pm(1-x))/2\). Both real parts are positive. B has positive imaginary part and D has negative imaginary part. For negative x, both absolute imaginary parts exceed .698 and real parts are less than .302. For positive x, both real parts exceed .698 and absolute imaginary parts are less than .302. Also \(|y/x|<.153/.549\). These inequalities put the predicted directions within .10 turn of \((.25,.5,.75)\) for negative x and within .10 turn of \((0,0,0)\) for positive x. Use continuous angle representatives on those intervals, denoted by \(p_j\).

In coordinates \((u,e_2,e_3,e_4)\) solve the four equations

\[
 -G=0,\qquad e_j+\psi(t_j)-\psi(t_1)-p_j=0
 \quad (j=2,3,4).
\]

The first component is strictly negative on its lower face and positive on its upper face. Each other component has those signs on its corresponding faces because the relative phase error is at most .10 turn. The same signs hold on the shifted cube for the plus branch. In each box the map has degree one modulo two. Straight interpolation to the coordinates minus their box midpoints preserves the face signs. In particular there is a zero in the interior. It gives a genuine square by the completion identities.

**Why the local square parity matches.** Restrict to the chosen sign of the real part of the actual third normalized vertex, and the relevant angular representatives. On true squares that real part has magnitude above .549. There is no sign-boundary zero. The bounds just proved preclude any other integer shift in the angular equations on these boxes for the chosen branch. Locally, normalized squared radii and phases are six smooth coordinates for the three nonzero complex points. The last three residuals have identity derivative in the phase coordinates in this ambient space. G has a nonzero derivative in the radial coordinates. These four equations and the usual four real square equations thus define the same regular submanifold near a zero. Their local intersection counts agree modulo two, by choosing a common transverse perturbation of the map to the ambient space. This also follows by a small uniform smoothing inside the isolator. The claim concerns a compact group of solutions. Individual roots can become nonisolated on a continuous perturbation.

**Why the count is geometric.** The first vertex is strictly earliest and C is latest among the four. For an injective arm these two are uniquely identifiable from the geometric square. The positive rotation fixes the labels B and D. Within either sign branch the interiors of distinct offset boxes are disjoint, and the branches have opposite signs of x. Thus these are distinct geometric squares. For a noninjective Z this argument only guarantees distinct time tuples. The side formula \(\ell=|Z(t_1)|\,|1-C|/\sqrt2\) gives the stated bounds. On the minus branch use \(1-x\le |1-C|\le1+|C|\) and \(|C|=\sqrt{s_3}<.828\). On the plus branch use \(|1-C|^2=(1-x)^2+y^2\).

A displacement of at most \(.001/\sqrt N\) uniformly on the interval suffices. The unperturbed radius is greater than \(.5/\sqrt N\), so the relative complex error is below .002. Both squared-radius and phase requirements follow. A continuous strictly decreasing interpolation with \(r(k)=k^{-1/2}\) at the integers, with angle exactly t in turns, also passes for \(N\ge400\). On \([k,k+1]\) the ratio \(t r(t)^2\) lies between \(k/(k+1)\) and \((k+1)/k\). Samples alone place no such restriction on arbitrary excursions between the sample times.

## Exactly two solutions per original cell

Return to the exact arm, with all three fractions in \([0,1]\). The constraint \(G=0\) reduces to

\[
 P=(b-a-c)u^2-2acu-abc=0 .
\]

Indeed \(P=-(u+a)(u+b)(u+c)G\). The leading coefficient is at least .24. There is exactly one positive root, strictly between .5 and 2 by the face signs. It is

\[
 u=\frac{ac+\sqrt{a^2c^2+(b-a-c)abc}}{b-a-c}.
\]

After substituting u, the remaining problem is a fixed point in the three fractions. Map them to the three angles predicted by the given sign. For negative x the predicted angles are already in the interior of the original cube. For positive x use the smaller closed box

\[
 0\le e_2\le .10,\qquad .90\le e_4\le1,\qquad
 e_3\in\begin{cases}
 [0,.10]& k_2\le k_4,\\
 [.90,1]& k_2>k_4 .
 \end{cases}
\]

In the first case \(t_2<t_4\), so \(y>0\). In the second case \(t_2\ge t_4\), so \(y\le0\), with the argument of a positive real C interpreted as 1. Equality cannot hold at a fixed point since the predictions put \(e_2>0\) and \(e_4<1\). These boxes contain every possible fixed point for the given sign in the original cell. In particular no solution is lost by choosing representatives of the angles.

**Contraction bound.** Use the maximum norm on the three fractions. All derivative norms below are row sums or the corresponding induced operator norms. On the original cells \(a,c\in[.30,.36]\), \(b\in[.96,1.02]\). At the root,

\[
 P_u=2\sqrt{a^2c^2+(b-a-c)abc}>.339,\qquad
 |P_a|+|P_b|+|P_c|<16 .
\]

The second inequality follows by bounding each of \(|P_a|,|P_c|\) by \(4+2(.36)(2)+1.02(.36)\) and \(|P_b|=|u^2-ac|\) by 4. Thus u has derivative norm less than \(48/N\). For \(s=u/(u+d)\), its u derivative is at most \(1/(4u)\le .5\), and its d derivative in absolute value is at most \(1/u\le2\). Each s therefore has derivative norm at most \(26/N\). The same holds for y, and the bound for x is

\[
 \frac{26+2(.153)26}{2(.549)N}<32/N .
\]

For a unit input change the complex differential of C has magnitude less than \(42/N\). The corresponding magnitudes for B and D are smaller by a factor \(\sqrt2\). Since G is now zero, all three moduli exceed .56. The derivative bound in turns for the fixed point map is below \(42/(2\pi\cdot .56N)<13/N<1\).

Each sign has a unique fixed point. Both are transverse. The scalar equation has a simple root in u and the derivative of the remaining fixed point residual is invertible by the contraction bound. The normalized polar equations are regular defining equations for squares as explained above. The change from times to the four variables is invertible. Thus these are also transverse roots of the ordinary square equations. Each contributes one modulo two. Their union has even parity.

The perturbation boxes for the positive branch were shifted from the original ones. The robust count therefore does not assert two roots per original integer cell for every perturbation. A shifted box can follow a square past an integer boundary.

## Computational cross-check

A Python implementation used 14 updates of the angle map. It then recalculated all four original points directly from the four times and tested

\[
 \frac{\max(|A+C-B-D|,\ |i(B-A)-(D-A)|)}{|B-A|}.
\]

For N = 1,000 the maximum across the two branches was below \(2.74\times10^{-11}\). The computed sides ran from about .004228 to .009230 for the smaller branch and .033163 to .043030 for the larger one. All returned times were checked against the original integer cells. Moving the second vertex by .001 turn in a single row caused the check to reject each batch. The program verifies only the designated cells. Numerical residuals do not prove existence or completeness. The rational bounds in the separate checker verify the scalar inequalities used in the proof.

## Implication for collapse

For this spiral the primitive of \(y\,dx\) changes by

\[
 \int_1^T y\,dx=\tfrac12[xy]_1^T-\pi\log T .
\]

The endpoint term stays bounded. Asano and Ike's follow-up shows that a different sequence of smooth embedded approximations cannot repair the divergent primitive. This concerns the running integral along one arm, even if contributions from two arms cancel over a full lap. Their result is an obstruction to one sufficient condition for rectangles.

At a fixed N, choose any one of the certified large-square boxes. It gives a positive lower bound that survives uniform perturbation in a common clock. Sending N to infinity instead produces smaller and smaller squares. Both facts can hold on the same curve.

The vertices here are **out of cyclic order**. The earliest and latest vertices on the arm are geometrically opposite corners, while in cyclic traversal order they would be adjacent. The squares suffice for the ordinary square peg question on a Jordan curve containing this arm. They do not compute the parity of the earlier ordered family transported from the circle. That part of the collapse question remains unresolved.

