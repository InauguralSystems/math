# A115 · Counting strict inside and outside pairs by area

Status: Proof draft

Take a side with both ends on a Jordan curve. Require one completed corner strictly inside, the other strictly outside. How much of the signed contact count can be recovered when **neither** of these corners touches the curve?

We give two formulas. The first works over a fixed region of interior observers, even as the allowed ratio of distances narrows. The second, for almost every observer, is a finite sum of [A114](twogreen.md) area integrals. In either formula the two angle classes of [A111](sight.md) can be taken separately. Only the identification with $S,D$ uses global square exclusion.

## 1. The third coordinate

Write $\Gamma=p(S^1)$ with positive traversal, $\Omega$ for the interior, $E$ for the strict exterior and $\delta$ for signed distance, positive inside. In complex notation let $J=i$. For $X=p(x),Y=p(y)$ form
$$
 R=X+i(Y-X),\qquad H=Y+i(Y-X),\qquad W_t=X+it(Y-X),\quad 0\le t\le1 .
$$
Let $U$ be a connected open observer region with $\overline U\subset\Omega$ missing every edge of every inscribed square. Restrict to
$$
      W_t\in\overline U,\quad R\in E\cup\Gamma,\quad H\in\overline\Omega .
$$
This compact set misses $t=0,1$. Collapse is impossible since $|Y-X|\ge\operatorname{dist}(\overline U,\Gamma)>0$. Simultaneous boundary contact of $R,H$ is excluded. Thus we can use the continuous coordinate
$$
           q=\frac{\delta(H)}{\delta(H)-\delta(R)}\in[0,1] .
$$
Choose a relatively open and closed part $L$ of the compact set. For example take any fixed tuple
$$
     e_R(X,Y),\qquad e_R(Y,H),\qquad e_X(Y,H),\qquad e_X(Y,W_t).
$$
Here $e_T(A,B)$ measures the lifted change of argument about $T$ from $A$ to $B$ on the closed interior with $T$ deleted, minus the principal change, in full turns. These integers are locally constant by A111 §4. The first test passes if the first two vanish and the second if the last two vanish.

For $O\in U$ take the signed degree $r(L)$ at zero of
$$
              (p(z)-H,\ W_t-O)
$$
in variables $(x,y,z,t)$ on the selected contacts. At them $H\in\Gamma$ and $R\in E$. For every $0<\tau<1$,
$$
 \boxed{\quad \deg_L\big((q,W_t),(\tau,O)\big)=-r(L).\quad}       \tag{1}
$$
The left side uses $(x,y,t)$ and only **strict** mixed positions. Degrees always use open isolating neighborhoods. For a compact subset of $(0,1)\times U$ the selected preimage is compact, misses both faces and is separated from the other classes. Thus the degree is constant throughout that connected target.

To check the sign, approach $\tau=0$. Near the selected face the formula for $q$ extends across the face with positive denominator. Its first coordinate at level zero has the same degree effect as $\delta(H)$. In a positively oriented Jordan chart, the first coordinate of $p(z)-H$ eliminates the third variable $z$ with positive cofactor sign. The second coordinate is minus the inward coordinate of $H$. This gives (1). For nonisolated hits one can use a collar of the whole curve, with positive boundary clock and inward coordinate. Near coincidence the residual is equivalent to the short difference of the two clocks and minus the inward coordinate. This is the oriented normal coordinate of the diagonal in the product of the two charts. The two descriptions give the same local orientation class, by restriction to each transverse disk of the diagonal. Excision and the product rule give the same elimination for compact classes.

At the other face $q-1=\delta(R)/(\delta(H)-\delta(R))$. The same argument gives **the same signed count** with $p(z)-R$ in the first two rows and $H$ strictly inside. This compares the two contacts for each angle tuple separately.

## 2. One observer region for every distance band

Take $f$ smooth with compact support in $U$ and $h$ smooth with compact support in an arbitrarily small open interval $I_0\subset(0,1)$ about $\tau$, with $\int h=1$. The observer weight $f$ can stay fixed. The following construction uses smooth functions on ambient variables $(X,Y,t)$, with $X,Y$ now free in the plane.

Choose a smooth cutoff $\chi$ equal to one near the selected boundary-pair preimages of $\operatorname{supp} h\times\operatorname{supp} f$ and zero near all unselected boundary-pair preimages. Take its support compact in the strict mixed region with $q\in I_0$, $0<t<1$ and $W_t\in U$. It may be confined to any neighborhood of the selected preimages. Use a smooth approximation $a$ of $q$ sufficiently close in value there, including on the closure of a small neighborhood of the support. Such functions exist by compact separation and mollification. No derivative estimate on $q$ is needed.

Put $M=I-tJ$, $N=tJ$, $v=J(Y-X)$ and $L_t=tI+t^2J$. For the standard basis $e_1,e_2$ form
$$
 \begin{aligned}
 C_{ab}={}&\chi\,h(a) f(W_t)\big[
 (\partial_t a)(L_t)_{ab}
     +(\partial_{X_a}a)\det(Ne_b,v)\\
 &\hspace{105pt}-(\partial_{Y_b}a)\det(Me_a,v)\big] .
 \end{aligned}
$$
Use $C=0$ off the cutoff. The identity is
$$
 -r(L)\int f =
 \int_0^1\!\int_{\Omega\times\Omega}
     \sum_{a,b=1}^2 (J\nabla_X)_a(J\nabla_Y)_b C_{ab}\,dX\,dY\,dt . \tag{2}
$$
Either factor may independently use the closed disk, even for a positive-area trace.

**Proof.** On smooth approximating curves in the two variables, pull back
$$
             \chi\, h(a) f(W_t)\,da\wedge dW^{(1)}\wedge dW^{(2)}
$$
where $W^{(1)},W^{(2)}$ denote the two real coordinates of the observer. Its integral on the product of both curves and the time interval is the left side by (1) and signed change of variables. Indeed all contributing preimages on the selected part have $\chi=1$ and those on the other parts have $\chi=0$. These properties persist for all sufficiently close approximations of the curves and of $q$. Otherwise compactness would give a limiting preimage outside the prescribed neighborhoods. The same separation holds in the homotopy to the original maps, so the selected degrees persist uniformly on the compact target support.

Expanding the form in the two tangent directions and time gives exactly $C_{ab}$ multiplying $dX_a\wedge dY_b\wedge dt$. In particular $\det(Me_a,Ne_b)=(L_t)_{ab}$. Apply Green in $X$ and in $Y$ as in A114 §1. Take smooth conformal approximations from the interior for each open disk and from the exterior for each closed disk, reparametrizing the limiting clocks by orientation-preserving homeomorphisms. For fixed $\chi,a$ the integrand in (2) is smooth with bounded support. Convergence in measure of each approximating domain proves the formula.

Thus the area integral is exact for any sufficiently close smooth approximation. Its support can be confined to strict positions at the requested balance. The derivatives of the test functions can grow as the band shrinks.

## 3. Separating the two-clock fibers

There exists a planar null set $N$, depending only on $\Gamma$, such that for $O\notin N$ **every** fiber
$$
 F_t=\{X\in\Gamma:Y=O+(1+i/t)(X-O)\in\Gamma\},\qquad 0<t\le1,
$$
is zero-dimensional. Indeed it is enough to exclude a nontrivial arc since a compact subset of a circle with no subarc has a basis of clopen sets (use cutting points in the dense complement).

Here is a proof of this genericity assertion. Choose countably many closed nondegenerate subarcs $I$ of $\Gamma$ so that every open subarc contains one of them. For each consider direct similarities $F(z)=O+(1+i/t)(z-O)$ carrying $I$ into $\Gamma$.

If $I$ has a smooth regular open subarc, fix one interior point $a$ on it and its tangent line. Its image $F(a)=b$ must be on a smooth regular open subarc of $\Gamma$, and the tangent lines at $a,b$ determine $t$ uniquely since $\arg(1+i/t)\in[\pi/4,\pi/2)$. The smooth part has a countable family of smooth charts, in each of which that tangent relation determines $t$ smoothly wherever admissible, allowing local extensions at $t=1$. Then $O$ is determined smoothly by $F(a)=b$. This gives only a null set of observers, by countably many locally smooth one-dimensional images.

If $I$ has no smooth regular open subarc, even the set of all direct similarities carrying $I$ into $\Gamma$ is discrete. Otherwise at one such similarity $F$ take distinct $F_n\to F$. Put $G_n=F^{-1}F_n$. On every closed subarc of the relative interior of $I$, $G_n$ maps into $I$ for large $n$. Indeed the image by $F$ has positive distance from the complement in $\Gamma$ of the relative interior of $F(I)$. Write
$$
 G_n(z)=z+\epsilon_n(a_nz+b_n),\quad
 \epsilon_n>0,\quad \epsilon_n\to0,\quad |a_n|^2+|b_n|^2=1.
$$
Pass to a limit $(a,b)$ and choose a point $z_0$ interior to $I$ with $az_0+b\ne0$. For a small fixed time $h>0$, iterating $G_n$ at most $h/\epsilon_n$ times from $z_0$ stays in a fixed smaller subarc. On $I$ each displacement is at most $\epsilon_n(1+\max_I|z|)$, and $z_0$ has positive distance from the discarded ends. The iterates at steps $\lfloor u/\epsilon_n\rfloor$ converge for $0\le u\le h$ to the solution of $z'=az+b$, $z(0)=z_0$, by the elementary affine Euler formula. This places a nontrivial smooth regular arc in $I$, impossible. Discreteness implies countability by second countability. Each similarity in the specified family determines $O$ uniquely. Taking the union over $I$ proves the assertion.

## 4. A finite sum with a sign at each cut

Take $O\in U\setminus N$. Fix $0<\tau<1$ and $0<\varepsilon<\min(\tau,1-\tau)$. There is a finite sum giving the contact degree,
$$
 \boxed{\displaystyle r(L)=\sum_{j=1}^{n-1}d_j.} \tag{3}
$$
Here $0=t_0<\dots<t_n=1$ is a sufficiently adapted partition. Each $d_j$ is an **ordinary two-clock signed observer degree** of $W_{t_j}$ at $O$, with weights $-1,0,1$ locally constant on the fiber. All nonzero weights lie in the strict mixed set in $L$ with
$$
                         |q-\tau|<\varepsilon . \tag{4}
$$
The partition may be taken arbitrarily fine.

To prove this, work on the compact set of all roots $W_t=O$, whether or not mixed. Prescribe weight $m=1$ on the closed part of $L$ with $q\le\tau-\varepsilon$. Prescribe $m=0$ on all other mixed classes, on the part of $L$ with $q\ge\tau+\varepsilon$, and wherever $R\in\Gamma$. These two prescriptions are disjoint compact sets. At each fixed $t>0$, $X$ determines $Y$ uniquely. By §3 there is a clopen partition of the $X$ fiber separating the prescriptions. Realize it by a smooth function of $X$ equal to its assigned value on disjoint neighborhoods of the compact parts. Compactness shows this function remains binary and locally constant near every root and meets both prescriptions throughout some open interval about $t$. At zero there are no roots. Near $t=1$ choose the zero function since the mixed set does not reach that time. Use a finite interval cover and a sufficiently fine partition to obtain a selector $m_j(X)$ on each closed strip $[t_{j-1},t_j]$.

On a root at $t_j$, give weight
$$
 w_j=(m_{j+1}(X)-m_j(X))\,\mathbf1_{R\in E}\,\mathbf1_{H\in\Omega}.
$$
This is locally constant on the fiber, even at a moving corner on $\Gamma$. At $R\in\Gamma$ both selectors vanish nearby, and at $H\in\Gamma$ with $R\in E$ both have the same prescribed value. All nonzero weights satisfy (4). This defines $d_j$.

For the sign, each selector is still valid on a slightly larger interval. Interpolate the selectors linearly in time in small disjoint symmetric intervals about the cuts, leaving them unchanged elsewhere. Call the resulting continuous function $m_*$. In (1) replace $(q,\tau)$ by $(1-m_*,1/2)$ by straight interpolation of both the function and the target. On $W_t=O$ the two faces of $L$ remain strictly on opposite sides of the target. Compact separation gives an isolating neighborhood throughout this homotopy. On selected observer roots the new scalar hits its target exactly at cuts with unequal selectors. There the scalar is locally linear in $t$ with sign $m_j-m_{j+1}$. Eliminating the third variable in the first row has positive cofactor sign. Thus (1) gives (3), including nongeneric contacts, without counting individual intersections.

## 5. Area and actual crossings

Extend the weights on $F_{t_j}$ by a smooth compactly supported function $g_j(X)$ constant near each weight class. For a sufficiently small common disk $B$ about $O$, [A114 §4](twogreen.md) gives
$$
 d_j|B|=-\int_{\partial B}\!\int_{\mathbb R^2}
       \mathbf1_\Omega(X)\mathbf1_\Omega(Y)\,
       n_B(W)^t(t_j I+J)\nabla g_j(X)\,dX\,ds_W,                   \tag{5}
$$
where $Y=W+(1+i/t_j)(X-W)$. The disk can shrink with the selection in this finite sum. Formula (2) avoids that dependence.

For polygons, a rectangular gate $G$ isolating one class of $X$ values can be used with a rectangular observer box $B$. Assume $X\in\partial G$ is impossible for boundary pairs with $W_t\in\overline B$ and no gate edge overlaps a polygon edge. With $d$ the ordinary degree inside the gate,
$$
 d|B|=\int_{\partial B\times\partial G}
       \mathbf1_\Omega(X)\mathbf1_\Omega(Y)\,
       n_B(W)^t(tI+J)n_G(X)\,ds_W\,ds_X .                          \tag{6}
$$
Indeed mollify both indicators as in A114 §3. On the product of edges with positive unit tangents $u,v$ the kernel equals $t\,u\cdot v-\det(u,v)$, which is $t^2$ times the Jacobian of $Y$ there. For nonzero kernel the boundary test of $Y$ is thus negligible in product length, as is that of $X$ by the gate assumption.

If $r(L)$ is odd, (3) has an odd term and one of its two nonzero weight classes has odd degree. This degree persists on an open interval of times and a disk of observers with the same strict conditions and open band, by compact separation. Moreover at the original observer there is a selected intersection $Y$ of the two curves
$$
                    \Gamma,\qquad O+(1+i/t_j)(\Gamma-O)
$$
with every neighborhood containing points of **each** curve strictly inside and strictly outside the other.

Indeed cover the selected $X$ times by finitely many disjoint short intervals with endpoints off the fiber and containing no other classes, using §3. The degree on each interval times the full $Y$ clock is, up to sign, the difference of the inside indicators at the two ends of the transformed arc. This follows by winding on the two boundary circles, since $W_t-O=it(Y-O-(1+i/t)(X-O))$. Retain an odd interval and repeat with nested intervals shrinking to a point. This gives the asserted crossing for the transformed arc. If locally $\Gamma$ lay on one closed side of the transformed curve, straighten that curve in a Jordan chart. Choose a sufficiently small retained interval whose image lies well inside the chart. Push $\Gamma$ slightly farther into that side, tapering the displacement off outside the chart and preserving clearance at the two endpoints. This removes all intersections on the interval while preserving its odd degree, a contradiction.

## 6. What the two parities require

Assume now that no inscribed square exists in any order. By A111 the degrees $r(L)$ for both tests passing and exactly one passing reduce modulo two to $S$ and $D$, respectively. Thus the **same** one of the two classes has odd degree throughout the interior. For that class (2) with $\int f=1$ must give an odd integer at every balance. Almost every observer has the crossings of §5 in every open band, always with $|Y-X|\ge\operatorname{dist}(O,\Gamma)$.

This gives an independent area representation of the two counts. It supplies no equality between the two integrals modulo two. In particular, narrowing the band in (2) does not bound the integral by the volume of its support with a uniform constant. The comparison $S=D$ of [A81](route.md) remains open.
