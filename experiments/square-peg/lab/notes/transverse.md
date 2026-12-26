# A2 · A square from one winding arc and a transverse displacement

Status: Proof draft

The inner path may be a straight segment starting at the origin. Only the middle arc needs to wind. If a square is missing and the outer crossing is straight, the inner part of the curve must stay in a narrow strip.

## Test

Fix an origin $O=0$, a scale $r>0$ and $0<d\le r/10$. For a path avoiding $0$, write $H$ for the range of a continuous argument lift in turns. Use continuous paths on compact intervals.

- $T$ goes from radius $1.3r$ to $1.6r$ and stays between these radii.
- Each of $P_1,P_2$ stays between radii $r$ and $r+d$ and satisfies $H(P_i)\ge H(T)+7/6$. Every radius on $P_1$ exceeds every radius on $P_2$.
- $Q$ goes from $0$ to $X_*$ inside the closed disk of radius $r/2$.
- Set $D=(r+d)^2-r^2$. Whenever $Y$ on $T$ satisfies
$$
 2r^2\le |Y|^2+|X_*|^2\le 2(r+d)^2,
$$
it satisfies $\operatorname{Im}(\overline Y X_*)>D/2$. A uniform reversed bound $<-D/2$ also suffices by reflection.

Then the paths jointly contain a square, one vertex per path, with $Q,T$ giving opposite vertices. Its side is at least $(\sqrt7-1)r/(2\sqrt2)>0.58r$.

The middle paths can come from one arc of strictly monotone radius with angular range greater than $2(H(T)+7/6)$. Split a passage from minimum to maximum angle into two closed subpassages separated by a small gap, and label the outer one first.

A second version drops the ordering of $P_1,P_2$ entirely and allows $P_1=P_2$. Replace the start $0$ of $Q$ by a point $X_0$ satisfying the negative bound where $|Y|^2+|X_0|^2$ lies in the indicated interval. Keep the positive bound at $X_*$. The whole path must still stay within radius $r/2$.

## Proof

Choose independent parameters on the four paths. Write $a,b$ for the radii on $P_1,P_2$, $X$ for the point on $Q$ and $Y$ for the point on $T$. Complete the diagonal $XY$ to
$$
 Z=\tfrac12(X+Y+i(Y-X)),\qquad W=\tfrac12(X+Y-i(Y-X)).
$$
Match $Z$ to the selected point on $P_1$ and $W$ to the one on $P_2$. By adding and subtracting their squared moduli the radius equations become
$$
 L=|X|^2+|Y|^2-a^2-b^2=0,\qquad
 M=2\operatorname{Im}(\overline Y X)-a^2+b^2=0.
$$
$L$ has opposite strict signs on the two $T$ faces since $1.3^2+0.5^2<2$ and $1.6^2>2(1.1)^2$. On the initial $Q$ face $M<0$ when $X=0$ by ordering. In the second version this sign holds wherever $L=0$ since $|a^2-b^2|\le D$. On the final $Q$ face $M>0$ wherever $L=0$ by hypothesis.

Normalize the $Q$ parameter to $q\in[0,1]$ and put $M'=M+C(2q-1)L^2$. On the compact subset of the two faces where the strict sign fails, $L^2$ has a positive minimum if that subset is nonempty. Thus a sufficiently large $C>0$ makes the signs strict everywhere on those faces without changing common zeros with $L$.

For the angular equations choose lifts $f_1,f_2,f_T$ and orient each $P_i$ between a minimum and a maximum of its lift, in that order. Factor
$$
 Z/Y=\tfrac{1+i}{2}(1-iX/Y),\qquad W/Y=\tfrac{1-i}{2}(1+iX/Y).
$$
Since $|X/Y|\le 5/13<1/2$, the factors in parentheses have arguments of magnitude less than $1/12$ turn. Thus $Z/Y,W/Y$ have continuous arguments $p_1,p_2$ within $1/12$ of $c_1=1/8,c_2=-1/8$, respectively. Pick integers $m_i$ such that
$$
 m_i+c_i\in[\min f_i-\min f_T+1/12,\ \max f_i-\max f_T-1/12].
$$
The interval length is at least one. The two functions $f_i-f_T-p_i-m_i$ have strict negative and positive signs on their own initial and final faces. Poincaré–Miranda applied to these functions, $M'$ and $L$ gives the required square. Indeed normalize the four parameters to the unit cube, subtract the vector of functions in the corresponding order, and clip to the cube. Brouwer gives a fixed point, the signs exclude all boundary faces, and interior fixed points are common zeros.

At a solution $|Y|^2\ge 2r^2-r^2/4$, so $|Y-X|/\sqrt2$ gives the lower bound. The strict signs persist under small uniform perturbations with the same integers and parameters, allowing an arbitrarily small loss in the side bound. This uses the corrected functions and does not require the perturbed inner path to start at zero.

## Confinement if no square exists

Suppose the middle paths and $T$ satisfy the ordered version, $T$ crosses each intermediate radius exactly once, and no square is present. For every point $X$ accessible from $0$ by a path in the set staying in the half-radius disk, there must be some $Y\in T$ with
$$
 2r^2\le |X|^2+|Y|^2\le 2(r+d)^2,\qquad
 |\operatorname{Im}(\overline Y X)|\le D/2.
$$
Indeed the admissible $Y$ form a nonempty connected subarc by the endpoint inequalities and radial monotonicity. If none satisfied the bound, continuity would give one strict sign throughout, forcing a square. With repeated radial returns the opposite signs could occur on different components.

If $T$ is a straight radial segment, all such $X$ therefore have distance at most
$$
 D/(2\cdot 1.3r)\le 21d/26
$$
from its supporting line. More generally if the angle of $T$ is within $\delta\le\pi/2$ radians of a fixed direction, the distance to the corresponding line is at most $21d/26+|X|\sin\delta$, by resolving $X$ parallel and perpendicular to $Y$.

Thus if there are ordered middle arcs of vanishing relative thickness $d_n/r_n\to0$ and outer radial graphs of angular ranges tending to zero with the stated winding bounds, every portion reachable from the origin inside the half-radius disk of a square-free set must fit in a strip of width $o(r_n)$. The direction may change with $n$.

## Concrete test with straight inner and outer paths

Take $r=1,d=0.1$, $Q(q)=0.4iq$, $T(t)=1.3+0.3t$, and
$$
 P_1(s)=(1.06+0.04s)e^{4\pi i s},\qquad P_2(s)=(1+0.04s)e^{4\pi i s}
$$
on $[0,1]$. Both middle lifts have range two. The endpoint determinant is at least $1.3\cdot0.4=0.52>0.105$. The four compact paths are individually injective and pairwise disjoint. They can also be joined into one radial graph by interpolating lifted angles across the missing radii. The polygonal test in the lab uses a different inner radius for the second middle path to keep the straight edges in the prescribed annulus. For this continuous example there is also a direct check. Choose points at angles $1/8$ and $-1/8$ turn on the two middle arcs, with radii $a>b$. Then $X=i(a-b)/\sqrt2$ and $Y=(a+b)/\sqrt2$ lie on the specified segments and have precisely those two points as completions.

The algebra uses the same square completion as [L1](https://github.com/InauguralSystems/math/blob/main/lemmas/geometry/L01-square-completion.md). The face correction follows [Jandhyala, Lemma 14.1](https://hexagonmath.org/pdf/2612.02851v1). The companion [three-annulus test](cross-scale.md) imposes winding on the inner path instead of transverse displacement. Neither argument ensures these arcs exist on an arbitrary Jordan curve.
