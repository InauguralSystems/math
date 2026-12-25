# A70 · Simultaneous prefix comparisons at two pointed ends

Status: Proof draft

Let a chord with endpoints $p,q$ divide a positively traversed Jordan curve into two open arms strictly on opposite sides. At each endpoint assume the curve fits in a sector of aperture at most $90^\circ$ and no two curve points at equal positive distance make a right angle there. A positive cyclic square has its four vertices on the curve with their counterclockwise order agreeing with the traversal. These are the separated arms and the square convention of [A66](tips.md).

The two connected families of A66 give an alternative at **every** common cut. Individual reversals elsewhere on the arms are insufficient. Only positive cyclic squares are considered.

Assume there is no positive cyclic square. Normalize the chord to $p=(0,0),q=(1,0)$ by a direct similarity, naming the common tip furnished by A66 as $q$. Put $r=1-x$. Read each arm from $q$ toward $p$. Write $u=y$ on $U$ and $v=-y$ on $V$. At an upper point $A$ let $U_A$ be its closed prefix from $q$, and similarly $V_B$ on the lower arm. For $\lambda\ge0$ put
$$
 M_U^\lambda(A)=\max_{U_A}(u-\lambda r),\qquad
 \Delta_U^\lambda(A)=M_U^\lambda(A)-(u_A-\lambda r_A),\qquad
 P_U^\lambda(A)=\max_{U_A}(r-\lambda u).
$$
Define $M_V^\mu,\Delta_V^\mu,P_V^\mu$ analogously.

## 1. A cut for every level

Choose $\lambda,\mu\ge0$ independently. For any $0<t<1$ take the first hits $A$ of $r-\mu u=t$ and $B$ of $r-\lambda v=t$. These hits exist since the functions start at zero and end at one. Then
$$
 \Delta_U^\lambda(A)>(\lambda+\mu)u_A
 \quad\text{or}\quad
 \Delta_V^\mu(B)>(\lambda+\mu)v_B.                              \tag{1}
$$
The arm supplying the strict inequality can depend on the cuts. Zero tilts mean that at each common first horizontal hit at least one arm has already been strictly higher in absolute ordinate.

There is a stronger test at horizontal first hits. Set $h_U(A)=\sup_{U_A\setminus\{q\}}u/r$, and similarly $h_V(B)$. For every $0<R<1$ take the two first hits of $r=R$. At least one arm satisfies **both** inequalities
$$
 \Delta_U^0(A)>0,\qquad \frac{u_A}{R}<\frac{h_U(A)}{1+h_U(A)}.    \tag{2}
$$
Replace $U,A,u$ by $V,B,v$ if that arm supplies the pair.

Another specialization uses $u<r,v<r$ from A66. Take the two first hits of $r-u=t$ and $r-v=t$. The maximal absolute heights attained *anywhere* in these two prefixes obey
$$
                  \min\{M_U^0(A),M_V^0(B)\}<t/2.                  \tag{3}
$$

A single violation excludes the tested tip. Excluding both tips gives a positive cyclic square, even when the exclusions use different levels or different tests.

## 2. Two exits from a rectangle

Use independent upper and lower points $X,Y$. Put
$$
 D=X+i(Y-X),\qquad C=Y+i(Y-X),\qquad H=\operatorname{conv}(U_X\cup V_Y).
$$
The two A66 continua project to connected subsets of the open parameter square with both $(0,0)$ and $(1,1)$ in each closure. Indeed each prescribed gap tends to zero and one at opposite tips, and all contacts coalesce at each end. On the first continuum
$$
 D\in U_X\setminus\{q,X\},\qquad C\in\operatorname{int} H.       \tag{4}
$$
On the second
$$
 C\in V_Y\setminus\{q,Y\},\qquad D\in\operatorname{int} H.       \tag{5}
$$
For (4) take the $x_0$ family of A66 with $X=A,Y=B$. Its suffix is contained in $U_X\cup V_Y$. For (5) take the original $z_0$ family with $Y=A_{\rm old}$ and $X=D_{\rm old}$. Then $C=B_{\rm old}$ and $D=C_{\rm old}$.

For arbitrary interior cuts $A,B$ the rectangle $U_A\times V_B$ has an exit of **each** continuum through its two far faces. Apply connectedness to the maximum of the two time coordinates divided by their respective cut times.

At the upper face $X=A$, the ordinate of $D$ is $u_A+r_A-r_Y$ and $r_D=r_A-u_A-v_Y$. Since $\lambda\ge0$, the maximum of $y-\lambda r$ on $H$ is $M_U^\lambda(A)$, the lower arm contributing at most zero. Thus at either exit on this face
$$
 (1-\lambda)r_A+(1+\lambda)u_A-M_U^\lambda(A)
       \le r_Y-\lambda v_Y\le P_V^\lambda(B).                     \tag{6}
$$
The first inequality is strict for (5). At the lower face $Y=B$ the reflected test is
$$
 (1-\mu)r_B+(1+\mu)v_B-M_V^\mu(B)
       \le r_X-\mu u_X\le P_U^\mu(A),                             \tag{7}
$$
strict in the first inequality for (4).

If the left sides of (6) and (7) are both at least the respective rightmost bounds, both comparisons must be equalities. Moreover (4) must exit at the upper face and (5) at the lower. If both rightmost maxima are attained only at the respective cut endpoints, the two exits occur at the identical pair $X=A,Y=B$. Equations (4) and (5) then put $C,D$ on their respective arms, both strictly between their starting points and the tip. In positive order these four vertices are $X,Y,C,D$. They form a nondegenerate square, impossible.

At the cuts in (1) both rightmost maxima equal $t$ and are uniquely attained at the cut endpoints. Subtracting $t$ from the left sides gives $(\lambda+\mu)u_A-\Delta_U^\lambda(A)$ and $(\lambda+\mu)v_B-\Delta_V^\mu(B)$. This proves (1).

For (2), an upper face exit forces
$$
 u_A\le y_D\le h_U(A)r_D<h_U(A)(R-u_A).
$$
The middle bound holds throughout $H$ and the last uses $v_Y>0$. Similarly the lower slope deficit is necessary at any lower face exit. If both faces are used, both deficits hold and (1) supplies at least one strict reversal. If only one face is used, the continuum with the strict inequality on that face forces a strict reversal there by (6) or (7) with zero tilt.

For (3) choose new cuts $A',B'$ attaining the two respective maximal heights within those prefixes. Take $\lambda=\mu=1$ in (6) and (7). Then both $M^1$ values are zero and the rightmost bounds are at most $t$. Even for the nonstrict family the left inequalities are strict since the contact lies on an open arm with absolute height strictly below $r$. If both maximal heights were at least $t/2$ neither face would allow an exit.

## 3. Comparison with the individual tests

Here are oscillations passing **all** individual comparisons in A66 §§1–3 at both tips. They fail (1) at zero tilts. They can be placed around arbitrary non-graph middle arcs within the specified bounds.

At either end set $d_n=2^{-n}$ for $n\ge2$. On $0<r\le1/4$, measured from that end, let both arms have absolute height $d_n/10$ at $r=d_n$ for $n\ge2$, and $d_n/100$ at $r=5d_n/4$ for $n\ge3$. Interpolate linearly in $r$ between successive prescribed points, and tend to zero at the tip. On the middle portion $1/4<x<3/4$ take arbitrary simple joining arcs strictly on their assigned sides with absolute heights at most $1/40$. All slopes from both tips are at most $1/10$. At any common first hit $r=d_n$ both arms set new strict height records, violating (1) at either tip.

For the individual comparisons take a probe on either arm with height $u$ and distance $r$ from the tested tip. If $r\le1/4$ choose $d=d_n$ with $n\ge3$, $d\le r\le2d$. Otherwise choose $d=1/8$. In both cases $u\le d/5$ and $r\ge d$. On the opposite arm take the trough at $r_B=5d/4<2r$, of height $d/100$. Its preceding peak at $d$ gives a reversal of $9d/100$ and slope $1/10$. Consequently the sum in A66 (1) is at most $(20+11+2)d/100<r$. With $s=u/r\le1/10$ the reversal ratio $9/125$ exceeds $s^2/(1+s^2)$ and the tail slope exceeds $s^2/(1-s+s^2)$.

Even the tilted comparison at the end of A66 §3 holds for that same trough for every $0\le\lambda\le1$. The peak alone gives a ratio at least $9/125+\lambda/5$, strictly greater than $1/100+\lambda/10$. This example distinguishes the necessary tests.

The argument does not preclude staggered peak times at every scale. The two arms could take turns providing the deficits required in (1).

The [exact checker](../TANDEM.md) computes every violating level in specified closed intervals on a Jordan polygon. In its example the peak test (3) excludes both tips on $[1/4,7/25]$ while the other tested comparisons pass throughout $[1/4,31/100]$.
