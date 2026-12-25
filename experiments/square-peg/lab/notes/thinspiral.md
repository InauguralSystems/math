# A24 · Large area and bounded winding on contiguous annular arcs

Status: Proof draft

This example tests whether large signed areas on small subarcs force long contiguous windings in a round annulus. It separates that proposed implication from the winding tests in [A15](endpoint.md) and [A17](tails.md).

## Statement

Choose **any** nondecreasing $h:(0,\infty)\to(0,\infty)$ with $0<h(R)\le R$. There is a Jordan curve $\Gamma$ with all the following properties.

1. For every observer $p\in\mathbb C$, every $R>0$ and every contiguous subarc $J\subset\Gamma$ staying in
   $$
   h(R)\le |z-p|\le R ,
   $$
   the oscillation of a continuous argument about $p$ on $J$ is at most 20 turns.
2. There are piecewise smooth subarcs $I_n$ of diameters tending to zero whose **signed** areas after closure by a straight chord tend to $+\infty$. Their rates of growth can be prescribed from below.
3. The curve is not Liouville regular. The summability hypotheses of L38 and L40 fail at a single fixed boundary center, even with individual weighted terms unbounded.
4. Each branch of the curve contains squares on every tail.

For instance $h(R)=\min(R,R^2)$ allows an annulus whose ratio tends to infinity as the scale decreases. The construction works even for $h(R)=R\exp(-1/R^{100})$. In particular the obstruction survives allowing every fixed finite ratio at sufficiently small scales, varying the center over the whole plane, replacing angular oscillation by net change, and retaining the sign of the chord area.

## Construction

Put $a_n=2^{-n}$ for $n\ge1$ and $b_n=2^{-n-4}h(a_{n+2})$. Both sequences strictly decrease to zero. Choose arbitrary numbers $A_n\ge n$ and integers $M_n\ge20002$ large enough that
$$
 M_n a_{n+1}b_{n+1}\ge A_n.
$$
Put $T_1=0$, $T_{n+1}=T_n+2\pi M_n$. Let $a(t),b(t)$ interpolate linearly between their values $a_n,b_n$ at $T_n$. Use two branches
$$
 c_\pm(t)=\pm(a(t)\cos t,\ b(t)\sin t),\qquad 0\le t<\infty,
$$
each ending at $0$ for $t=\infty$. Join $(a_1,0)$ to $(-a_1,0)$ through $(a_1,2a_1)$ and $(-a_1,2a_1)$ by three line segments.

Ellipses with semiaxes $a(t),b(t)$ are strictly nested, and the two points at any one finite time are distinct antipodes. Hence each branch is injective, and the branches only meet at zero. At positive times $|x|<a_1$ and $|y|<a_1$, so the three connecting sides give a Jordan curve. Their four vertices give one square at the largest scale.

## Signed area and failure of Liouville regularity

Take $I_n=c_+([T_n,T_{n+1}])$ in increasing time. Both endpoints lie on the horizontal axis, so the straight return contributes zero to $\int y\,dx$. The signed area with the usual counterclockwise convention is
$$
 \begin{aligned}
 -\int_{I_n} y\,dx
 &=\tfrac12\int_{T_n}^{T_{n+1}}(ab+(ab'-ba')\sin t\cos t)\,dt\\
 &=\frac{\pi M_n}{6}(2a_nb_n+a_nb_{n+1}+a_{n+1}b_n+2a_{n+1}b_{n+1}).
 \end{aligned}
$$
Indeed $ab'-ba'$ is constant on the block, so its term integrates to zero. The remaining factor in parentheses divided by six is the mean of $ab$ under affine interpolation. The area is at least $\pi M_n a_{n+1}b_{n+1}>A_n$, while $\operatorname{diam} I_n\le 2a_n\to0$. The branches are regular on each open interpolation interval. Indeed vanishing of both coordinate derivatives at a non-axis point would require $\tan t=a'/a<0$ and $\cot t=-b'/b>0$ simultaneously, and at an axis one derivative is nonzero.

If the curve were Liouville regular, its continuous primitive on the positive branch would agree up to constants on the open intervals with the ordinary integral of $y\,dx$, by Asano–Ike, [Lemmas 2.2 and 6.2](https://arxiv.org/abs/2609.11598v3). Continuity gives the same differences at $T_n,T_{n+1}$. These points both converge to the same parameter endpoint, contradicting the displayed bound.

At the boundary center $0$, the lifted angles at the endpoints of $I_n$ differ by $M_n$ turns. This follows by the quadrant order, or by homotoping the positive semiaxes to one while keeping both endpoints on the positive ray. Their distances are $a_n$ and $a_{n+1}=a_n/2$. Thus oscillation at dyadic scales $[r_j,2r_j]$, $r_j=2^{-j}\operatorname{diam}\Gamma$, has unbounded $r_j^2 b_j(0)$. Indeed $[a_{n+1},a_n]$ is covered by at most two consecutive such bands with radii comparable to $a_n$ for large $n$. If needed, telescope via any visit to the intervening boundary circle. At least one oscillation is $\ge M_n/2$, and $a_n^2M_n\to\infty$.

## Uniform bound on all contiguous annular arcs

First consider a connected portion of either branch from $t_0$ to $t_1$, with $t_1$ possibly infinite. Take $T_n\le t_0<T_{n+1}$. If $t_1-t_0\ge2\pi$, then among the first $2\pi$ of parameter there is a positive and a negative horizontal extremal phase, meaning a time with $\cos t=1$ and a time with $\cos t=-1$. The horizontal span is at least $2a(t_0+2\pi)\ge2a_{n+2}$, because every block has length at least $2\pi$. Containment in the disk of radius $R$ thus gives $R\ge a_{n+2}$.

The entire branch portion lies in $|y|\le b_n$. If $|p_y|>b_n$, all vectors from $p$ lie in one open half-plane. Otherwise
$$
 |y-p_y|\le2b_n<h(a_{n+2})\le h(R).
$$
The annular lower bound then forces $x-p_x$ to keep one strict sign. In either case the entire lift has oscillation at most half a turn. The same reasoning covers the endpoint at infinity by continuity.

For an interval of parameter length less than $2\pi$, split at interpolation boundaries and multiples of $\pi$. There is at most one interior interpolation boundary and at most two interior multiples of $\pi$, giving at most four pieces. On each open piece the derivative of $b(t)\sin t$ vanishes only when $\tan t=-b(t)/b'(t)$. The right side is positive and decreasing, and the tangent is strictly increasing on the unique positive half of that $\pi$-interval. Thus there is at most one critical point per piece, with no zero derivative where $\cos t=0$. After splitting at these points there are at most eight monotone pieces for the vertical coordinate. On each, split at a possible hit of $y=p_y$. The directions on each resulting portion are in a closed semicircle, hence the total angular oscillation is at most eight turns. The same holds for the negative branch.

Finally any proper connected arc of the Jordan curve is a concatenation of portions of the two branches and the three connecting segments. Cutting the circular parameter at their three main joins gives at most four portions, but an arc wrapping through its starting branch can meet that branch twice. In that case the other branch is complete and has the half-turn bound. Thus at most two branch portions cost eight turns each, with at most one other complete branch costing half a turn. Along the cap the cost is at most half a turn per straight segment, at most four such pieces if the cap is split. The total is below 20 turns. An entire curve contained in an annulus can be cut at a join for the same net-change estimate. Open subarcs follow by taking compact subarcs.

## Squares on every tail

Throughout each block $a/b\ge128$ by the endpoint inequalities and affine interpolation. In the first two turns the relative drop in either semiaxis, measured against its minimum over those turns, is at most $2/(M_n-2)\le10^{-4}$. The two minima occur together. Thus [A21](elliptic.md) gives a square on this part of each arm in every block. Their diameters tend to zero.

## Scope

This rules out deducing the desired annular conclusion solely from the endpoint data, large signed chord areas, or failure of Liouville regularity. A square-free hypothesis would have to be used geometrically before or during that extraction. Here the small scales contain very long, narrow, nested elliptical turns. They carry large signed area because their number is arbitrary, even while each turn passes too close to its center for any prescribed annular cutoff.

[Exact block calculation](../THINSPIRAL.md)
