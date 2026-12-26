# A44 · Trace area selected by convergent primitives

Status: Proof draft

## 1. A limit on the trace

Use [A39](primitives.md), with period one and positive orientation. The trace measure $\mu$ on the parameter circle assigns to each Borel set the planar area of its image. The function $f_+$ is the normalized primitive obtained from interior conformal circles. Let $\gamma_n$ be **any** approximating sequence of $C^1$ embeddings converging uniformly to $\gamma$, whose normalized primitives converge locally uniformly to $f=f_+-\nu([0,t))$. Write $\Omega$ for the bounded domain of $\gamma$ and $\Gamma$ for its trace. Let $\Omega_n$ denote the bounded domain of $\gamma_n$ and $\rho=d\nu/d\mu$, where $\mu(E)=|\gamma(E)|$. Then
$$
 \mathbf1_{\Omega_n}\circ\gamma\ \stackrel{*}{\rightharpoonup}\ \rho
 \quad\text{in }L^\infty(\mu). \tag{1}
$$
Thus the measure in A39 is exactly the limit of the trace area on the interior side of the approximants. The convergence of the masses of parameter intervals is uniform in both endpoints. Conversely every measurable $0\le\rho\le1$ occurs in (1) for some sequence with convergent primitives by A39.

Indeed use a positive arc $C$ between two points admitting straight access from the interior with parameters $u,v$ and a polygonal interior crosscut $\beta$ joining them. With the complementary arc $Q$, close the corresponding two approximate arcs using the opposite traversals of $\beta$ and the shrinking disk surgery of A39 §3. Denote the two eventually positive loops by $B_n,B'_n$, respectively. The approximations can use the same original $\gamma_n$ for both loops. Fix any sufficiently small radii first and then take all $n$ large enough to ensure the disjointness outside the two disks needed for each closing, as in A38 §1. Use radii decreasing to zero sufficiently slowly. The discarded tails have vanishing diameter by injectivity of the limiting pieces and uniform convergence, even if they revisit the outsides of the trimming disks. Enlarge the disks about the two endpoints to contain those tails, still with radii tending to zero. Outside the enlarged disks the sum of the two directed cycles agrees with $\gamma_n$ after canceling the crosscut. In particular
$$
 \operatorname{wind}(B_n,z)+\operatorname{wind}(B'_n,z)
 =\operatorname{wind}(\gamma_n,z)
$$
off the paths and disks, since the difference is a sum of cycles supported inside the two disks.

Let $V$ be the bounded domain of $B=C-\beta$. At every point of the open arc $C$ the complementary loop $Q+\beta$ has winding zero, by A38 §2. Its approximations $B'_n$ therefore eventually have winding zero there. At every point of the open arc $Q$, the winding of $B_n$ is eventually zero. The union of the approximating traces is null since it is a countable union of piecewise smooth paths. Thus on the trace $\Gamma$ the difference between the indicator of the interior of $B_n$ and $\mathbf1_C\mathbf1_{\Omega_n}$ tends to zero almost everywhere. Off the trace the indicator of the interior of $B_n$ tends almost everywhere to $\mathbf1_V$ by winding stability. Dominated convergence on a common bounded box gives
$$
 |\operatorname{int}B_n|=|V|+|\Omega_n\cap C|+o(1).
$$
On the other hand the area of $B_n$ tends to $I(\beta)-f(v)+f(u)$ by the same trimming and Green argument as in A39. Equation (2) there is attained at its upper endpoint by $f_+$, so
$$
 |\Omega_n\cap C|\longrightarrow \nu([u,v)).
$$
The endpoints used are dense. By approximation on a finite mesh of these points with arbitrarily small maximum $\mu$ mass per mesh cell, convergence is uniform over all intervals, since both the observed and limiting measures are dominated by $\mu$. Linear combinations of interval indicators are dense in $L^1(\mu)$, proving (1).

## 2. Strong convergence and closed integrals

As a consequence
$$
 \lim_n\|\mathbf1_{\Omega_n}\circ\gamma-\rho\|_{L^1(\mu)}
 =2\int \rho(1-\rho)\,d\mu .
$$
Indeed $|b-\rho|=b(1-2\rho)+\rho$ for $b\in\{0,1\}$. Strong convergence holds precisely for almost-everywhere binary $\rho$, including both extremal primitives. For any $C^1$ form $\omega=P\,dx+Q\,dy$ defined on the plane this also gives
$$
 \lim_n\int_{\gamma_n}\omega
 =\int_\Omega (Q_x-P_y)\,dA
  +\int (Q_x-P_y)\circ\gamma\,d\nu.
$$
Use Green's theorem, ordinary winding stability off $\Gamma$ and (1) on $\Gamma$.

Conversely, for any uniformly approximating sequence of $C^1$ embeddings, convergence of the closed integrals for all such forms implies (1) for some measurable $0\le\rho\le1$, even without an assumption about primitives. Indeed choose polynomial $Q$ with $Q_x$ equal to an arbitrary polynomial and put $P=0$. The orientations are eventually positive by stability at an interior point. Subtract the ordinary interior contribution using dominated convergence off $\Gamma$. This gives convergence against all polynomials restricted to $\Gamma$. They are uniformly dense in the continuous functions on $\Gamma$ by Stone–Weierstrass, hence dense in $L^1(\mu)$ under the boundary homeomorphism. The uniform bound of one extends convergence to this whole space. The limit functional is positive and bounded above on nonnegative tests by integration against $\mu$, giving the asserted density.

## 3. All closed integral limits without regularity

For **any** Jordan curve, every density $0\le\rho\le1$ is possible in (1) if we impose only uniform approximation by smooth embeddings. This also classifies the simultaneous limits of all closed integrals in §2 for such approximations.

First realize the indicator of a finite union of parameter intervals, ignoring their endpoints. Use an orientation-preserving plane homeomorphism $H$ taking $e^{2\pi it}$ to $\gamma(t)$ by Jordan–Schoenflies. Choose a continuous function $g$ on the circle, bounded by one in magnitude, positive on the chosen open intervals and negative on the complementary open intervals, with zeros only at the finitely many endpoints. For $0<\epsilon<1$ the traversal
$$
 t\longmapsto H\big((1+\epsilon g(t))e^{2\pi it}\big)
$$
is Jordan. The points of $\Gamma$ strictly inside correspond exactly to $g>0$. For each fixed $\epsilon$ approximate this new loop uniformly by smooth embeddings. One can use the interior conformal circles and smooth retiming as in A39 §2, which requires no primitive convergence for uniform approximation of positions. At every original boundary point away from the finite zero set the winding stabilizes. Thus for this fixed $\epsilon$ the indicators on $\Gamma$ converge in $L^1(\mu)$ to the desired indicator, by dominated convergence.

Now take partitions of the parameter circle of mesh tending to zero. On each cell choose an initial interval of $\mu$ mass equal to the integral of $\rho$ on the cell. This is possible by non-atomicity. The union indicators tend weak-star to $\rho$ since cell masses agree, the maximum cell mass tends to zero and interval step functions suffice as tests by §1. At stage $n$ choose $\epsilon$ so small that the resulting traversal is within $1/n$ of $\gamma$. Choose its smooth approximation within $1/n$ of that traversal and with trace indicators within $1/n$ in $L^1(\mu)$ of this union indicator. This diagonal sequence proves the assertion.

## 4. What closed integrals do not control

On a regular curve, (1) together with equicontinuity of the normalized primitives on a period implies local uniform convergence of the primitives to the value prescribed in A39. Indeed equicontinuity gives subsequential uniform compactness, and §1 and A39 identify every possible limit. Period increments converge as well. The converse follows from §1 and uniform convergence on a period.

Even a null trace can have smooth approximations for which all closed integrals converge while the primitives are unbounded. Start with a rectangle and on a straight side replace a diameter of a small disk of radius $h$ centered at the origin by the following simple arc. For radii $h/2\le r\le h$ take two antipodal arms
$$
 \pm r e^{i\theta(r)},\qquad \theta(r)=4\pi N(1-r/h)
$$
with an integer $N>0$, joined at radius $h/2$ by a semicircle. Travel inward on the first and outward on the second. The disk meets no other side for small $h$ and all new interior points of the arc are inside the disk. Each arm has centered integral $\tfrac12\int r^2\,d\theta$ of absolute value at least $\pi N h^2/4$. At both ends of the arm $xy=0$, so the magnitude is the same for $\int y\,dx$. Smooth the finitely many joins in sufficiently small disjoint neighborhoods for each fixed $h,N$, keeping the change of the arm integral below one. This is possible by cutting at transverse small circles about the joins and rounding the resulting corners with lengths tending to zero. All incoming and outgoing branches at these joins have distinct outgoing rays. Parametrize the inserted arc on the original short time interval and smooth the increasing clock to arbitrarily small positional error. Taking $h\downarrow0$ and $Nh^2\to\infty$ gives uniform approximation with unbounded primitive oscillations. All closed integrals converge by §2 since the rectangle has zero trace area.

## 5. Primitives on subarcs

Another direct consequence of A39 concerns a proper subarc of any regular Jordan curve. Its normalized Liouville primitives are exactly the restrictions with the initial value subtracted, with the measure free to vary between zero and the trace measure on that subarc. Indeed glue any such subarc primitive to a primitive on the complementary arc by Asano–Ike Propositions 2.6–2.7 and apply A39. Conversely extend the prescribed subarc measure by zero on the complement and restrict a realizing approximating sequence. Thus the normalized subarc primitive is unique exactly when that subarc itself has area zero, irrespective of the complementary arc's area.

[Finite trace occupancy checks](../OCCUPANCY.md)
