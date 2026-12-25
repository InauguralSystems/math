# A21 · Squares on thin elliptical turns

Status: Proof draft

An ellipse with a very large ratio of semiaxes passes close to its center twice per turn. A test that requires an entire turn to stay in a fixed round annulus can miss this case. We use two short horizontal intervals, chosen after observing the paths. The estimate is uniform as the ratio of semiaxes tends to infinity.

## Theorem

For every $\lambda>1$ there is an $\epsilon_\lambda>0$ with the following property. On a compact interval take continuous functions $a,b>0$ and a continuous phase $\theta$ in radians. Let $A=\min a$, $B=\min b$. Suppose
$$
 A\ge\lambda B,\qquad
 \operatorname{Var}(a)\le\epsilon_\lambda A,\qquad
 \operatorname{Var}(b)\le\epsilon_\lambda B,\qquad
 \operatorname{osc}\theta\ge 4\pi.
$$
Then the image of
$$
 z(t)=(a(t)\cos\theta(t),\ b(t)\sin\theta(t))
$$
contains a nondegenerate square. The phase may reverse arbitrarily. Differentiability and injectivity are unnecessary for this finite test. In the thin case $A/B\ge128$ one may use $\epsilon=10^{-4}$.

Consequently let $a,b$ be continuous nondecreasing semiaxes on $[0,1]$, vanishing at zero and positive elsewhere. Suppose $a(t)\ge\lambda b(t)$ for all $t>0$, and let $\theta$ be any continuous real phase on $(0,1]$. If the resulting Jordan arc with $z(0)=0$ has no square, then
$$
 |\theta(t)|=O(1+|\log(a(t)b(t))|),
$$
and the arc is Liouville regular. A finite cyclic concatenation of such arcs and Liouville regular pieces inscribes a square, allowing separate translations, rotations and reversals.

## 1. A crossing test for arbitrary continuous paths

Suppose we have two continuous paths $P_\nu(t)=(x_\nu(t),y_\nu(t))$ for $\nu=+1,-1$ drawn from left to right, with $0<\nu y_\nu\le1.01B$. Write $c_-<c_+$ for two test coordinates. Each arc begins at horizontal coordinate $c_--2B$ and ends at $c_++2B$.

Choose a time $t_{\mu\nu}$ independently on the arc $P_\nu$ for each $\mu=+1,-1$. Use $P_{\mu\nu}$ for the four points obtained, angular brackets for the average over the four signs, and
$$
 U=\langle\mu P\rangle,\qquad V=\langle\nu P\rangle,\qquad
 W=\langle\mu\nu P\rangle .
$$
For a further variable $c\in[c_-,c_+]$ consider the four equations
$$
 G_{\mu\nu}=x_{\mu\nu}-c-\mu V_y+\nu U_y=0. \tag{1}
$$
Assume that at every solution of (1) with $c=c_-$ we have $W_y>0$, and at every solution with $c=c_+$ we have $W_y<0$. Then there is a square.

Indeed the horizontal offsets $\mu V_y-\nu U_y$ are signed half-differences of an upper and a lower ordinate, of absolute value at most $1.01B$. Hence (1) has strict opposite face signs in each time coordinate. Apply Brouwer to the box with each time updated by subtracting its $G_{\mu\nu}$ and clamping, and $c$ updated by adding $W_y$ and clamping. At a fixed point (1) holds, so the assumed signs exclude the ends of the $c$ interval. Thus $W_y=0$. Equation (1) gives $W_x=0$, $U_x=V_y>0$ and $V_x=-U_y$. Since $\langle P\rangle,U,V,W$ give the coefficients in the basis $1,\mu,\nu,\mu\nu$, the four points are $\langle P\rangle+\mu U+\nu V$ with $V$ the positive quarter-turn of $U$. This proves the test.

More generally suppose all differences of an upper ordinate and a lower ordinate lie in $[2d,2D]$ with $d>0$. Each offset has sign $\mu$ and magnitude in $[d,D]$, as follows by expanding the two averages. Also $V_y\ge d$. Orient each path so that its initial abscissa is strictly less than $c_--D$ and its final abscissa strictly greater than $c_++D$. These conditions give the same strict time face signs and noncollapse. One can also reverse both required signs of $W_y$ by subtracting it in the update of $c$. All time variables run over compact intervals. There is no need to choose a solution of (1) continuously in $c$.

## 2. Choosing two narrow windows when $A/B\ge128$

Write $\epsilon=10^{-4}$. After reversing time if necessary, take a passage of $\theta$ from its minimum to its maximum. Its range contains $[2k\pi,2(k+1)\pi]$ for some integer $k$. Extract successive passages of the positive and negative half turns, trimming each from the last hit of its initial phase before the first hit of its final phase. The two portions have disjoint time interiors. The positive portion goes from at least $A$ to at most $-A$ in the horizontal coordinate, the negative one in the reverse direction. Reverse the first portion. In each portion trim to a crossing from $-3A/4$ to $3A/4$ with intermediate horizontal coordinates in that open interval. This gives left-to-right arcs $P_+,P_-$ as in §1, with the indicated strict vertical signs.

In each of
$$
 [-A/2,-A/4],\qquad [A/4,A/2]
$$
place $m=\lfloor A/(16B)\rfloor\ge A/(32B)$ adjacent windows of length $4B$. The two arcs need not be graphs. For each **right** window $[l,r]$ and each arc take the time interval from the first hit of $l$ to the first hit of $r$. These intervals have disjoint interiors on each arc since first hits are ordered. For a window sum over the two time intervals the variation of $a$ divided by $A$ and of $b$ divided by $B$. The sum of these costs over all right windows is at most $4\epsilon$ (in fact $2\epsilon$ suffices). Select one right window of cost at most
$$
 4\epsilon/m\le128\epsilon B/A. \tag{2}
$$
End each arc at its first hit of the right edge of this selected window. On the portions up to those endpoints use **last** hits for the left windows. These too are ordered. Select a left window with the same bound (2) and start each arc at the last hit of that window's left edge before its chosen endpoint.

Every remaining visit to the interior of the selected right window lies between the two first hits used for that window. Every remaining visit to the interior of the selected left window lies between its two last hits. These statements do not require the two selected time intervals to be disjoint. This order of selection avoids any restriction on backtracking.

## 3. Opposite signs at the two windows

Take $c_-,c_+$ to be the window centers. At a solution of (1) on either end face, all four horizontal coordinates belong to the interior of that window. There
$$
 \nu y_{\mu\nu}=f(a,b;x_{\mu\nu}),\qquad
 f(a,b;x)=b\sqrt{1-x^2/a^2}.
$$
In particular their absolute heights are at least $\sqrt3 B/2$. Consequently $V_y\ge\sqrt3 B/2$ and
$$
 x_{+\nu}-x_{-\nu}=2V_y\ge\sqrt3 B.
$$

Throughout each window, $A/4\le |x|\le A/2$. At fixed semiaxes the derivative of $f$ in $x$ has magnitude at least $B/(5A)$ and sign opposite to $x$. The absolute derivatives in $a,b$ are at most $B/A,1$ respectively. For the two points on any one arc the error in comparing both heights using the same semiaxes is therefore at most $128\epsilon B^2/A$, by (2). This is smaller than the horizontal contribution $\sqrt3 B^2/(5A)$. Thus on the left face the right point of each row has strictly larger absolute height than its left point. On the right face it has strictly smaller absolute height. Since
$$
 4W_y=(y_{++}-y_{-+})-(y_{+-}-y_{--}),
$$
the required signs hold. Section 1 proves the theorem for $A/B\ge128$.

This argument is uniform in the aspect ratio. The number of candidate windows grows proportionally to $A/B$, compensating for the decreasing slope of the ellipse on its long sides.

## 4. Ratios in a compact subinterval of $(1,\infty)$

For completeness, the remaining range $\lambda\le A/B\le128$ follows from the transversality computation for the square on an ellipse, as in [Jandhyala, Lemma 16.1](https://hexagonmath.org/pdf/2612.02851v1). We include the details to allow a phase which is not monotone.

Divide coordinates by $B$, write $k=A/B$, and take a passage of the phase from a minimum $l$ to a maximum $h$ with $h-l\ge4\pi$, reversing time if necessary. For the reference ellipse $(k\cos\psi,\sin\psi)$ choose four phases $\psi_{\mu\nu}\in[l+\pi,h-\pi]$ with
$$
 \cos\psi_{\mu\nu}=\frac{\mu}{\sqrt{1+k^2}},\qquad
 \sin\psi_{\mu\nu}=\frac{\nu k}{\sqrt{1+k^2}} .
$$
Use the same $U,V,W$ as above and let $G=(W,V-JU)$ with $J$ rotation through a positive right angle. For independent phase increments $d_{\mu\nu}$ the reference map has $G(0)=0$. Its derivative at zero sends $d$ to
$$
 Md=\big(-u\langle\mu d\rangle,\ v\langle\nu d\rangle,
 (v-u)\langle d\rangle,\ (u+v)\langle\mu\nu d\rangle\big),
 \quad u=\frac{k^2}{\sqrt{1+k^2}},\quad v=\frac1{\sqrt{1+k^2}}.
$$
It is invertible since $u>v>0$ and the four sign functions are a basis. The inverse norms are uniformly bounded on the compact ratio range. Reference Taylor remainders are uniformly quadratic. Hence choose a fixed sufficiently small $0<\delta<1$ and then a sufficiently small $\epsilon_\lambda\le10^{-4}$ so that on $\|d\|_\infty\le\delta$, for any four points with the specified perturbed phases and normalized semiaxes in $[k,k(1+\epsilon_\lambda)]$ and $[1,1+\epsilon_\lambda]$,
$$
 \|M^{-1}G-d\|_\infty<\delta/2,\qquad U_x>0.
$$
Indeed perturbing the semiaxes costs $O(128\epsilon_\lambda)$ per point and the unperturbed $U_x$ at zero is at least $1/\sqrt2$.

Take four independent time variables on the phase passage and four increment variables in the $\delta$-box. Update each time by adding $\psi_{\mu\nu}+d_{\mu\nu}-\theta(t_{\mu\nu})$ and clamping to its interval. Update $d$ by subtracting $M^{-1}G$ computed at the actual four points and clamping to its box. Brouwer gives a fixed point. First the strict endpoint signs on the time variables force the four target phases exactly. Only then apply the displayed estimate to exclude increment faces, giving $G=0$ and a nondegenerate square. This completes the theorem.

## 5. The monotone semiaxis consequence

Put $q=ab$ and $q_0=q(1)$. Partition the product range into the overlapping-at-endpoints bands
$$
 q_0(1+\epsilon_\lambda)^{-j-1}\le q\le q_0(1+\epsilon_\lambda)^{-j},\qquad j\ge0 .
$$
Their time preimages are compact intervals away from zero. Since both factors are nondecreasing, neither factor increases by more than a ratio $1+\epsilon_\lambda$ within a band, and the two minima occur at the same end. Thus the variation hypotheses hold. On a square-free arc the lift oscillation in each band is less than $4\pi$. Telescoping gives $|\theta(t)|=O(1+|\log q(t)|)$.

The primitive of $y\,dx$ vanishing at zero is
$$
 F(t)=\frac{q(t)}4\sin 2\theta(t)-\frac{q(t)\theta(t)}2
 +\frac14\int_0^t \sin 2\theta\,(b\,da-a\,db)
 +\frac12\int_0^t\theta\,dq . \tag{3}
$$
For smooth functions this follows by differentiation. The first integral converges absolutely since $a,b$ are bounded monotone functions. The second converges absolutely by the logarithmic bound and the fact that a continuous nondecreasing $q$ pushes its measure $dq$ to Lebesgue measure on its range. The pointwise terms tend to zero at the origin.

Here are approximation details for continuous phases. At a cutoff $s>0$ keep all three functions for $t\ge s$. On $[0,s]$ replace $a,b$ by $t a(s)/s,t b(s)/s$ and the phase by $\theta(s)$. This is a straight connector, whose interior lies strictly inside the ellipse at $s$ and hence misses the rest of the curve. For this truncated arc the phase is continuous on the closed interval. Approximate the two semiaxes uniformly by smooth functions vanishing at zero with strictly positive derivatives, for instance their Bernstein polynomials plus $t/m$, and approximate the phase uniformly by smooth functions. The resulting paths are $C^1$ embeddings by strict nesting. At positive times taking the dot product of the velocity with $(\cos\theta/a,\sin\theta/b)$ gives $(a\prime/a)\cos^2\theta+(b\prime/b)\sin^2\theta>0$. At zero the two positive derivatives suffice.

The primitives of these approximations converge uniformly to (3) for the truncated data. Indeed the Stieltjes measures of each semiaxis and of their product are positive, have bounded masses, and converge weakly to the corresponding atomless measures by uniform convergence of the distribution functions. Integration of a continuous function up to a variable endpoint converges uniformly, as seen by approximating the integrand uniformly by step functions. This also handles the uniformly converging integrands here.

As $s\downarrow0$, the truncated paths converge uniformly to the original one. The connector's primitive has absolute value at most $q(s)/2$. On $[s,1]$ the truncated formula differs from (3) by a constant tending to zero by continuity at zero, and on $[0,s]$ both tend uniformly to zero. Taking a diagonal sequence proves Liouville regularity. The closed-curve conclusion follows from [Asano–Ike, Propositions 2.6–2.7 and Theorem 1.1](https://arxiv.org/abs/2609.11598v3).

The result uses a fixed pair of axes and a controlled change of the semiaxes. It does not cover unrestricted long turns of arbitrary shape.

[Exact polygonal test of the signs in §1](../ELLIPTIC.md)
