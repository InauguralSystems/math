# Odd parity for a moving family of squares, including simple losses of rank

## Result

Let Γ be a regular counterclockwise \(C^2\) simple closed plane curve. In complex coordinates let

\[
 Q(t)=(c(t),v(t)),\qquad Q_j(t)=c(t)+i^jv(t)\in\Gamma,
 \qquad j=0,1,2,3.
\]

Assume \(v(t)\ne0\), all four velocities \(r_j=Q_j'\) are nonzero, and \(Q\) is a \(C^2\) embedded circle of labeled squares of period \(4L\), with

\[
 Q(t+L)=R Q(t),\qquad R(c,v)=(c,iv).
\]

One can reverse the family parameter to achieve this choice of generator if necessary. Assume also that every zero of

\[
 D(t)=|c'(t)|^2-|v'(t)|^2
\]

is simple, meaning \(D'(t)\ne0\) there. A function with no zeros also satisfies this hypothesis.

**Claim.** The family is isolated among inscribed squares and has odd local parity after identifying cyclic choices of first vertex. In particular it persists as at least one noncollapsed square under sufficiently small uniform perturbations of the original parametrized curve. The perturbed solutions need not form a circle.

The result concerns one specified family. It does not establish that an arbitrary Jordan curve contains such a family.

## An incidence test and its parity

Let \(f\) be signed distance to Γ, positive inside. It is \(C^2\) in a sufficiently small tubular neighborhood, where its gradient is the inward unit normal at the nearest point. For a candidate \(q=(a,b)\), set

\[
 F_j(q)=f(a+i^j b),\qquad F=(F_0,F_1,F_2,F_3).
\]

Write \(S\) for the coordinate permutation \((Sx)_j=x_{j+1}\), with indices modulo four. Then \(F(Rq)=SF(q)\). Local parity is the number modulo two of zeros of a sufficiently small transverse perturbation in an isolating neighborhood on the cyclic quotient. This definition allows us to perturb the test itself. Equivariance ensures that one orbit counts once.

This gives the same parity as the four-time test. To see it, use the joint equations \(\gamma(u_j)=a+i^j b\) in eight real variables, where \(\gamma\) parametrizes Γ regularly. Orthogonally projecting the four complex equations onto the subspace of square tuples solves for

\[
 a=\tfrac14\sum_j\gamma(u_j),\qquad
 b=\tfrac14\sum_j i^{-j}\gamma(u_j).
\]

The complementary equations impose the four real square constraints on the times. Conversely, normal coordinates of each candidate corner solve uniquely for its nearest time and leave exactly the four signed distances. In each elimination the solved equations have invertible derivative in the eliminated variables. The two reductions commute with cyclic relabeling and preserve local degree modulo two. Equivalently, one can perturb the reduced equations and count the corresponding lifted transverse zeros in the joint system. The four-time formulation also gives the stated uniform persistence by homotopy invariance on a compact isolator with zero-free boundary.

## The missing equation

At \(Q_j(t)\) let \(T_j\) be the positively oriented unit tangent and write \(r_j=\sigma_j T_j\), with real signed speed \(\sigma_j\). Define

\[
 \lambda_j(t)=(-1)^j\sigma_j(t).
\]

It is a left null vector of \(DF(Q(t))\). In fact for any \(U=(u,w)\),

\[
 \sigma_j DF_j[U]=\operatorname{Im}\big((u+i^j w)\overline{(c'+i^j v')}\big).
\]

As a function of the four quarter turns this has only a constant and first harmonics. The alternating sum is zero. In addition,

\[
 \lambda(t+L)=-S\lambda(t).
\]

When \(D\ne0\), the kernel of \(DF\) is precisely the tangent to the family. If \(U\) is in the kernel, the first harmonic calculation gives zero imaginary part on the whole unit circle for

\[
 (u+z w)/(c'+z v').
\]

The denominator has no zeros on this circle. The quotient is holomorphic either on the closed disk or on its exterior including infinity, so the imaginary part vanishes throughout that domain. The quotient is constant and real. This proves rank three.

## A simple rank loss

Fix a zero of \(D\). At that time put

\[
 \alpha=c',\qquad z=v'/c'=e^{i\phi},\qquad
 a_0=c''/c',\qquad b_0=v''/v'.
\]

Here \(\alpha\ne0\), and \(\sin\phi\cos\phi\ne0\) because no \(r_j\) vanishes. The kernel is two-dimensional, spanned by \(Q'\) and

\[
 W=\alpha(i,-iz).
\]

Indeed, divide a candidate velocity by \(\alpha\), writing it as \((p,zq)\). Vanishing of the imaginary part of \((p+\zeta q)(1+\bar\zeta)\) for every unit \(\zeta\) gives \(q=\bar p\), exactly this real span. At the corners the extra velocity is

\[
 W_j=\mu_j r_j,\qquad
 \mu_j=\tan((\phi+j\pi/2)/2).
\]

Twice differentiating \(f(Q_j(t))=0\) now gives

\[
 \lambda\cdot D^2F[W,W]
 =-\sum_j(-1)^j \mu_j^2\operatorname{Im}(r_j'\bar r_j)
 =\frac{-2D'}{\sin\phi\cos\phi}\ne0.
\]

For the second equality set \(\theta_j=\phi+j\pi/2\). The imaginary part divided by \(|\alpha|^2\) is

\[
 \operatorname{Im}(a_0+b_0)(1+\cos\theta_j)
 +\operatorname{Re}(b_0-a_0)\sin\theta_j.
\]

Use \(\mu_j^2(1+\cos\theta_j)=1-\cos\theta_j\),
\(\mu_j^2\sin\theta_j=2\mu_j-\sin\theta_j\),
\(\sum_j(-1)^j\mu_j=-2/(\sin\phi\cos\phi)\), and
\(D'=2|\alpha|^2\operatorname{Re}(a_0-b_0)\).
Differentiating \(\lambda\cdot DF=0\) along the family gives
\(\lambda\cdot D^2F[Q',U]=0\) for every kernel vector \(U\).
Thus the displayed nonzero quadratic form has one strict sign on the kernel off the tangent line.

## Isolation and odd count

Use the nearest-point projection onto the labeled family in the Euclidean \((a,b)\) space, writing its value as \(Q(t)\). This projection commutes with \(R\). Let \(P_t\) be the orthogonal projection onto \(\lambda(t)^\perp\). Near a rank-three point the three equations \(P_t F(q)=0\) cut out just the family, by the implicit function theorem in a local frame.

Near a rank-two point consider any sequence of off-family solutions of \(P_t F(q)=0\) tending to it. Write \(q=Q(t)+\delta U\) with \(|U|=1\), \(U\perp Q'(t)\), \(\delta>0\). Passing to a subsequence and dividing by \(\delta\) shows that the limiting \(U\) belongs to the kernel there, since \(P_t DF=DF\) along the family. It is perpendicular to the family tangent. Taylor expansion gives

\[
 \lambda(t)\cdot F(q)=
 \tfrac12\delta^2\lambda(t)\cdot D^2F(Q(t))[U,U]+o(\delta^2).
\]

Consequently every such off-family solution sufficiently near the defect has the same strict sign of \(\lambda\cdot F\). Otherwise a sequence would contradict the nonzero quadratic form. In particular there are no other zeros of \(F\) near the family. Compactness supplies an isolating tube.

Choose a smooth scalar \(h\) with \(h(t+L)=-h(t)\). At the finitely many defects prescribe its sign opposite the preceding quadratic sign. This prescription is consistent because the sign reverses under \(t\mapsto t+L\). Interpolate with only simple zeros elsewhere. If there are no defects, use a sine with this antiperiod. In a sufficiently small tube consider

\[
 F(q)=\varepsilon h(t)\lambda(t),\qquad \varepsilon>0.
\]

This equation is equivariant. Its projected equation is unchanged. Near the defects the two sides have opposite signs after taking the scalar product with \(\lambda\) at any off-family projected solution. Away from them the projected equation locally allows only the family. By compactness the only zeros in a sufficiently small tube are therefore the zeros of \(h\) on the family. Each is transverse because three normal directions are detected by \(DF\), and the tangent derivative of the perturbation supplies the missing line. Choose an interval of length \(L\) whose endpoints are not zeros. The signs there are opposite, so there are an odd number of simple zeros in that interval, one representative per orbit. This proves the claim.

## Exact example with rank loss

Take

\[
 \gamma(t)=\tfrac12\cos(4t)+e^{it},\qquad
 c(t)=\tfrac12\cos(4t),\qquad v(t)=e^{it},\qquad L=\pi/2.
\]

This is the image of the circle under the orientation-preserving polynomial shear

\[
 (x,y)\longmapsto (x+\tfrac12(1-8y^2+8y^4),y).
\]

It is therefore simple and regular. The four points at successive quarter laps form unit-circumradius squares with moving center. Here

\[
 D(t)=4\sin^2(4t)-1.
\]

It has four simple zeros per quotient lap, at \(t=\pi/24,5\pi/24,7\pi/24,11\pi/24\) in \([0,\pi/2)\). Rank three alone would not cover this family. The quadratic argument proves that it is isolated and has odd local parity.
