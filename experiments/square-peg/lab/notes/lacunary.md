# A46 · A square-free spiral with arbitrarily many turns

Status: Proof draft

A continuous path can wind arbitrarily many times in an arbitrarily thin circular annulus, carry arbitrarily large signed area after straight closure, and still have no square. We give a single spiral for which **even adjoining the full outward radial ray at the start** creates no square. This is useful for attaching finite sections to longer arcs.

## 1. The example

Measure angles in radians. For $M\ge10$ and $k\ge1$ put
$$
 d(t)=\exp(-M\exp(kt)),\qquad
 z(t)=(1+d(t))e^{it},\qquad t\ge0 .
$$
Let $E$ consist of the spiral and the ray of positive real numbers $x\ge1+d(0)$. Then $E$ contains no nondegenerate square. The limiting circle is **excluded**. The closure of $E$ contains that entire circle and of course has squares.

In particular the segment of spiral $0\le t\le2\pi N$ for any positive integer $N$ is a smooth embedded arc. Its diameter is at most $2(1+e^{-M})$, its angular change is $N$ turns, and the signed area of its straight closure exceeds $\pi N$. The width of the annulus is at most $e^{-M}$ independently of $N$. The construction supplies large winding without the two radial endpoint changes of [A45](plateau.md). It stays away from the origin, so there is no conflict with [A10](radial.md).

## 2. The two sides at a farthest vertex

The following calculation also applies to a general positive strictly decreasing $d$. Suppose $E$ contains a square. Order its vertices $P,Q,R,S$ by decreasing distance from zero. These distances are strictly ordered since each centered circle meets $E$ at most once. Write
$$
 r_V=|V|,\qquad d_V=r_V-1 .
$$
Give every point on the ray parameter zero, including its junction with the spiral. Then $t_P\le t_Q\le t_R\le t_S$.

The sums of squared radii at opposite pairs in any square are equal, by writing its vertices as the center plus or minus two vectors of equal length. The strict ordering makes $P,S$ opposite and $Q,R$ opposite. In particular
$$
 r_P^2-r_Q^2=r_R^2-r_S^2,\qquad
 d_P-d_Q\le d_R-d_S<d_R. \tag{1}
$$
The inequality follows on dividing by $r_P+r_Q>r_R+r_S$.

Rotate by $-t_P$. The two vectors from $P$ to $Q,R$ both have strictly negative first component since each endpoint has radius less than $r_P$. If $t_Q=t_P$, the vector to $Q$ is horizontal. If $t_R-t_P\le\pi$, both vectors have nonnegative second component. Either case makes their dot product strictly positive. Since these two vectors are perpendicular,
$$
 t_Q>t_P,\qquad t_R>t_P+\pi. \tag{2}
$$
In particular $Q,R,S$ are on the spiral. These observations also cover configurations with a corner far out on the attached ray. No bound on the size of the square has been assumed.

## 3. A quantitative exclusion test

Suppose $d$ is continuously differentiable and for positive constants $\epsilon,L,D$ satisfies
$$
 d(0)\le\epsilon,\qquad -d'(t)/d(t)\ge L,\qquad
 d(t+\pi)\le Dd(t)^2 . \tag{3}
$$
On a finite spiral the last condition is needed only when both times occur. Define $w=2\epsilon D$. The exclusion test is
$$
 w<1,\qquad
 w+\frac{(1+\epsilon)D}{L(1-w)}<1-w . \tag{4}
$$

Indeed $d_P<2\epsilon$ by (1) and (2), including when $P$ is on the ray. As $d(t_P)\le d_P$, we have
$$
 d_R\le Dd_P^2,\qquad d_R/d_P\le w .
$$
On the other hand, writing $\theta=t_Q-t_P$, we have $d_Q\le d_P e^{-L\theta}$. Hence
$$
 \theta\le \frac1L\log\frac{d_P}{d_Q}
 \le \frac{d_P-d_Q}{L d_Q}
 \le \frac{D d_P}{L(1-w)} .
$$
Compare the side $PQ$ by a radial segment followed by a circular arc at radius $r_Q$, and the side $PR$ by the radial difference. Then
$$
 \frac{|P-Q|}{d_P}
 \le w+\frac{(1+\epsilon)D}{L(1-w)}
 <1-w\le\frac{|P-R|}{d_P}.
$$
This contradicts equality of the two adjacent sides. The comparison works even for squares much smaller than the width of the full annulus.

## 4. Applying the test and computing the signed area

For the stated example $-d'/d=Mk e^{kt}$ and $d(t+\pi)=d(t)^{\exp(k\pi)}$. Hence (3) holds with $\epsilon=1/10$, $L=10$, $D=1$, since $\exp(k\pi)>2$ and $d<1$. In (4) the left side of the second inequality is $1/5+1.1/8<4/5$. This proves the assertion. Sharper rational bounds follow from $E(x)=1+x+x^2/2\le\exp(x)$ for $x\ge0$. In particular for $J=E(3k)\ge2$ one can take
$$
 \epsilon=1/E(M),\qquad L=Mk,\qquad D=1/E(M(J-2)).
$$

For $N$ full turns the two ends are on the same radial ray. The straight closing chord contributes zero to the centered integral. The signed area, counted with winding multiplicity, is
$$
 A_N=\frac12\int_0^{2\pi N}(1+d(t))^2\,dt .
$$
Under (3) the bound $d(t)\le\epsilon e^{-Lt}$ gives
$$
 N<\frac{A_N}{\pi}
 \le\min\left\{N(1+\epsilon)^2,\ N+\frac{2\epsilon+\epsilon^2/2}{6L}\right\}.
$$
After a direct similarity with scale $\lambda$ the area is $\lambda^2 A_N$. Thus for any prescribed small diameter and any prescribed large area one may first choose a sufficiently small scale and **then** choose the number of turns. The radius of the limiting circle before scaling is always one.

## Scope

This gives square-free arcs of bounded diameter with no finite bound on their signed areas. Each finite arc is smooth and Liouville regular. An infinite spiral on a circle of positive radius has no endpoint limit. It cannot be turned into a Jordan arc by adding a single endpoint.

[Exact comparisons without evaluating tiny radial gaps](../LACUNARY.md)
