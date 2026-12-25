# A93 · Graph arms at the closed 45-degree bound

Status: Proof draft

In [A92](shear.md) allow
$$
                       L=\sqrt 2-1,\qquad 2L+L^2=1 .
$$
Thus at each of two marks one arm, read away from its mark, may have all forward secant directions in a **closed** angular interval of width $\pi/4$, including both extremes. Assume the quarter-turn about each mark meets the curve only there. As before one can instead use the incident chord test and a short exterior ray opposite the graph direction at either mark.

**Claim.** The Jordan curve still inscribes a square.

We use two maps of a common parameter plane. Their inverses can have intervals of solutions at this bound. The argument will use all solutions for the side-of-curve test and just one solution for the final inequality.

## 1. Strict confinement at the selected mark

Suppose there is no square. Use [A92 §§1–2](shear.md), including its notation $\Gamma,\Omega,K$ for the curve, interior and closed disk. At the selected mark 0 the outgoing arm is an initial graph $y=f(x)$, extended constantly beyond both ends, with $f(0)=0$. Write $\beta$ for a short incoming arm. Every $Q=(q,y)\in\beta$ other than 0 admits $P=(x,f(x))$ on the outgoing arm with both
$$
           D=P+i(Q-P),\qquad C=Q+i(Q-P)
$$
interior. As $Q\to0$ these three points also tend to 0. The argument there needs only $L<1$ for confinement. In fact, locally on $K$ off 0,
$$
                      q>0,\qquad f(q)\le y<Lq.                   \tag{1}
$$
To check strictness, take any sufficiently near $Q\in\beta$ with $y=Lq$. Put $w=y-f(x)$. As in A92 (6), $q-x>-L|w|$. If $w\le0$ then $x\ge q$ and $|w|\le L(x-q)$, impossible. Thus $w>0$. But $C=(q-w,y+q-x)$ has ordinate strictly above $L(q-w)$, violating confinement. Equality is also impossible at an interior point or an open outgoing graph point, since a small vertical increase there stays in $K$.

## 2. Two proper maps with the same area formula

Use A92 (7) on the entire plane of $(x,X)$,
$$
\begin{aligned}
 F(x,X)&=(x+f(X)-f(x), f(x)+x-X),\\
 G(x,X)&=(X+f(X)-f(x), f(X)+x-X).
\end{aligned}
$$
They are proper since the bounded $f$ gives bounded perturbations of invertible linear maps. Each takes the diagonal bijectively to the graph and has no other preimages of graph points. Each takes $x>X$ above the graph and $x<X$ below it by the estimate using $L^2<1$ in A92 §3.

Both maps are onto and have connected fibers. For $F$ at fixed second output $v$, solve $X=x+f(x)-v$. For $G$ at fixed second output solve $X-f(X)=x-v$, uniquely since $L<1$. In either case $X$ is a continuous increasing function of $x$. For a positive increment of $x$ take the two secant slopes $a,b$ of $f$ at the changes of $x,X$. Write
$$
                    J(a,b)=1-a+b+ab\ge1-2L-L^2=0 .
$$
The first output divided difference with respect to $x$ is $J(a,b)$ for $F$ and $J(a,b)/(1-b)$ for $G$, by substitution. It is nonnegative, and the first output runs from $-\infty$ to $+\infty$ since $f$ is bounded. Its levels are closed bounded intervals, possibly single points.

The preimage of **any** connected subset under either map is connected. Indeed a proper map here is closed, and remains closed relative to the preimage and range of a subset. In a separation of a preimage the two parts would have disjoint relatively closed images by connectedness of the fibers, separating the subset.

Define a locally finite measure on the parameter plane by
$$
              d\mu=J(f'(x),f'(X))\,dx\,dX .
$$
The derivatives exist almost everywhere. Both $F$ and $G$ send $\mu$ to ordinary planar area. For a direct proof replace $f$ by $f_n=(1-1/n)f$, $n\ge2$. For each approximating pair this follows by the bi-Lipschitz calculation in A92 §3. Test each identity against an arbitrary continuous compactly supported function. All the preimages of its support lie in one compact set since the perturbations are uniformly bounded. The densities converge almost everywhere and are uniformly bounded, so dominated convergence proves the assertion. Only the two maps have been approximated. All the subsequent side tests use the original curve.

## 3. Which side contains all the solutions?

The only preimage of 0 under either map is $(0,0)$. By properness, all preimages of sufficiently near points lie arbitrarily close to $(0,0)$. For $Q=(q,y)$ near 0 on the punctured $\beta$ and $(x,X)$ any preimage under $F$, one has $x>X$ since $Q$ is strictly above the graph. If $X\le0$, then $f(X)=0$ and $q=x-f(x)>0$ implies $x>0$. Thus
$$
                  y/q\ge(1-L)/(1+L)=L
$$
contrary to (1). So both graph abscissae are positive and give genuine boundary points. Therefore $G(x,X)$ cannot lie on $\Gamma$, since that would give a nondegenerate square. By §2 the entire image under $G$ of the $F$ preimage of the short punctured arm is connected. It lies either wholly inside or wholly outside.

Suppose first that this image is inside. For points of the exterior sufficiently near 0 all preimages under $G$ have their $F$ values exterior. Indeed use a small connected exterior part of a Jordan–Schoenflies chart neighborhood at 0. Its preimage under $G$ is connected. The $F$ values there are near 0 and miss the curve. The open outgoing graph would force a graph value of $G$, and the other arm would force an interior value. These $F$ values include an exterior point, by taking points just below the open graph in the chart. More explicitly, as one approaches any fixed open graph point there from below, all preimages converge to its unique diagonal preimage. Both outputs are then below the graph in a neighborhood where the lower side is exterior.

Consequently $F$ interior and sufficiently near 0 implies $G\in K$, since $G$ is then also near 0. For $F$ on the nearby boundary the same inclusion holds directly by our assumption on $\beta$ and the fixed graph. We use the **closed disk** here. No null-area property of the Jordan boundary is needed.

Let $E=K\cap\overline B(0,r)\cap\{(u,v):u\le s\}$ for a fixed sufficiently small $r$ and $s>0$ tending to zero. By (1) these compact sets shrink uniformly to 0. Thus for small $s$, $F^{-1}(E)\subseteq G^{-1}(E)$, since $G$ is close to 0 on the first set and its first coordinate is no larger than that of $F$. Indeed $F_1-G_1=x-X$, nonnegative above or on the graph. The two preimages have the same finite $\mu$ measure by §2, so
$$
 \int_{F^{-1}(E)} G_1\,d\mu
   =\int_{G^{-1}(E)} G_1\,d\mu
   =\int_E u\,dA
   =\int_{F^{-1}(E)} F_1\,d\mu .
$$
Yet $F_1>G_1$ on the preimage under $F$ of the interior of $E$, which has positive $\mu$ measure since $E$ contains a nonempty open set. This is impossible.

Thus $G$ takes the preimage of the punctured arm to the exterior. Apply the same chart argument now to a small connected **interior** part of the chart. The $F$ values on its $G$ preimage miss $\Gamma$ and include points just above the open graph. Hence
$$
             G(z)\in\Omega\text{ sufficiently near }0
                 \quad\Longrightarrow\quad F(z)\in\Omega .       \tag{2}
$$
This holds for every parameter pair $z$ in question.

## 4. A non-strict comparison suffices

Let $g(u,v)=v-Lu$. Maximize $g$ over $K$ in a fixed small closed ball centered at 0 subject to $u\ge s$, with $s>0$ tending to zero. Exactly as in A92 §5, strict negativity in (1) makes the maximizers tend to 0. For small $s$ a maximizer $Q$ lies on $\beta$, since raising the ordinate improves $g$ at an interior or open graph point.

Use §1 to take $P=(x,f(x))$ giving $D,C$ interior. Choose any $z_*=(x_*,X_*)$ with $F(z_*)=Q$. At $x_*$ the corresponding $D$ lies on the graph. The expression
$$
                f(x)+Q_1-x-f(x+f(x)-Q_2)
$$
is nonincreasing in $x$, since an increase by $d>0$ increases it by at most $(2L+L^2-1)d=0$. Its value at $x$ is strictly positive, hence $d=x_*-x>0$. Thus
$$
                  C=G(z_*)+d(e,1),\qquad
                  e=(f(x)-f(x_*))/d\in[-L,L].
$$

Write $F_n,G_n$ for the strict approximations in §2 and $L_n=(1-1/n)L,\ e_n=(1-1/n)e$. Set
$$
                  z_n=G_n^{-1}\big(G_n(z_*)+d(e_n,1)\big).
$$
These parameters stay bounded. Along a subsequence they converge to some $z$ with $G(z)=C$. The inverse estimate of A92 §5 is a matrix inequality valid for **all** input increments of this form. For $(u_n,v_n)=F_n(z_n)-F_n(z_*)$ it gives
$$
                     u_n>0,\qquad
                     v_n\ge\frac{1-L_n}{1+L_n}u_n .
$$
Passing to the limit, $F(z)-Q=(u,v)$ satisfies $u\ge0,\ v\ge Lu$. The point $F(z)$ lies in $\Omega$ by (2), and stays within the fixed ball for small $s$, since $C\to0$ and every preimage of $C$ tends to 0. Its abscissa is at least $s$ and $g(F(z))\ge g(Q)$. Even equality is impossible because we can raise the ordinate at this interior point. This proves the claim.

The [exact example](../LIMITMAP.md) illustrates why a single-valued inverse at the limiting constant cannot be assumed. Its guide also proves the comparison directly by choosing the solution with largest first parameter. The comparison leaves curves outside the two-mark hypotheses unresolved.
