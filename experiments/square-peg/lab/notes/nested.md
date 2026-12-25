# A22 · Nested ellipses with moving centers and axes

Status: Proof draft

This extends [the two-window argument](elliptic.md) to families of ellipses whose principal axes can turn and whose centers can move. There is no bound on the aspect ratio from above. The phase need not be monotone or of bounded variation.

## Statement

Let $E_t=c_t+L_t\overline{\mathbb D}$ for $0<t\le1$, with $c_t\in\mathbb R^2$ and $L_t$ a symmetric positive definite matrix, continuous in $t$. Assume
$$
 s<t\ \Longrightarrow\ E_s\subseteq E_t,\qquad
 c_t\to c_0,\qquad L_t\to0\quad (t\downarrow0).
$$
Assume the ratio of the semiaxes of every ellipse is at least a fixed $\lambda>1$. Let $z$ be a Jordan arc with $z(0)=c_0$ and $z(t)\in\partial E_t$. On positive times put
$$
 q_t=\det L_t,\qquad z(t)=c_t+L_t e_{\theta(t)},\qquad
 e_\theta=(\cos\theta,\sin\theta),
$$
using a continuous real phase in radians. If there is no square on this arc, then
$$
 |\theta(t)|=O(1+|\log q_t|),
$$
and the arc is Liouville regular. Consequently a Jordan curve assembled from finitely many such arcs (in either direction) and Liouville regular arcs inscribes a square.

## 1. Small relative growth of area bounds all motion in normalized coordinates

On a positive compact time interval assume the ratio of the largest to smallest $q_t$ is at most $1+\delta$, with $0<\delta<1$. The quantity $\pi q_t$ is area and is nondecreasing by nesting. At the initial time $s$ write $L_s=Q D Q^T$, with a rotation $Q$ and $D=\operatorname{diag}(A,B)$, $A\ge\lambda B$. In the coordinates $D^{-1}Q^T(z-c_s)$ the ellipses are
$$
 C_t+M_t^{1/2}\overline{\mathbb D},\qquad
 C_t=D^{-1}Q^T(c_t-c_s),\quad
 M_t=D^{-1}Q^T L_t^2 Q D^{-1}.
$$
Write $r_t(u)=\sqrt{u^TM_tu}$ for a unit vector $u$. The two support inequalities in directions $u,-u$ give, for times $v<w$,
$$
 r_w(u)-r_v(u)\ge |u\cdot(C_w-C_v)|. \tag{1}
$$
Thus $M_t$ is nondecreasing in the positive semidefinite order and starts at the identity. Since $\det M_t=(q_t/q_s)^2\le(1+\delta)^2$, both eigenvalues lie in $[1,(1+\delta)^2]$. Each coordinate of $C$ has variation bounded by $\delta$ by (1). Each positive semidefinite matrix increment has norm at most its trace, so
$$
 \operatorname{Var} C + \operatorname{Var}_{\rm op} M\le 2\delta+6\delta=8\delta. \tag{2}
$$

The normalized observed point has the form $C_t+M_t^{1/2}e_{\psi(t)}$. Apart from one constant rotation, the difference between this phase and $\theta$ has absolute value less than $\pi/2$. In fact
$$
 D^{-1}Q^T L_t Q=M_t^{1/2}R_t
$$
with $R_t$ a rotation. The trace of the left side is positive, as the product of two positive definite matrices has positive trace. The trace of the right side equals $\operatorname{tr}(M_t^{1/2})$ times the cosine of the rotation angle. Thus the latter can be taken continuously in $(-\pi/2,\pi/2)$. In particular $\operatorname{osc}\theta\ge5\pi$ implies $\operatorname{osc}\psi\ge4\pi$.

## 2. The crossing argument in the physical plane

For sufficiently small $\delta=\delta(\lambda)>0$, suppose the phase oscillation on this interval is at least $5\pi$. Use physical coordinates after translation by $c_s$ and rotation by $Q^T$, so a normalized point $(X,Y)$ corresponds to $(AX,BY)$. The anisotropic normalization is used only to estimate locations. Squares are tested in the physical coordinates.

For $\lambda\le A/B\le128$, each actual point divided by $B$ is within $O(128\delta)$ of $((A/B)\cos\psi,\sin\psi)$ by (2). The compact transversality argument of [the companion proof §4](elliptic.md) works verbatim, since its uniform Taylor estimate uses only this error at the four matched phases.

For $A/B\ge128$ extract the two half-turn passages of $\psi$ as in §2 there. At the two horizontal phases one has $X=\pm1+O(\delta)$. On $|X|\le3/4$ the sign of $Y$ agrees with the sign of $\sin\psi$ since $(X,Y)$ is uniformly $O(\delta)$ from the unit vector $e_\psi$. Trim to crossings from $-3A/4$ to $3A/4$, reversing one as needed. On the two crossings $0<\nu y\le1.01B$ for small enough $\delta$.

For each physical test window $A/4\le|x|\le A/2$ write the normalized upper and lower branch heights as $\nu F_\nu(C,M;X)$, $X=x/A$, where $\nu=\pm1$. These functions are smooth in $C,M,X$ on a fixed neighborhood of $(0,I)$ for the indicated compact range of $X$. Indeed they are the two separated real roots in the vertical coordinate of
$$
 ((X,Y)-C)^TM^{-1}((X,Y)-C)=1
$$
with sign adjusted so $F_\nu>0$. At $(0,I)$ they are both $\sqrt{1-X^2}$. Shrinking the neighborhood, we therefore have uniformly
$$
 F_\nu\ge .8,\qquad |\partial_X F_\nu|\ge1/5,\qquad
 \operatorname{sign}\partial_X F_\nu=-\operatorname{sign}X,
$$
and a common finite Lipschitz constant $K$ in the variables $C,M$ with their norm sum.

Use exactly the **first-hit right windows, then last-hit left windows** of the companion proof §2. In each of the two horizontal ranges there are $m\ge A/(32B)$ candidate windows of length $4B$. Charge each time interval the variation of $C$ plus that of $M$ in (2). On each side the sum of these charges for both arcs is at most $16\delta$. Thus choose one window per side costing at most $512\delta B/A$. For any two candidate points in the same row of a chosen window the error of holding the ellipse fixed when comparing the physical absolute heights is at most $512K\delta B^2/A$.

At a solution of the horizontal equations of [§1 there](elliptic.md), the horizontal separation of the two points in each row is at least $1.6B$ on either test face. The absolute height change for a fixed ellipse is thus at least $.32B^2/A$, with opposite signs at the two faces. Choose $\delta$ with $512K\delta<.32$. The sign test proves the existence of a physical square.

Choose $\delta$ small enough for the estimates in both ranges. It follows that a square-free arc has phase oscillation less than $5\pi$ on every product band $q_1(1+\delta)^{-j-1}\le q_t\le q_1(1+\delta)^{-j}$. Telescoping gives the claimed logarithmic bound.

## 3. A primitive with no smoothness assumption

Translate to $c_0=0$. Put $e=e_{\theta(t)}$, $v=Le$ and $[u,w]=\det(u,w)$. Write $z=(x,y)$. The claimed primitive $F(0)=0$ is
$$
 2F(t)=xy-[c,v]-q\theta
 -\int_0^t[c,dc]-2\int_0^t[v,dc]-\int_0^t[v,(dL)e]
 +\int_0^t\theta\,dq . \tag{3}
$$
For smooth data this follows from $2y\,dx=d(xy)-[z,dz]$, $[c,dv]=d[c,v]+[v,dc]$ and $[Le,L\,de]=q\,d\theta$.

The unnormalized version of (1) gives bounded variation of the center coordinates and monotonicity of $L^2$ in the positive semidefinite order. Its positive square root $L$ is also nondecreasing in this order. For example use
$$
 T^{1/2}=\frac1\pi\int_0^\infty T(T+sI)^{-1}s^{-1/2}\,ds.
$$
This follows by diagonalization and the scalar integral. Each integrand is order preserving since $T(T+sI)^{-1}=I-s(T+sI)^{-1}$ and inversion reverses positive definite order. The latter follows by congruence reducing one matrix to $I$ and diagonalizing the other. Hence the entries of $L$ have bounded variation by the trace estimate. The first three integrals in (3) consequently converge absolutely, and so does the fourth since $|\theta|=O(1+|\log q|)$ and $q$ pushes $dq$ to Lebesgue measure. Formula (3) is continuous at zero.

### Approximating a compact interval away from zero

Here are details ensuring that approximation preserves embeddings even when centers and axes move. Fix a compact interval $[s,1]$, $s>0$. Write $T=L^2$ in the physical plane and choose $m>0$ with $T\ge m I$ throughout. For $0<\eta<1$, interpolate $T,c,\theta$ linearly on a common time mesh of size at most $\eta$, fine enough that $\|T_{i+1}-T_i\|\le\eta m$ for adjacent mesh values. Denote the interpolants with tildes and take
$$
 T^\eta(t)=\widetilde T(t)+\eta m tI,\qquad
 c^\eta(t)=\widetilde c(t)/(1+\eta),\qquad L^\eta=(T^\eta)^{1/2}.
$$
These data and the interpolated phase converge uniformly to the original data.

On a mesh segment of length $\ell$ fix a unit vector $u$ and let $r_i=\sqrt{u^TT_i u}$, $r^\eta=\sqrt{u^TT^\eta u}$. Then $r^\eta\le(1+\eta)r_i$ since $T^\eta\le T_i+2\eta m I$. Thus
$$
 (r^\eta)'=\frac{(r_{i+1}-r_i)(r_{i+1}+r_i)/\ell+\eta m}{2r^\eta}
 >\frac{r_{i+1}-r_i}{(1+\eta)\ell}\ge |u\cdot(c^\eta)'|.
$$
Every support value increases strictly, hence the approximating ellipses are strictly nested, proving injectivity. The point on the ellipse corresponding to the interpolated phase has nonzero velocity on each closed mesh piece, with one-sided derivatives at the ends. At any given time, use its outward unit normal $u$. The projection on $u$ touches the support value there and has the same derivative, which is positive. For mesh endpoints apply the same argument to the smooth local extension of that piece. The square root of a positive definite matrix is smooth on that open cone, also immediate in dimension two from the formula $(T+\sqrt{\det T} I)/\sqrt{\operatorname{tr} T+2\sqrt{\det T}}$.

The approximations are therefore finite concatenations of $C^1$ embeddings, with primitives given by ordinary integration, by [Asano–Ike, Proposition 2.6](https://arxiv.org/abs/2609.11598v3). Formula (3) on $[s,1]$ holds for their primitive differences by piecewise differentiation. The entries of $L^\eta$, the coordinates of $c^\eta$ and $q^\eta=\det L^\eta$ have uniformly bounded variations by the preceding support and trace arguments. Uniform convergence of these integrators and continuous integrands gives uniform convergence of all indefinite Stieltjes integrals on $[s,1]$. To verify this directly, replace a limiting integrand uniformly by a step function, bound the errors by the common variation bound and use uniform convergence of integrators on the finitely many steps. Lemma 2.1 of the same paper now gives Liouville regularity on $[s,1]$ with primitive differences as in (3).

Finally reparametrize $[s,1]$ linearly on $[0,1]$. As $s\downarrow0$, uniform continuity gives convergence of both the arcs and their normalized primitives to $z,F$. Lemma 2.1 proves the result at zero. Asano–Ike, Propositions 2.6–2.7 and Theorem 1.1 give the closed-curve consequence.

**Limitation.** The theorem uses nesting and the fixed lower bound $\lambda>1$ on the ratio of the semiaxes. General Jordan arcs need not admit such a family of ellipses.

[Exact checks on sampled ellipses](../NESTED.md)
