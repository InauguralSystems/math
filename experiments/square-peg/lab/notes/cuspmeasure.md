# An area test with one controlled graph

Status: Proof draft

## 1. A one-sided bound on turning

At the inward tip of [L187](cuspray.md) suppose the lower graph $f$ is 1-Lipschitz and, for almost every ordered pair $0<X<x$ sufficiently near zero,
$$
             \arctan f'(x)-\arctan f'(X)\le\pi/4.                  \tag{1}
$$
The upper graph $b$ can be any continuous graph above it starting at the same point. Under exclusion of all-good inscribed squares **every sufficiently short arc between disk contacts containing the tip strictly has value zero**. Reflection and reversal allow the corresponding test on $-b$ instead.

For instance (1) holds if $f$ has Lipschitz constant at most $\sqrt2-1$, or if it is monotone and 1-Lipschitz. It also permits a large drop in slope. The order in (1) matters. We use the common area construction of [L116](limitmap.md), with an extension on just one half of the parameter plane.

Consequently there is a positive cyclic all-good square if every point meets at least one of the alternatives of [L184 §1](coneband.md) or the present two-graph test. Indeed the single noncontact point of [L183](capchain.md) must fail the earlier alternatives and have arbitrarily short odd arcs through it. This includes regular graph arms with a common tangent ray at the tip when one derivative tends to zero in the tangent frame. Mere convergence of the direction from the tip need not bound secants along an arm.

## 2. Which bank contributes?

Suppose $\mu(I)\ne0$ for such an arc. For now use only the 1-Lipschitz bound. In L187 let $q$ be the upper abscissa, $x$ the lower one, $h=b(q)-f(x)$ and $d=x-q$. The positive diagonal reading supplies
$$
                b(q)-b(q-h)<d<f(x)-f(x-h)\le h
$$
for every sufficiently small $q>0$, with $0<h<\min(q,x)$. In particular
$$
                         b(q)<q .                                \tag{2}
$$
Otherwise $b(z)-z$ on a small initial interval has a nonnegative maximum at a positive $q$, contradicted by the strictly larger value at $q-h$.

Now use the positive horizontal ray, thus $u>0,v=0$ in L187 (2) on the square face. Write
$$
 \begin{aligned}
 S&=(Y,C)=(q-h,b(q)-d),\\
 Q&=(X,D)=(x-h,f(x)-d).
 \end{aligned}
$$
Then $0<Y<q$, $C<b(Y)$ and $Q$ lies on the lower graph or, only when $d<0$, on the upper one. The tip $Q=0$ is impossible. It would give $x=h$, $Y=-d=-f(x)\le h$ and $C=h$, contradicting (2). These two selections are disjoint and compact on each sufficiently small compact positive $q$ interval. Their signed degrees are therefore separately constant.

The **upper selection has degree zero**. Otherwise the continuation argument of L187 §5 gives a compact connected set of upper hits from collapse to $q=q_1$ for some small $q_1>0$. At each positive hit
$$
         0<X<Y<q,\qquad b(Y)>b(q),\qquad b(Y)>b(X).               \tag{3}
$$
Indeed $C=b(q)-d=b(X)+h$. The $q$ projection covers $[0,q_1]$. Thus $b$ is strictly negative on $(0,q_1]$, since any nonnegative maximum at positive $q$ contradicts (3). The $X$ projection also covers some $[0,X_1]$ with $X_1>0$. Maximize $b$ on $[s,q_1]$ as $s\downarrow0$. All maximizers tend to zero by strict negativity. Eventually a maximizer is an $X$ in this projection, and now the **larger** argument $Y$ contradicts maximality.

Thus the lower selection has full degree $-\mu(I)$. In particular at every small $q>0$ there are $0<X<x$ with $t=x-X=h$, $w=f(x)-f(X)=d$ such that
$$
 \begin{aligned}
       F(x,X)&=(x-w,f(x)+t)=(q,b(q)),\\
       G(x,X)&=(X-w,f(X)+t)=(Y,C),\qquad 0<Y,\quad C<b(Y).
 \end{aligned}                                                     \tag{4}
$$
This conclusion, including the signed selection, holds without (1).

## 3. The two maps at the closed bound

Extend $f$ constantly on either side of a short closed interval where the assumptions hold. For $x>X$ use the maps (4). For $x\le X$ set **both** maps equal to $(x,f(x)+x-X)$. They agree continuously on the diagonal. On the ordered half-plane their common negative determinant, meaning minus the Jacobian determinant, is
$$
      J=1-u+v+uv,\qquad u=f'(x),\quad v=f'(X).
$$
It is nonnegative almost everywhere by (1), also across either constant extension. Indeed its sign is that of $\cos\theta-\sin\theta$ for $\theta=\arctan u-\arctan v\in[-\pi/2,\pi/2]$.

Both maps take $x>X$ strictly above the graph. The vertical excess is at least $t-|w|\ge0$. Equality requires $|w|=t$. For $F$ only $w=-t$ could give equality, forcing slopes $-1$ on $[X,x]$ and $+1$ on $[x,x+t]$. For $G$ only $w=t$ could give equality, forcing $-1$ on $[X-t,X]$ and $+1$ on $[X,x]$. Each contradicts (1) on a set of pairs of positive measure. Below the diagonal in the sense $x<X$ the common extension is strictly below the graph. Thus each graph point has its unique diagonal preimage.

We give the details needed for the possible degeneracy $J=0$. First replace $f$ by $\lambda f$ for $0<\lambda<1$. On the ordered half-plane the corresponding density
$$
                  J_\lambda=1-\lambda u+\lambda v+\lambda^2uv
$$
has a uniform positive lower bound for fixed $\lambda$. For $u\le v$ use $1-\lambda^2$. For $u>v$ the angle difference for the scaled slopes increases strictly with the scale up to 1, since $z/(1+\lambda^2 z^2)$ is increasing on $[-1,1]$. Use compactness of the allowed slope pairs.

Each scaled map is a homeomorphism. At fixed vertical output $y$ solve
$$
       X=x+\lambda f(x)-y\quad(F),\qquad
       X-\lambda f(X)=x-y\quad(G).
$$
In each case $x>X$ corresponds to $y>\lambda f(x)$. On each component of that open set of $x$, the horizontal output has derivative $J_\lambda$ or $J_\lambda/(1-\lambda v)$ respectively for almost every $x$ at almost every $y$. This follows by the chain rule and Fubini under the bi-Lipschitz change from $(x,X)$ to $(x,y)$. The outputs are Lipschitz in $x$ here, so integrating gives a uniform strict increase on every compact subinterval, first for almost every $y$, then for all $y$ by continuity. At finite component ends the horizontal output equals the input, and infinite ends remain infinite since $f$ is bounded. This gives a bijection of that component onto itself. On the remaining level points use the common extension. Properness now gives the homeomorphism claim.

The maps converge uniformly on compact sets as $\lambda\uparrow1$. Preimages of a fixed bounded set stay uniformly bounded, since the second coordinate bounds $x-X$ and the first then bounds both parameters. The limits are proper surjections with connected fibers. Indeed for two preimages of a point, take inverse images under the approximating homeomorphisms of small closed balls about the point with radii tending to zero slowly enough to contain both images. A Hausdorff limit along a subsequence is a connected subset of the fiber containing both preimages. Preimages of connected sets are therefore connected by the closed-map argument of L116 §2.

Both limit maps send the same measure to ordinary area. Use density $J$ on $x>X$ and 1 elsewhere. For the scaled maps this is the area formula for Lipschitz homeomorphisms with density $J_\lambda$ and 1 respectively on the two halves. Test against any continuous compactly supported function and pass to the limit by dominated convergence using the uniform preimage bound.

## 4. A strict decrease in the first moment

All preimages of points tending to zero approach the origin, by properness and the unique graph preimage. Take the connected $F$ preimage of a sufficiently short punctured upper bank. Somewhere on it $X>0$ and $G$ is interior by (4) and strict graph separation. These two properties hold throughout. They are relatively open. At a relative limit with $X=0$ we would have $G=(-f(x),x)$, impossible in the local closed strip by (2) and $|f(x)|\le x$. At a limit with $X>0$ a boundary value of $G$ would be on the upper graph. This gives an all-good square with corners $F,G,(X,f(X)),(x,f(x))$ by the vertical cuts of L187 §4. This proves relative closedness.

For clarity, take a small connected exterior part of a Jordan–Schoenflies neighborhood of zero. Its $G$ preimage is connected, and all corresponding $F$ values are near zero. They miss the boundary. An upper $F$ would force an interior $G$, and a lower $F$ would put $G$ on the same graph point. Some $F$ values are exterior by the common extension just below the open lower bank. So all are exterior. Consequently for $F$ in the closed disk sufficiently near zero, $G$ is in the closed disk too. Here $G$ is automatically near zero, and the chosen exterior part contains all sufficiently near exterior points.

Let $E$ be the closed strip over $[0,s]$ for small $s>0$. The preceding inclusion and $F_1-G_1=x-X\ge0$ on the upper half of the mapping, including its diagonal, give
$$
                         F^{-1}(E)\subseteq G^{-1}(E).
$$
These sets have the same finite measure by §3. Therefore the integrals of $F_1$ and $G_1$ over the first set with this measure both equal the first horizontal moment of $E$. Yet $F_1>G_1$ on the preimage under $F$ of its nonempty interior, which has positive measure. This contradiction proves §1.

In the [exact examples](../CUSPMEASURE.md) reversing the allowed slope order can give negative density. In that case equal signed integrals no longer justify the step from inclusion to equality up to a null set. An unrestricted second graph together with such reversals on the first remains open here.
