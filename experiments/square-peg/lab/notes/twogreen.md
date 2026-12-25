# A114 · Recovering a boundary degree from area

Status: Proof draft

**Question.** Can an integral involving just the area occupied by a Jordan disk recover a signed contact count? Yes, if the contact class is separated. We first give the global identity, then localize it. Neither step needs a square-peg theorem. No boundary length or variation bound is used.

## 1. Two projections of the corner pair

Let $\Gamma$ bound a Jordan domain $\Omega$, with positive traversal $p$ of period one. Write $J$ for positive quarter-turn and $I$ for the identity matrix. Prescribe two points $X,Y$ and complete the square by $P,R$ as follows. The first row has order $X,P,Y,R$, the second $X,Y,P,R$.
$$
\begin{array}{c|cc|cc}
 &P&R&L&\epsilon\\\hline
 \text{diagonal}&(X+Y+i(X-Y))/2&(X+Y-i(X-Y))/2&-I/2&-1\\
 \text{side}&Y+i(Y-X)&X+i(Y-X)&I+J&1
\end{array}
$$
The linear map $\Lambda:(X,Y)\mapsto(P,R)$ has real determinant one. Inverting the diagonal row exchanges its two formulas. The side row is its own inverse. Set
$$
       \mathcal V=\Lambda(\Omega\times\Omega),\qquad
       \mathcal B=\Lambda(\Gamma\times\Gamma).
$$

For a smooth compactly supported function $H(P,R)$ define
$$
       \mathcal A(H)=\int_{\mathcal V}\sum_{a,b=1}^2
                         L_{ab}\,\partial_{P_a}\partial_{R_b}H\,dP\,dR.
                                                                    \tag{1}
$$
For a smooth boundary this is the signed area of either projection with the stated sign,
$$
   \mathcal A(H)=\int_{\Gamma^2}H(P,R)\,dP_1\wedge dP_2
          =\epsilon\int_{\Gamma^2}H(P,R)\,dR_1\wedge dR_2 .         \tag{2}
$$
Both integrals use the two boundary clocks in the order $X,Y$. For an arbitrary Jordan curve (1) is the limit of (2) along smooth inner approximations. In particular the distribution (1) is supported on $\mathcal B$.

**Proof.** Write $P=MX+NY$ and $R=SX+TY$. On the product of the curves, substitution gives
$$
        dP_1\wedge dP_2=\sum_{a,b}L_{ab}\,dX_a\wedge dY_b
                         =\epsilon\,dR_1\wedge dR_2 .
$$
For instance in the side case the first determinant on tangent vectors $u,v$ is $u\cdot v-\det(u,v)$. In each variable Green's formula replaces integration against the vector differential with integration of $J\nabla$ over the interior. Since $J^tLJ=L$, applying it twice gives the operator $\nabla_X^tL\nabla_Y$ on the composite function. The two pure Hessians drop out because $MLN^t$ and $SLT^t$ are skew. Multiplication gives $MLT^t+(SLN^t)^t=L$ for both rows. This proves (1) by the chain rule and the unit Jacobian.

For the limit take interior conformal circles tending to the Jordan boundary. The boundary extension gives uniform convergence as traversals and the increasing interiors converge in measure to $\Omega$. The integral of the fixed bounded mixed derivative converges. A test supported off $\mathcal B$ misses the approximating boundary pairs eventually, proving the support assertion.

The two factors may also independently use exterior conformal approximations, enclosing sets decreasing to the **closed** disk. Thus there are four choices of occupancy in (1) if the trace has positive area. Section 3 shows that they give exactly the same localized degree.

## 2. A calibration by the disk's own overlaps

Set $Q=-I$ in the side case and $Q=J$ in the diagonal case, so $P-R=Q(X-Y)$. Let $l=1$ for sides and $l=-1/2$ for diagonals, the scalar part of $L$. For $w\in\mathbb R^2$, $s>0$ take
$$
       H_s(P,R)=\tfrac12\log(|P-R-Qw|^2+s^2),
$$
with a smooth cutoff equal to one near the bounded closed image of the two disks. Then the very same functional recovers the **overlap with any translate**,
$$
       \lim_{s\downarrow0}\mathcal A(H_s)
                 =-2\pi l\,|\Omega\cap(\Omega+w)|.                  \tag{3}
$$
At $w=0$ the values are $-2\pi|\Omega|$ for sides and $\pi|\Omega|$ for diagonals.

Indeed the mixed Hessian is minus the ordinary Hessian of the logarithm in the difference variable. Its contraction with the skew part of $L$ vanishes. The Laplacian is $2s^2/(|P-R-Qw|^2+s^2)^2$. On returning to $X,Y$, Fubini gives the convolution at $w$ of the overlap function with $-l$ times that radial kernel. The overlap is continuous by translation continuity in $L^1$. The kernel has mass $2\pi$ and its mass off each fixed neighborhood of zero tends to zero. This proves (3). The limiting prescription fixes $s$ during the boundary approximation, then lets $s$ decrease. No classical integral of a singular function along a rough boundary is required.

## 3. Integer multiples of area

Let $B,G$ be bounded open rectangles. Suppose
$$
             \mathcal B\cap(\overline B\times\partial G)=\varnothing .
                                                                    \tag{4}
$$
In other words when $P$ lies in the closed first rectangle, $R$ cannot hit the boundary of the second. Take the signed degree $d$ of the two-clock map $(x,y)\mapsto P(p(x),p(y))$ at any point of $B$, counting just roots with $R\in G$. Condition (4) and compactness isolate that class throughout $B$. The degree is independent of the point.

For $P\in\partial B,R\in\partial G$, let $(X,Y)=\Lambda^{-1}(P,R)$, and use outward unit normals $n_B,n_G$. Then
$$
 \boxed{\displaystyle d|B|=
   \int_{\partial B\times\partial G}
        \mathbf1_\Omega(X)\mathbf1_\Omega(Y)\,
        n_B(P)^t L n_G(R)\,ds_P\,ds_R .}                          \tag{5}
$$
Either interior indicator can independently use the closed disk instead.

To prove this take $H=f(P)g(R)$ with $f,g$ smooth mollifications of the rectangle indicators at sufficiently small scale. The separation in (4) holds on a neighborhood of the entire compact product. Thus $g$ is constant with the appropriate value zero or one near every relevant root. On smooth approximations of the two curves the degree remains $d$ throughout the support of $f$, by homotopy and compactness. The signed area formula in (2) gives $d\int f=d|B|$. Passing to the limit at fixed mollification scale proves the equality with (1), for any of the four occupancy choices.

The gradients of the two test functions are the mollified negative normal measures on the edges. On an edge pair with positive unit tangents $u,v$, the kernel is $u^tLv$. It is also the Jacobian of $Y$ in the two edge coordinates. The Jacobian of $X$ has the same magnitude, by the inverse formulas of §1. Thus if the kernel is nonzero both maps are invertible affine maps there. Small independent translations of the edges change each composed indicator by a quantity tending to zero in $L^1$ of the parameter rectangle, by change of variables. The product has the same property. Pairs with zero kernel contribute nothing. Fubini and the limit of the mollifications now give (5), even for positive-area traces.

A nonzero $d$ has a geometric cost. On the product of the two rectangle boundaries, the set with $X,Y$ **strictly inside** and kernel of sign $d$ has product length at least $|d||B|/\|L\|$. This follows by retaining just the terms of that sign. There is an equally large set with at least one endpoint **strictly outside** and opposite kernel sign. Indeed the integral of the kernel alone is zero. Subtract (5) for the two closed disks from that integral. This distinction does not assume that the trace is null.

For polygons the reciprocal equality of the two projected integrals holds even if (4) fails. The left side is then the integral in (2) over clock pairs with $P\in B,R\in G$, instead of $d|B|$. On each product of original edges where the Jacobian of $P$ is nonzero, that of $R$ is also nonzero, justifying convergence of both mollifications almost everywhere. On all other edge pairs the area term vanishes.

## 4. An observer along a side

A version needed for [A111](sight.md) uses only one computed point. For fixed $0<t\le1$ write
$$
      W_t=X+it(Y-X),\qquad Y=W_t+(1+i/t)(X-W_t).
$$
Let $O$ be a target. On the fiber $W_t=O$ select any locally constant integer weight. As $X$ determines $Y$ on the fiber, the weight can be represented by a smooth compactly supported function $g(X)$ constant near each part of the fiber. Indeed the finitely many different weight classes project to disjoint compact sets. Write $d$ for the sum of their signed degrees with these weights.

For any sufficiently small disk $B$ about $O$,
$$
 d|B|=-\int_{\partial B}\int_{\mathbb R^2}
          \mathbf1_\Omega(X)\mathbf1_\Omega(Y)\,
          n_B(W)^t(tI+J)\nabla g(X)\,dX\,ds_W,                    \tag{6}
$$
where $Y=W+(1+i/t)(X-W)$. Either occupancy choice works as in §3.

For detail, the pullback of area in $W_t$ has matrix $L_t=tI+t^2J$ on the two tangents. Use the double Green calculation on $f(W_t)g(X)$, with $f$ supported near $O$. In variables $(W,X)$ the pure $W$ Hessian cancels by skew symmetry of $(I-tJ)L_t(tJ)^t$. The mixed matrix including the inverse volume factor is $tJ L_t^t/t^2=tI+J$. The weight stays locally constant near the relevant fibers for all nearby targets by compactness. The signed area formula and the same approximation give
$$
 d\int f=\int\mathbf1_\Omega(X)\mathbf1_\Omega(Y)\,
                  \nabla f(W)^t(tI+J)\nabla g(X)\,dX\,dW.
$$
After integration in $X$ the vector paired with $\nabla f$ is continuous in $W$ by translation continuity of the second indicator in $L^1$, since the linear part in $X$ is invertible. Mollifying the indicator of $B$ proves (6). The observer disk may need to shrink when the selection changes. No positive lower bound on its size is implicit here.
