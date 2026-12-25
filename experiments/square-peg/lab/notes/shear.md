# A92 · A square from one graph at each of two marks

Status: Proof draft

Let $\Gamma$ be a Jordan curve, $\Omega$ its interior and $K$ its closed Jordan disk. Suppose there are two distinct marks such that at **each** mark

* rotating the curve a quarter turn about the mark gives a curve meeting the original only at that mark, and
* the initial part of **one** of the two incident arms is a graph in some orthonormal coordinates with Lipschitz constant
$$
                           L<\sqrt2-1.                            \tag{1}
$$

**Claim.** The curve inscribes a square. The chosen arms at the marks may be different. In particular, under the rotation hypothesis a single regular $C^1$ arm at each of the two marks suffices, with no regularity on the other arms or away from the marks.

Read the graph away from its mark. Condition (1) says exactly that the directions of its forward secants lie in a closed angular interval of width strictly less than $\pi/4$. Use the bisector as positive horizontal direction. A regular one-sided $C^1$ parametrization gives this after shortening the arm, by continuity of its nonzero endpoint derivative. The Lipschitz version does not even require a tangent ray.

## 1. The selected mark

Assume there is no square. By [A91 §§1 and 3](onearm.md) the two marks pass the incident chord test, and one of them, say 0, has the following property. For **every** point $Q$ sufficiently near 0 on the incoming arm there is $P$ on the complementary arm with
$$
                  D=P+i(Q-P),\qquad C=Q+i(Q-P)
                      \quad\text{in }\Omega.                       \tag{2}
$$
Here $P$ tends to 0 on the outgoing arm as $Q\to0$. We can assume that the graph is the outgoing arm. Indeed reflecting the plane and reversing traversal interchanges the two arms, and using the reflected $Q,P$ in this order exchanges the reflected $D,C$. A91 supplies the property with either point prescribed.

Use direct coordinates in which the graph, traversed positively from 0, is $y=f(x)$ for $0\le x\le r_0$ and $f(0)=0$. Extend $f$ constantly on both sides to all real $x$. Keep the bound (1). Write $\beta$ for the incoming arm near 0.

We will first show that the **entire** local punctured disk satisfies
$$
                     x>0,\qquad f(x)\le y\le Lx.                  \tag{3}
$$
The subsequent argument uses a map between the two corners opposite a side on the graph. It preserves area and moves points above the graph to the left.

## 2. Confinement of the other arm

A short open negative horizontal ray is exterior. Indeed the two exterior rotated graph arms from A91 §3 have equations $x=-f(y)$ for $y\ge0$ and $x=f(-y)$ for $y\le0$. In a small square centered at 0 they form a graph between the horizontal sides. A sufficiently small punctured neighborhood of 0 in $K$, taken in a Jordan disk chart, is connected and misses this graph. It is on the right side since it contains points of the positive outgoing graph. This excludes the short negative ray.

In fact the argument allows the following replacement at either mark. Require just the incident chord test of A91 and that a sufficiently short negative horizontal ray be exterior in the chosen graph coordinates. The first condition supplies §1. The second is all we use from the rotation test locally.

Extend the outgoing graph across 0 by the negative ray. Then
$$
                         y\ge f(x)                                \tag{4}
$$
on $K$ near 0. Indeed a small connected interior part of a chart neighborhood misses the graph and meets its upper side next to the outgoing arm by positive orientation. Take its closure. The inequality is strict in $\Omega$ and on the nearby punctured $\beta$ by disjointness.

Take $Q=(q,y)$ on $\beta$, $P=(x,f(x))$ as in (2), both sufficiently near 0. Put $w=y-f(x)$, so
$$
             D=(x-w,f(x)+q-x),\qquad C=(q-w,y+q-x).              \tag{5}
$$
By (4) at $D$,
$$
                q-x> f(x-w)-f(x)\ge -L|w|.                      \tag{6}
$$
If $q\le0$ then $y>0$ and $D_y\le -(1-L)x<0$. Thus $D_x>0$ since $f$ vanishes on the negative ray. This gives $-Lx<w<x$, contradicting (6). Consequently $q>0$ for all nearby points of $\beta$ other than 0. The same positivity holds locally on $K$ off 0. On each sufficiently small centered circle the extreme arguments on $K$ with the negative ray as cut occur on $\Gamma$, since an interior point can move a little around the circle. Both boundary arms have positive abscissa.

If $y>Lq$ at arbitrarily near points of $K$, maximize $y-Lq$ on the part with $q\le s$ in a fixed small closed ball as $s\downarrow0$. Here $q$ denotes the horizontal coordinate. These compact parts shrink uniformly to 0 by the positivity just proved. Each positive maximum is attained at a point $Q$ on $\beta$, since a vertical increase improves the value at an interior point, and the outgoing graph gives nonpositive values. For (5) at this $Q$ we must have $w>0$. Otherwise $Lx\ge f(x)\ge y>Lq$, so $x>q$ and $|w|<L(x-q)$, violating (6). But $C$ is in the ball for small $s$, $C_x=q-w<q$ and
$$
                    C_y-LC_x=y-Lq+q-x+Lw>y-Lq
$$
by (6), a contradiction. This proves (3). This step uses only $L<1$.

## 3. The map from a graph side

For independent real $x,X$ put $P=(x,f(x)), D=(X,f(X))$ and solve the square equations for the other two corners. The maps of $(x,X)$ obtained are
$$
\begin{aligned}
    F(x,X)&=(x+f(X)-f(x),\ f(x)+x-X),\\
    G(x,X)&=(X+f(X)-f(x),\ f(X)+x-X).
\end{aligned}                                                    \tag{7}
$$
They give $Q,C$, respectively. Both are bi-Lipschitz homeomorphisms of the plane. To check this, for a difference of input pairs use secant slopes $a,b$ of $f$ in the respective coordinates $x,X$ (zero for zero increment). The matrices taking the input difference to the two output differences are
$$
             \begin{pmatrix}1-a&b\\1+a&-1\end{pmatrix},
             \qquad
             \begin{pmatrix}-a&1+b\\1&b-1\end{pmatrix}.
$$
Both have determinant $-J$ where
$$
                  J=1+b-a+ab\ge1-2L-L^2>0.                     \tag{8}
$$
The matrices and their inverses are uniformly bounded. The two maps are injective with closed images by the lower Lipschitz bounds, and their images are open by invariance of domain.

Define $T=G\circ F^{-1}$. This homeomorphism preserves planar area. Indeed $F,G$ have equal absolute Jacobians almost everywhere, so the area formula applied to the same preimage gives equality of the areas. Equivalently interpolate $f$ on increasingly fine uniform meshes. The induced maps $T_n$ preserve area by the same determinant calculation on the affine pieces and converge locally uniformly to $T$, with uniform inverse bounds and $T_n(0)=0$. Integration against compactly supported continuous functions gives the result.

The map $T$ fixes the graph pointwise. Above the graph it strictly decreases the abscissa. In fact for $Q=F(x,X)$ the sign of $Q_y-f(Q_x)$ is the sign of $x-X$, since
$$
               |f(Q_x)-f(x)|\le L^2|x-X|.
$$
The analogous statement holds for $C=G(x,X)$ using $X$ in place of $x$ in this estimate. Thus $T$ preserves each side of the graph. The abscissa changes by $X-x$.

## 4. Which side contains the image of the incoming arm?

For every sufficiently near $Q\in\beta\setminus\{0\}$, $T(Q)$ cannot belong to $\Gamma$. The two graph points given by $F^{-1}(Q)$ tend to 0, but we must also check their abscissae are positive, since the graph extension on the left is auxiliary.

Write $Q=(q,y)$ and $F^{-1}(Q)=(x,X)$. We have $x>X$ by §3. If $X\le0$, then $f(X)=0$, so $q=x-f(x)>0$ implies $x>0$, and $y=f(x)+x-X\ge(1-L)x$. This gives
$$
              \frac yq \ge \frac{1-L}{1+L}>L,
$$
contrary to (3). Hence $x>X>0$ and (7) gives genuine graph points. If $T(Q)$ were on the curve they would complete a nondegenerate square.

By connectedness the image of a short punctured $\beta$ is either wholly interior or wholly exterior. In the exterior case, $T^{-1}$ maps all sufficiently near interior points into the interior. Indeed the inverse image of a small connected interior chart neighborhood of 0 avoids $\Gamma$, because $T$ fixes the graph and sends the other local arm to the exterior. The inverse image stays near 0 by continuity. It meets the interior next to a fixed point of the open graph, since $T$ preserves its two sides. Hence it lies in the interior.

In the interior case the identical argument on the exterior side, using a plane Jordan–Schoenflies chart, gives $T^{-1}$ taking the exterior near 0 into the exterior. Thus $T$ takes the interior near 0 into the interior by openness. This would force a contradiction with area. Take a small open ball centered at 0 where the above conclusions hold, and let $E$ be its intersection with $\Omega$ and $x<s$ for small $s>0$. The set has positive area and shrinks uniformly to 0 as $s\downarrow0$ by (3), choosing the closed ball inside the neighborhood where $x>0$ off 0. Therefore $T(E)\subset E$ for small $s$, by strict decrease of the abscissa. Area preservation gives equality up to a null set, contradicting
$$
              \int_{T(E)} x\,dA=\int_E (Tz)_x\,dA(z)
                                   <\int_E x\,dA .
$$
We have proved
$$
              T^{-1}(Z)\in\Omega\qquad
                   (Z\in\Omega\text{ sufficiently near }0).      \tag{9}
$$

## 5. A slope estimate and the contradiction

Fix
$$
                        L<m<\frac{1-L}{1+L}.
$$
Such a choice is possible by (1). By (3), $g(u,v)=v-mu$ is strictly negative on the local punctured disk. On the intersection of $K$ with a fixed small closed ball and $u\ge s$, maximize $g$ as $s\downarrow0$. The maxima tend to 0 and the maximizing points tend to 0 by compactness and strict negativity away from 0. For small $s$ they miss the outer sphere. They cannot be interior or on the open graph, since a slight vertical increase would increase $g$ while staying in $K$. Thus we obtain $Q$ on $\beta$.

Take $P=(x,f(x))$ giving (2) at this $Q$. Write $(x_*,X_*)=F^{-1}(Q)$. At $x_*$ the predicted $D$ lies on the graph. As $x$ increases, the quantity
$$
        D_y-f(D_x)=f(x)+Q_x-x-f(x+f(x)-Q_y)
$$
strictly decreases, since its increment for a positive step $d$ is at most $(2L+L^2-1)d$. Consequently $x<x_*$. Writing $d=x_*-x>0$, the difference between $C$ and the graph completion is
$$
                    C-T(Q)=(e,1)d,\qquad e=\frac{f(x)-f(x_*)}d\in[-L,L].
$$

We check that $T^{-1}$ takes any such increment to one strictly increasing **both** the abscissa and $g$. Use the two matrices of §3, now with secant slopes $a,b$ between $G^{-1}(T(Q))$ and $G^{-1}(C)$. Solving the second matrix equation and applying the first gives
$$
  (\Delta_1,\Delta_2)=\frac{T^{-1}(C)-Q}d,\qquad
  \begin{aligned}
       J\Delta_1&=1-a+b+e(1-a+ab),\\
       J\Delta_2&=1+b+ab+e(a-ab-b).
  \end{aligned}
$$
For fixed $a,b$ in these formulas the coefficient $1-a+ab$ is positive. Thus $J\Delta_1$ is at least its value at $e=-L$, minimized in turn at $b=-L,\ a=L$ since $1-La>0$ and $-1+L+L^2<0$. This minimum is $(1-L)(1-2L-L^2)>0$. Also $\Delta_2/\Delta_1$ decreases with $e$, since the matrix taking $(e,1)$ to $(\Delta_1,\Delta_2)$ has determinant one by (8), giving derivative $-1/\Delta_1^2$. At $e=L$,
$$
        J((1+L)\Delta_2-(1-L)\Delta_1)
          =(a+L)(1+L+b-bL)\ge0 .
$$
Consequently $\Delta_2/\Delta_1\ge(1-L)/(1+L)>m$, as required.

By (9), $T^{-1}(C)$ is interior. It tends to 0 and has larger abscissa and larger $g$ than $Q$. This contradicts the choice of $Q$ and proves the claim.

The [exact checker](../SHEAR.md) accompanies the argument. The bound in (1) ensures strict inequalities in (8) and §5. This proof gives no conclusion at the equality threshold or for two arbitrarily folding arms at the selected mark.
