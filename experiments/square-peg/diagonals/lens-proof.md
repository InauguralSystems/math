# A radius that isolates an odd group of squares

This appendix treats a restricted class of simple closed curves. The aim is to certify a compact group of square configurations with odd local parity. Every square is counted once up to cyclic relabeling. A continuous family can have a well-defined local parity even when its cardinality is infinite.

## Statement

Set

\[
c=\frac{\pi}{2\ln 2},\qquad a=\ln\sqrt 2,\qquad L=\sqrt{1+c^2}.
\]

Suppose two arms of a Jordan curve start at the origin and have the form

\[
z_j(r)=r\exp(i f_j(\ln r)),\quad 0<r\le 1,\qquad z_j(0)=0,\qquad j=1,2.
\]

Each real phase function is Lipschitz with constant at most \(c\) on \((-\infty,0]\). Its direction of rotation may reverse. Assume the continuous lifts satisfy

\[
\pi/2\le \beta(r)=f_2(\ln r)-f_1(\ln r)\le\pi.
\]

The remaining arc, called the cap, joins the outer endpoints. Assume the curve is locally monotone everywhere except possibly the origin, including both cap joins. This means that on a sufficiently small traversal interval around each such point, some fixed linear projection is strictly monotone.

For a radius \(R\) with \(0<R<\min_{p\in\mathrm{cap}}|p|\), put

\[
G_j(R)=f_j(\ln R)-f_j(\ln R-a).
\]

**Claim.** If at least one such \(R\) fails the joint condition

\[
\beta(R/\sqrt 2)=\pi/2
\quad\text{and}\quad
\big(G_1(R)=\pi/4\ \text{or}\ G_2(R)=-\pi/4\big),
\tag{1}
\]

then the squares in cyclic traversal order with largest corner radius greater than \(R\) form a compact isolated group of odd parity. In particular at least one exists. The radius is measured from the common endpoint of the two arms.

For a fixed quarter-turn between the arms, \(f_2=f_1+\pi/2\), it suffices to have \(|G_1(R)|<\pi/4\) at one admissible radius. For example, this holds for \(f_1(t)=2t\). Its infinite winding at the origin rules out a locally monotone chart there.

## 1. A planar estimate

Consider the lens

\[
\mathcal L=\{v\in\mathbb C:|v|\le\sqrt 2,\quad |2-v|\le\sqrt 2\}.
\]

All its points lie in the open right half-plane. Write \(v=r e^{i\theta}\) using the principal argument and put \(\chi(v)=\theta-c\ln r\). The lens inequalities give

\[
2-\sqrt2\le r\le\sqrt2,\qquad
|\theta|\le\alpha(r)=\arccos\frac{r^2+2}{4r}\le\pi/4.
\]

The function \(\alpha\) is increasing on this interval. We have

\[
-\pi/2\le\chi(v)<\pi/2.
\tag{2}
\]

The lower bound follows directly from the ranges of \(r,\theta\). For the upper bound when \(r\ge1/\sqrt2\), simultaneous equality in \(\theta\le\pi/4\) and \(-c\ln r\le\pi/4\) is impossible. On the two remaining intervals the respective upper bounds are

\[
\begin{aligned}
[2-\sqrt2,5/8]&\quad\alpha(5/8)-c\ln(2-\sqrt2)<1.52,\\
[5/8,1/\sqrt2]&\quad\alpha(1/\sqrt2)-c\ln(5/8)<1.56.
\end{aligned}
\]

Now set \(h(v)=\operatorname{Im}v-c(\operatorname{Re}v-1)\). Throughout the part of the lens where \(\chi(v)\ge0\),

\[
h(v)\ge0,\quad\text{with equality only at }v=1.
\tag{3}
\]

For \(r<c/L\), the inequality \(h(v)\ge c-Lr>0\) suffices. Otherwise \(\theta\ge c\ln r\ge c\ln(c/L)>-0.21\). On the interval from \(c\ln r\) to \(\theta\), the angular derivative \(r(\cos\theta+c\sin\theta)\) is strictly positive. Therefore \(h(v)\ge h(r\exp(ic\ln r))\). The last expression vanishes at \(r=1\), and its derivative in \(r\) is \((1+c^2)\sin(c\ln r)\), strictly negative below 1 and strictly positive above 1 in this range. This proves (3).

Consequently, if \(X,Y\in\mathcal L\), \(X+Y=2\), and both values of \(\chi\) are nonnegative, then \(X=Y=1\). Indeed, \(h(X)+h(Y)=0\).

## 2. Classification of all squares supported by the arms

Consider a noncollapsed square in geometric counterclockwise order \(A,B,C,D\), regardless of its order along the traversal. Take \(A\) of largest radius \(R\). If \(A\) lies on arm 2, reflect the plane and exchange the arms, restoring counterclockwise order by interchanging \(B,D\). This replaces \((f_1,f_2)\) by \((-f_2,-f_1)\), preserving the angle gap.

Take \(A\) on arm 1 and divide every corner by \(A\). With \(w=C/A\), the square equations give

\[
X=1-iw,\qquad Y=1+iw,\qquad
B/A=\tfrac{1+i}{2}X,\qquad D/A=\tfrac{1-i}{2}Y.
\]

Both \(X,Y\) lie in the lens by maximality of \(|A|\). In particular neither \(B\) nor \(D\) can be zero. Define

\[
\psi(v)=\arg v+f_1(\ln R)-f_1\big(\ln(R|v|/\sqrt2)\big).
\]

The Lipschitz bound gives

\[
-\chi(\bar v)-\pi/4\le\psi(v)\le\chi(v)+\pi/4.
\]

By (2) this places \(\psi(v)\) strictly between \(-3\pi/4\) and \(3\pi/4\). The angular excess of \(D\) over arm 1 at its radius is \(\psi(Y)-\pi/4\) modulo \(2\pi\). This representative is in \((-\pi,\pi/2)\), disjoint modulo \(2\pi\) from the permitted angle gap. Thus \(D\) is on arm 1 and \(\psi(Y)=\pi/4\).

The adjacent corners \(B,D\) cannot both lie on the same arm as \(A\). To see this, use the normalized radii \(b\ge d\) of those two corners, ordered by size, and the normalized side length \(s\). Each arm has length at most \(L\) times the radial span of any subarc, by its derivative almost everywhere. Traveling inward from \(A\) to the nearer radial level traverses at least \(s\). Continuing to the other corner adds at least \(\sqrt2 s\). Hence

\[
1-b\ge s/L,\qquad 1-d\ge(1+\sqrt2)s/L.
\]

The two orthogonal side vectors pointing to \(A\) have projections onto its radial direction at least \(1-b\) and \(1-d\) in the corresponding order. Their squared projections sum to \(s^2\). This would require \(L^2\ge 1+(1+\sqrt2)^2\), whereas \(1+c^2<6.14<1+(1+\sqrt2)^2\).

Thus \(B\) lies on arm 2. Its angular excess is \(\psi(X)+\pi/4\) modulo \(2\pi\). This implies \(\psi(X)\ge\pi/4\). Both \(\chi(X)\) and \(\chi(Y)\) are now nonnegative, so (3) forces \(X=Y=1\). Consequently

\[
C=0,\quad B=\tfrac{1+i}{2}A,\quad D=\tfrac{1-i}{2}A.
\]

We must have \(G_1(R)=\pi/4\) and \(\beta(R/\sqrt2)=\pi/2\). Undoing the optional reflection gives the alternative \(G_2(R)=-\pi/4\). Conversely, either case in (1) places precisely these corners, or their reflected counterparts, on the arms. This establishes the exact radius test.

## 3. Transporting parity past the chosen radius

Choose a radius \(R\) where (1) fails. For \(0<\lambda\le R\), flatten the two phases below \(\lambda\) by using

\[
f_{j,\lambda}(t)=f_j(\max\{t,\ln\lambda\}).
\]

At \(\lambda=0\) retain the original curve. This is a continuous family in the uniform norm, since only points of radii at most \(\lambda\) move and each displacement is at most \(2\lambda\). Use a fixed radial clock on each arm. The angle gap remains in its prescribed interval. The cut lies strictly inside the minimum cap radius, so every traversal stays simple.

No square can cross the boundary where the largest radius equals \(R\). For \(\lambda\le R/\sqrt2\), (1) at \(R\) is unchanged. For larger \(\lambda\), the angular change between \(R/\sqrt2\) and \(R\) is bounded by \(c\ln(R/\lambda)<\pi/4\). The cap cannot supply a corner there.

At \(\lambda=R\) the inner arms are straight rays and have no square in the closed disk of radius \(R\). The full curve is locally monotone. At the origin, projection onto the difference of the two unit ray directions is strictly monotone along the traversal up to sign. At each clipping point, radial projection is strictly increasing outward on a small neighborhood. Indeed, if the angular departure from the clipping direction is bounded by a sufficiently small \(\delta\), the projected radial derivative is at least \(\cos\delta-c\sin\delta>0\) almost everywhere.

For completeness, the standard odd-parity argument for smooth curves extends to this locally monotone curve. Smooth the periodic traversal using a positive mollifier of sufficiently small support. On slightly smaller monotonicity charts the projected derivative is strictly positive after choosing the sign of the projection. This follows by convolving the positive distributional derivative of a strictly increasing function, which charges every subinterval. Compactness away from the diagonal gives global injectivity for small enough smoothing. No square in cyclic traversal order can have all four corners in one such chart. Their strictly ordered projection values would contradict the common-midpoint equation. These facts give a uniform separation from collapse during smoothing. The smooth parity result therefore passes to the locally monotone curve.

Count square orbits on the space of cyclically ordered distinct traversal times modulo cyclic relabeling. Parity here means the number modulo two after a small transverse perturbation of the square test on an isolating neighborhood. One may use equal sides and equal diagonals as in Matschke's test. The orientation refinement allows restriction to counterclockwise squares for a positively oriented traversal. In this description there is no division of a labeled signed degree by four.

Across the entire flattening homotopy, squares with largest radius at least \(R\) stay uniformly away from collapse. Otherwise compactness would give a repeated corner in the limit, forcing all four corners to coincide. The common point has radius at least \(R\). Away from the origin, fixed monotonicity charts work locally uniformly in the flattening parameter. On the arms this follows from the same projected derivative estimate, and near the cap the curve is unchanged. A sufficiently small square in traversal order would lie in one of these charts, a contradiction.

The exterior square configurations thus form a compact zero set in the homotopy, with no zeros on the radius boundary or at collisions. Modulo-two invariance under deformation transports the odd count at \(\lambda=R\) to the original curve at \(\lambda=0\). This proves the claim.

## Scope and references

The argument permits rapid changes in the direction of angular motion, subject to the stated Lipschitz and separation bounds. Its geometric classification concerns all noncollapsed squares on the two arms. Its parity assertion concerns the squares in cyclic traversal order. No lower bound uniform over all Jordan curves follows.

If condition (1) holds at every admissible radius, the arms themselves supply squares, and this proof cannot isolate an odd group by the radius cutoff. The exact critical spiral with quarter-turn separation illustrates this obstruction.

The background parity theorem, its orientation refinement, and the local bordism argument appear in Benjamin Matschke, [On the Square Peg Problem and Its Relatives, §§2.2–2.3](https://arxiv.org/pdf/1001.0186#page=5). For broader existence results see Tomohiro Asano and Yuichi Ike, [The Rectifiable Rectangular Peg Problem](https://arxiv.org/abs/2412.21057). The lens classification and radius argument above are direct derivations. No claim of priority is made.
