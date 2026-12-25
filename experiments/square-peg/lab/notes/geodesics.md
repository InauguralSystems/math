# A35 · Signed integrals on conformal radii

Status: Proof draft

[Asano–Ike, Theorem 4.1](https://arxiv.org/abs/2609.11598v3) gives a sufficient condition for Liouville regularity using the **lengths** of radial tails. Their sector calculation also gives sufficiency using just the signed integrals. For conformal maps onto domains with boundary of area zero, we show that this signed condition is necessary. The key step is to cut a hyperbolic geodesic down to an interior crosscut, controlling the two discarded pieces by Gehring–Hayman.

## 1. Equivalence

Let $\Omega$ be a bounded Jordan domain with boundary $\Gamma$ of planar Lebesgue measure zero. Let $F:\mathbb D\to\Omega$ be any conformal bijection, extended homeomorphically to the closed disk by Carathéodory. For a smooth or piecewise smooth directed path $P$ write $I(P)=\int_P y\,dx$. Define
$$
 P(r,\theta)=I(F([0,r]e^{i\theta})),\qquad
 f_r(t)=\int_0^t y_r(\theta)x_r'(\theta)\,d\theta,
 \quad x_r+i y_r=F(re^{i\theta}).
$$
The radial segments run outwards. The following are equivalent.

1. $\Gamma$ is Liouville regular in the sense of Asano–Ike, Definition 1.2.
2. On all compact hyperbolic geodesic segments $J$ of $\Omega$, $I(J)$ tends uniformly to zero as $\operatorname{diam}J\to0$ in Euclidean distance.
3. The function $P$ extends continuously to the closed disk. Equivalently,
$$
 \lim_{r\uparrow1}\ \sup_{r\le s<t<1,\ \theta\in\mathbb R}
     |P(t,\theta)-P(s,\theta)|=0. \tag{1}
$$
4. The full family of $f_r$ converges uniformly on a period as $r\uparrow1$.

In particular if the radial condition holds for one conformal map it holds for every conformal map onto the same domain. One can replace $y\,dx$ throughout by the centered signed area form
$$
 \omega_o=\tfrac12((x-o_x)\,dy-(y-o_y)\,dx)
$$
for any fixed $o$. Indeed $\omega_o+y\,dx$ is the differential of $\tfrac12(xy-o_x y+o_y x)$. This contributes uniformly small differences on short segments and a continuous correction to the primitives.

## 2. From the boundary to geodesics

We use [A30](crosscuts.md), in particular the following consequence. On a regular curve with null trace, **any** simple piecewise smooth crosscut $\beta$ of vanishing diameter has $I(\beta)\to0$ uniformly, provided its ends have straight access along the crosscut. In fact use the short boundary arc $C$ in parameter between its endpoints. The inverse parametrization is uniformly continuous, so the parameter length and diameter of $C$ tend uniformly to zero. The signed area of $C$ closed by the reverse of $\beta$ has magnitude at most the squared diameter of their union. By A30 (1)–(2), $I(\beta)$ is this signed area plus a primitive increment on $C$. The closing proof works for piecewise smooth $\beta$ directly. One can also first choose a polygonal crosscut with the same ends, then subtract the two loop windings and apply Green's formula to the resulting piecewise smooth cycle. No integration along the rough boundary is needed.

Fix a hyperbolic geodesic segment $J$ with distinct endpoints $a_1,a_2$, length parameter oriented from the first to the second, and Euclidean diameter $d$. We use the classical **Gehring–Hayman inequality** as stated in Asano–Ike Remark 4.5, citing Pommerenke, *Boundary Behaviour of Conformal Maps*, Theorem 4.20. The Euclidean length of a hyperbolic geodesic between interior points of a simply connected proper plane domain is at most a universal constant $C$ times the length of any interior path joining them. The same statement applies to every subsegment.

Let $\delta_i=\operatorname{dist}(a_i,\Gamma)$. If either distance exceeds $d$, the straight join lies inside the domain, so $J$ has length at most $Cd$. Otherwise take nearest points $q_i$ on $\Gamma$ and straight bridges $B_i=[a_i,q_i]$. Apart from $q_i$ these are inside. At each interior point of $B_i$ the unique nearest boundary point is $q_i$, by the triangle inequality with its equality condition. Hence if the $q_i$ differ, the interiors of the bridges are disjoint.

If $q_1=q_2$, join the $a_i$ along the bridges, replacing the last parts within distance $\epsilon$ of this common endpoint by a chord when possible, or proceed as follows. Every point inside the open disk centered at $a_i$ of radius $\delta_i$ belongs to $\Omega$. The disks overlap unless the two radii reaching the common point point in opposite directions. We treat the common endpoint directly below, including that exceptional case.

Parametrize $J$ on $[0,1]$. Take $u$ the last time on $B_1$ and $v$ the first time on $B_2$. The initial subsegment through $u$ has length at most $C\delta_1$, using its straight competitor in $B_1$. The terminal subsegment from $v$ similarly has length at most $C\delta_2$. If $u\ge v$ these bounds cover $J$.

Suppose $u<v$. Attach the remaining two straight portions from $q_1$ to $J(u)$ and from $J(v)$ to $q_2$ to the retained middle segment. If $q_1\ne q_2$, this is a simple crosscut of diameter at most $3d$, by the definitions of $u,v$ and the bridge separation. Its integral tends uniformly to zero. If $q_1=q_2$, the two bridges lie on rays out of this point. On a common ray they overlap and the shorter is contained in the longer, implying $u\ge v$. Otherwise they meet only at the common point and the joined path is a simple closed piecewise smooth loop. Its absolute integral is at most $9d^2$ by Green's theorem. In either case the discarded segments and attached bridges together cost at most
$$
 2(C+1)d\sup_{\overline\Omega}|y| .
$$
This proves condition 2. The argument in fact applies to simple piecewise smooth paths with a common constant in the stated length comparison for every subarc.

## 3. Sectors and the radial obstruction

The image of a radial segment under $F$ is a hyperbolic geodesic segment. Uniform continuity on the closed disk shows that condition 2 implies (1). The equivalence to continuous extension follows by uniform convergence in $\theta$ to a continuous boundary function. On a sector of angle $0\le t\le2\pi$ the positively oriented boundary goes outward at 0, then in increasing angle, then inward at $t$. Green's theorem gives
$$
 f_r(t)=P(r,t)-P(r,0)-
 \int_0^t\int_0^r |F'(\rho e^{i\theta})|^2\,\rho\,d\rho\,d\theta . \tag{2}
$$
The last term converges uniformly in $t$, since the remaining area is at most $|\Omega\setminus F(r\mathbb D)|$. Hence 3 implies 4. This is the sector argument of Asano–Ike with the signs retained. Uniform convergence on a period implies locally uniform convergence of the lifted primitives by periodic increments. The curves $F(re^{it})$ are smooth embeddings tending uniformly to the boundary parametrization, proving 1 from 4.

Consequently if there were a square-free Jordan curve, then for **each** conformal map onto its interior there would exist $\epsilon>0$, directions $\theta_n\to\theta_*$ modulo a turn and $s_n<t_n$ both tending to 1 with
$$
 |P(t_n,\theta_n)-P(s_n,\theta_n)|>\epsilon .
$$
Indeed such a curve has null trace by translation and fails regularity by the rectangle theorem, as in [A28](depth.md). The directions can be chosen by failure of (1) and compactness. Write $J_n$ for the image segments and $d_n$ for their diameters, which tend to zero. Subtracting the initial ordinate from the integrand costs at most $d_n\sup |y|$. Thus the lengths of the segments are eventually greater than $\epsilon/(2d_n)$.

There is an additional quantitative restriction in the parameter disk. Write $A_s=|\Omega\setminus F(s\mathbb D)|$. For $0<s<t<1$ put $q=(3s-1)/2$ and suppose $q>0$. Then
$$
 \operatorname{length}(F([s,t]e^{i\theta}))^2
 \le \frac{4\log 3}{\pi}\, A_q\log\frac{1-s}{1-t}. \tag{3}
$$
To see this, Cauchy–Schwarz gives the logarithm times $\int_s^t(1-v)|F'(ve^{i\theta})|^2\,dv$. Use the submean inequality for $|F'|^2$ on the disk centered at $ve^{i\theta}$ of radius $(1-v)/2$. Every such disk lies outside radius $q$. For each point $w$ in the disk, $(1-v)/2\le1-|w|\le3(1-v)/2$. Interchanging nonnegative integrals therefore charges $|F'(w)|^2$ at most $4\log 3/\pi$, by integrating $4/(\pi(1-v))$ over the allowed $v$. This proves (3).

In particular the product
$$
 d_n^2 A_{(3s_n-1)/2}\log\frac{1-s_n}{1-t_n}
$$
is eventually greater than $\pi\epsilon^2/(16\log 3)$. This relates the depth traversed along a *single* ray to the Euclidean size and the area still available. The selected ray can vary with $n$. In fact almost every ray has finite image length by Cauchy–Schwarz and the area integral away from the origin, so pointwise information on almost every ray alone cannot establish (1).

## Scope

The argument does not bound the signed integrals for an arbitrary Jordan domain. Condition 3 still suffices without a null trace. Necessity here uses that assumption in the closing argument.

[Exact sector calculations for polynomial maps](../GEODESICS.md)
