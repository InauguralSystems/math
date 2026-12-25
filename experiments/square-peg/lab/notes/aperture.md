# A109 · When the exterior determines both parities

Status: Proof draft

Assume that the positively traversed Jordan curve $\Gamma$ has no inscribed square in any order. A support point lies on the boundary of its convex hull. A **gap** below is the closure of a component of the nonsupport set, including its two supporting endpoints. Denote the diameter of $\Gamma$ by $L$.

**Conclusion.** The two formal possibilities in [A108 §5](outside.md) can be distinguished under a geometric hypothesis. If every gap has diameter at most $L/C$, where $C=1.47093107587\ldots$ is defined exactly in §4, the exterior count $J$ alone gives
$$
                    D\equiv J,\qquad S\equiv1+J\pmod2.             \tag{1}
$$
Here $J$ counts diagonal contacts with $R$ strictly outside for which the lifted angle at $P$ between the directions to $U,Q$ is nonprincipal. In particular $1/C=0.67984150746\ldots$. The same conclusion holds if each larger gap fails either of the tests below. This determines which interior alternative occurs under the hypothesis. The independent equality asked for in [A81](route.md) remains open.

## 1. A necessary condition for a nonzero correction

Use the orientation and counts of A108. The square $U,P,Q,R$ is counterclockwise, with $U,P,Q$ on $\Gamma$. Write $\Omega$ for the open interior. At a boundary point $P$, take a continuous lift $\phi_P$ of the direction on the closed Jordan disk punctured at $P$. Let $e_P(V,W)$ be the lift difference from $V$ to $W$ minus the principal difference, divided by $2\pi$.

The signed correction in $D=-J+K$ is
$$
                 K=y_I[e_P(U,Q)=0,\ e_P(U,R)\ne0].
$$
The subscript requires $R\in\Omega$. At these contacts $e_P(Q,R)=e_P(U,R)$ since the geometric ray to $R$ bisects the right angle. If $K\ne0$, some gap $G$ of diameter $d$ and one fixed sign $\sigma\in\{1,-1\}$ pass **all** of the following tests.

* $L<Cd$.
* Every $V\in\Gamma\setminus G$ lies in an **open** disk with diameter endpoints in $G$.
* At every supported $V\notin G$ there are three points $Y_1,P,Y_2$, in this order along $G$, such that for $j=1,2$
$$
 (P-V)\cdot(Y_j-V)<0,\qquad \sigma\det(P-V,Y_j-V)>0.             \tag{2}
$$
Thus the angular excursion seen from each such support goes strictly beyond a right angle on both branches at the middle point. The choice of sign is common to all supports.

More precisely, for **each** $V\in\Gamma\setminus G$ one can take a contact with $P$ in the open gap, and points $X_1,X_2$ in that gap, one on each side of $P$ in the arc order, with
$$
               X_j=V+\sigma i t_j(P-V),\qquad 0<t_j<1.            \tag{3}
$$
The sign $+1$ uses $V=U$ and the side count $x_I$. The sign $-1$ uses $V=Q$ and $z_I$. Equation (2) also works at nonsupported $V$ outside $G$. We use support only to simplify the polygon test.

## 2. Forcing the two crossings

Split the selected contacts by the open nonsupport arc of $P$. The nonprincipal difference forces $P$ off all supports since at a support the directions of the closed disk lie in one semicircle. On each compact gap band the labels are locally constant and only finitely many gaps occur. The same holds on the truncated three-gap domains of A81. On a part with nonzero diagonal count, the three-gap identity gives a nonzero side count, fixing $\sigma$.

Fix any $V$ off this closed gap. Use the two ends of the gap and $V$ as marks on the six-leg loop in A81. They need no support assumption for invariance of the prescribed-pair degree. Just one leg lets $P$ run in the open gap. On this leg $V$ is fixed, as in [A95 §2](onegap.md). Its nonzero count supplies the required contact, where
$$
                   R=V+\sigma i(P-V),\qquad e_P(V,R)\ne0 .
$$
This step uses only that the side count of the selected class is nonzero. The rest applies to any incident class having the indicated angular defect, even if the other angle at $P$ fails the triangle test.

Join $V$ to $R$ by a path in the closed disk with all points after the start in $\Omega$, using a Jordan disk chart. Close the path by the straight segment $RV$. This loop has winding $e_P(V,R)$ about $P$. Indeed the first path supplies the lifted difference and the straight return subtracts the principal angle. At either endpoint of $G$ the winding is zero, since the loop misses it and lies in the closed convex hull. Each branch of $G$ from $P$ to an endpoint must therefore meet the loop, by local constancy of winding off the loop. Only the open segment $VR$ is possible. This proves (3).

For strictness, displace the return segment a little, using the following arc from $V$ to $R$ in reverse,
$$
                 V+t(R-V)-\epsilon t(1-t)(P-V),\quad 0\le t\le1 .
$$
For sufficiently small $\epsilon>0$ the winding at $P$ and at the two endpoints is unchanged by positive clearance. Each branch still meets the open displaced arc. Those hits are $Y_j$ in (2). The negative dot product places $V$ strictly inside the disk of diameter $PY_j$. This proves both geometric tests.

As a consequence, every disk of radius $r$ containing $G$ gives a concentric disk of radius $\sqrt2 r$ containing $\Gamma$. For any chord of $G$, the squared distance of its midpoint from the center plus the squared half-length is at most $r^2$ by the parallelogram law. The sum of those two lengths is at most $\sqrt2 r$.

## 3. Why the diameter estimate is stronger

The estimate only uses (3), with a **common sign**, at two points realizing $L$. If a diameter endpoint already lies in $G$, take $P=X=V$ for that endpoint with any $0<t<1$. This convention is solely for the estimate.

Scale to $d=1$, conjugate if needed to get sign $+1$, and rotate so that $V_2-V_1$ is positive real. Now the index $j$ labels the two diameter ends, with one witness $P_j,X_j$ per end. In terms of $\theta_j=\arctan t_j$, interchange the ends and turn by $\pi$ if necessary so that
$$
      0<\theta_2\le\theta_1<\pi/4.
$$
Translate to $P_1=0$. Solving (3) gives
$$
 V_j=\cos\theta_j\, e^{i\theta_j} X_j
             -i\sin\theta_j\, e^{i\theta_j}P_j .
$$
Write $u=\cos\theta_2\,e^{-i\theta_2}$, $v=\cos\theta_1\,e^{-i\theta_1}$ and $\delta=\theta_1-\theta_2$. Projection on the real axis gives
$$
 L\le\sin\theta_2+u\cdot X_2-v\cdot X_1,
 \qquad |X_1|,|X_2|,|X_2-X_1|\le1 .                             \tag{4}
$$
If $\theta_2\ge\pi/6$, bound the last two terms by $|v|+|u-v|=\cos\theta_1+\sin\delta$. The full bound increases strictly with $\theta_1$ and is nonincreasing in $\theta_2$ by differentiation. It is strictly below $1/2+1/\sqrt2+\sin(\pi/12)$.

If $\theta_2\le\pi/6$, put $\zeta=e^{i\pi/3}$, $M=|u-\bar\zeta v|$, and $N=(u-\bar\zeta v)/M$. The last two terms of (4) are at most $M$. To see this use
$$
  u=\lambda N+\nu\bar\zeta N,\qquad
  -v=\mu\zeta N-\nu\bar\zeta N .
$$
For $\alpha=\cos\theta_2$, $\beta=\cos\theta_1$, $k=\cos\delta-\sin\delta/\sqrt3$, direct multiplication gives
$$
 \lambda=\alpha(\alpha-\beta k)/M,\qquad
 \mu=\beta(\beta-\alpha k)/M,\qquad
 \nu=\frac{\alpha\beta\sin(\pi/3+\delta)}{M\sin(\pi/3)} .
$$
All are nonnegative since $\beta-\alpha k=\sin\delta(\alpha/\sqrt3-\sin\theta_2)\ge0$. Their sum is $M$. Apply the three distance inequalities in (4) to the terms with coefficients $\mu,\lambda,\nu$ respectively.

For fixed $\theta_2$ this $M$ increases strictly as $\theta_1$ increases to $\pi/4$. In fact
$$
      2M=|2\zeta u-1-e^{-2i\theta_1}|.
$$
The vector $2\zeta u-1$ has positive imaginary part and nonnegative real part $\cos(\pi/3-2\theta_2)-1/2$. Thus the included angle increases to at most $\pi$.

## 4. The exact cutoff

At $\theta_1=\pi/4$ put $a=(1+\sqrt3)/2$. The upper bound becomes
$$
   F(\theta)=\sin\theta+
      \sqrt{1/2+a\cos\theta(\cos\theta-\sin\theta)},\qquad \theta=\theta_2 .
$$
Its value at $\pi/6$ equals the bound of the first case. Define $C=F(\arctan t)$ for the unique root in $(0,1/\sqrt3)$ of
$$
       2(1+t^2)+4a(1-t)=a^2(1+2t-t^2)^2 .                      \tag{5}
$$
This is the maximum of $F$ on $[0,\pi/6]$. Indeed the left side decreases strictly there in the variable $t$, and the right side increases strictly. The difference goes from positive to negative and has the sign of $F'(\arctan t)$ by differentiation. This proves $L<Cd$ after restoring scale.

The constant is sharp **for the two directed witnesses alone**. In (4) take $\theta_2=\arctan t$, $X_2=N$, $X_1=\zeta N$, $P_2=i e^{-i\theta_2}$ and let $\theta_1$ increase to $\pi/4$. The direction of $P_2$ lies between those of $N$ and $\zeta N$. In the frame with positive axis $e^{-i\theta_2}$ the angle of $N$ is the argument of $\alpha-\beta e^{-i(\pi/3+\delta)}$, between $\pi/6$ and $\pi/2$ since $\alpha\le2\beta\cos\delta$ by $\tan\theta_1\tan\delta\le1$. Thus all pair distances among the four witnesses are at most one. Their resulting $V_2-V_1$ has real projection tending to $C$, which suffices by the proven upper bound. Sharpness for a whole contact family is unknown.

For exact rational comparisons let $z=C^2$. It is the unique root between $2$ and $9/4$ of
$$
 P(z)=256z^6-2560z^5+8640z^4-11200z^3+4504z^2-900z+81 .
$$
Here are details for verification. By (5) one has $0.45313<t<0.45314$, giving $2<z<9/4$ by substitution. Eliminate $t$ between (5) and
$$
              (2t+a(1+2t-t^2))^2=4z(1+t^2).
$$
Taking the resultant with $2a^2-2a-1$ in $a$ gives, up to a nonzero constant, $(4z^2-8z+1)P(z)$. The quadratic has no root in the interval. The coefficients of $(1+4x)^6P(2+x/(1+4x))$ in **ascending** order are
$$
        -599,\ -10828,\ -71496,\ -181696,\ 51904,\ 1013760,\ 1264896 .
$$
One sign change and opposite signs at the ends prove uniqueness. Thus in this interval the strict size test is exactly $P(L^2/d^2)<0$.

## 5. The two signed corrections

There is a useful refinement before either sign is excluded. Write $t_0=e_P(U,Q)$, and put
$$
 \begin{aligned}
 X&=x_I[t_0=0,\ e_P(U,R)\ne0],&
 Z&=z_I[t_0=0,\ e_P(Q,R)\ne0],\\
 W&=-x_E[t_0=0]-z_E[t_0\ne0],&
 J&=y_E[t_0\ne0].
 \end{aligned}
$$
The first row uses only the contacts selected for $K$. The second uses only exterior data. In the entry convention of A108 one has the **integer** identities
$$
                 S=W-X+Z,\qquad D=-J-X-Z .                       \tag{6}
$$
Indeed $X+Z+K=0$ by the three-gap relation on that class. For the other equation, the two prescribed endpoints of an $x_I$ contact cannot both be bad on the supported loop. On the part of the weak side locus where the first endpoint is bad, the signed minimum argument of A81 gives $x_I[U\text{ bad}]+z_I[P\text{ bad}]=0$. Thus
$$
       S=x_I-x_I[P\text{ bad}]+z_I[P\text{ bad}].
$$
At $P$ the test fails precisely when $t_0\ne0$ or the extra direction fails with $t_0=0$. Subtract these two disjoint parts and apply A108 (8) to the terms using only $t_0$. This proves (6).

By §2 a nonzero $X$ forces a gap passing the tests for sign $+1$, and a nonzero $Z$ does so for sign $-1$. Thus the absence of the first sign alone implies $S+D=W-J$. Absence of the second alone implies $S-D=W+J$. When both fail we get $K=0$, $S=W$ and $D=-J$. Reducing modulo two and using A81 gives (1). The second formal table of A108 §5 has $K=-1$ and is excluded in this case. The first table still passes this obstruction. Nothing here asserts it is realizable.

## 6. Checks on polygons

For a polygon the [exact checker](../APERTURE.md) tests disk coverage on **whole edges**. For fixed $V$, minimizing $(A-V)\cdot(B-V)$ over pairs in $G$ only requires vertex pairs by separate affinity. Along $V=V_0+s w$ all these functions have the common quadratic term $|w|^2s^2$. The lower envelope of their remaining affine parts has rational breakpoints. Between successive breakpoints the minimum is strictly convex, so testing the breaks and vertices suffices. At the two gap endpoints equality is permitted since the endpoints belong to $G$.

At any supported polygon vertex $V$ off $G$, all directions to $G$ lie in a closed semicircle. For sign $+1$ choose the smallest angle between the two witnesses $Y_1,Y_2$ of (2), and for sign $-1$ the largest. This extremum is attained at an intervening vertex, since angles vary monotonically on each straight edge. On each side of that vertex the opposite extremum is also attained at a vertex. The middle vertex is nonsupported, hence strictly inside the semicircle. Thus both strict inequalities persist and vertex triples suffice. The test samples the supported vertices for (2). Passing those finite tests is only necessary.
