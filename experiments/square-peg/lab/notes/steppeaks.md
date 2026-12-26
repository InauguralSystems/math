# C36 · Every middle point can occur while a joint cut fails

Status: Proof draft

## 1. The distinction

Consider the circular progressions of [L202](tipstep.md) at an inward tip between two graphs. In clock order $V,S,Q,R$, the points $V=(q,b(q))$ and $R=(x,f(x))$ are the middle points of the three equal steps in the different order $S,V,R,Q$. The required shape is
$$
 w=R-V,\qquad S=V-e^{i\delta}w,\qquad Q=R+e^{-i\delta}w,
             \qquad 0<\delta<\pi/2 .                             \tag{1}
$$

**Claim tested.** If all-good progressions exist at every sufficiently small prescribed $q$ and at every sufficiently small prescribed $x$, separately, then they exist at every sufficiently small prescribed $\max(q,x)$.

The following graph pair refutes the implication. In particular the two separate existence statements do not supply a connected family approaching the tip from positive scale. The example contains squares. It tests a relaxation of the necessary conditions in L202.

Let $T(t)=1+14\operatorname{dist}(t,\mathbb Z)$, a period-one triangular wave with trough 1 and peak 8. Set
$$
 a=1/1000,\qquad N=10^7,\qquad
 b(t)=atT(N\log t),\qquad f(t)=-b(t)\qquad (0<t\le1).
$$
Set both values at zero to zero. The graphs are continuous and disjoint away from zero. Join their right endpoints by the vertical segment. This gives a Jordan disk with positive traversal toward zero on the upper bank and away from zero on the lower bank. All configurations considered below have their entire forward span from $V$ to $R$ in the two banks through the tip.

At every peak abscissa $r$ the full prefix $0\le t\le r$ lies between $-8ar$ and $8ar$, with both bounds achieved at $r$. No progression (1) can have $\max(q,x)=r$. Indeed put $C=\cos\delta,D=\sin\delta$ and $h=b(q)-f(x)>0$. If $q=r\ge x$ then
$$
 S_y=b(q)+Ch-D(x-q)>8ar .
$$
If $x=r\ge q$ then $Q_y=f(x)-Ch-D(x-q)<-8ar$. Both contradict the prefix bound. Such peaks approach zero. This also gives the two supports of L202 (4) at the same cut with both slopes zero.

## 2. Inverting the horizontal coordinates

Fix any $0<q\le1/2$ and write $\alpha=aq$, $B=b(q)/\alpha\in[1,8]$. Measure horizontal offsets from $q$ and heights from zero, both in units of $\alpha$. Seek
$$
       V=(0,B),\quad R=(d,-L),\quad S=(s,U),\quad Q=(z,-W)
$$
in these normalized coordinates. Thus $x=q+\alpha d$ in the original graph. The normalized vertical difference is $H=B+L$. At a hit of (1) the two horizontal offsets are
$$
             s=-Cd-DH,\qquad z=d+Cd-DH .
$$
Instead take $d,s,z$ as independent variables. Recover
$$
 \begin{aligned}
 C&=\frac{z-s-d}{2d}, &D&=\sqrt{1-C^2}, &H&=\frac{d-s-z}{2D},\\
 L&=H-B, &U&=B+CH-Dd, &W&=L+CH+Dd .                              \tag{2}
 \end{aligned}
$$
For $d>0$ and $0<C<1$ these equations give exactly (1) with $\delta=\arccos C$. The three remaining equations are
$$
   G_q(d)=L,\qquad G_q(s)=U,\qquad G_q(z)=W,
   \qquad G_q(u)=(1+au)T(N\log q+N\log(1+au)).                    \tag{3}
$$
Each left side reads just one coordinate of the box. The three right sides can depend on all three.

## 3. Two families of boxes

Take $H_0=B+2$ and choose the row for $B$. Either works at 2.
$$
 \begin{array}{c|cc|cc}
 B & k & C_0 & U_0\text{ bounds} & W_0\text{ bounds}\\ \hline
 [1,2] & 1/10 & 2/5 & [1.90,3.24] & [3.47,4]\\
 [2,8] & 3/10 & 1/5 & [1.60,7.30] & [3.88,7]
 \end{array}
$$
Put $D_0=\sqrt{1-C_0^2}$, $d_0=kH_0$, $s_0=-C_0d_0-D_0H_0$, $z_0=d_0+C_0d_0-D_0H_0$. The last two columns bound $B+(C_0-D_0k)(B+2)$ and $2+(C_0+D_0k)(B+2)$. Each expression is affine in either of $B,D_0$ with the other fixed, so the four corners for the indicated $B$ interval and $9/10\le D_0\le1$ suffice.

Use the closed cube of radius $\rho=1/10000$ in each of $d,s,z$ about this center. Throughout it,
$$
       -12<s<z<0<d<4,\qquad 0<C<1/2,\qquad D>9/10,
       \qquad 3/2<L,U,W<15/2 .                                   \tag{4}
$$
Here are conservative estimates, all with rational bounds. First $3/10\le d_0\le3$, $s_0\ge-10.6$ and $z_0\le(k(1+C_0)-9/10)H_0< -2$. From (2),
$$
 |C-C_0|\le\frac{(3+2C_0)\rho}{2(d_0-\rho)}<1/1000 .
$$
Hence $0<C<0.401$, $D>9/10$ and $s<z$ by $z-s=(1+2C)d$. Factoring $D^2-D_0^2$ gives $|D-D_0|\le |C-C_0|$. It follows that
$$
 \begin{aligned}
 |H-H_0|&\le\frac{3\rho/2+H_0|D-D_0|}{D}<0.012,\\
 |CH-C_0H_0|&\le C|H-H_0|+H_0|C-C_0|<0.015,\\
 |Dd-D_0d_0|&\le\rho+d_0|D-D_0|<0.004 .
 \end{aligned}
$$
Using the table and $L_0=2$ proves the height bounds. All graph arguments are strictly between zero and one since $0<q\le1/2$ and $0.988<1+au<1.004$.

## 4. A zero for every phase

Along any coordinate interval of the cube the phase of $G_q$ increases by at least
$$
            2\rho\frac{Na}{1+4a}=\frac{500}{251}>\frac32 .
$$
This follows by integrating the derivative of $N\log(1+au)$. Every closed phase interval of length at least $3/2$ contains a segment from an integer to that integer plus $1/2$. In each coordinate choose the corresponding subinterval, from trough to peak. On this product of three subintervals the residuals in (3), left minus right, are continuous. Each is negative on its own lower face and positive on its own upper face by (4), since
$$
             1+4a=1.004<3/2,\qquad 8(1-12a)=7.904>15/2 .
$$
The Poincaré–Miranda theorem gives a common zero. Equivalently, subtract the residual vector from the coordinates and clamp each result to the corresponding interval. Brouwer's fixed point theorem applies to the resulting continuous self-map. The strict face signs exclude boundary fixed points, and an interior fixed point solves (3).

This proves existence at each $q$ with $x>q$. The shape has $S$ on the upper graph and $Q$ on the lower, in the required clock order since $s<0$ and $z<d$. Reflection across the horizontal axis followed by reversal exchanges $(V,S,Q,R)$ with the reflected $(R,Q,S,V)$. It preserves (1), giving every prescribed lower $x\le1/2$ with $q>x$.

## 5. The four lifted angles

The strict convex quadrilateral in order $V,S,Q,R$ has interior angles $\pi-\delta$ at $V,R$ and $\delta$ at $S,Q$, as follows from (1) and $Q-S=(1+2C)w$. Each diagonal direction lies in its corner. The disk punctured at any of these upper points misses the upward vertical ray through that point, and analogously misses the downward ray at a lower point. Cutting along the missing ray gives the direction lift used in [L175](fourgood.md). We check that the whole geometric corner avoids the corresponding cut.

* At $V$ the adjacent directions are $(s,CH-Dd)$ and $(d,-H)$. The only vertical direction in their positive cone points down, since the combination with weights $d,-s$ has ordinate $d(CH-Dd)+sH=-D(d^2+H^2)<0$.
* At $S$ both adjacent directions point right, with horizontal components $-s$ and $(1+2C)d$.
* At $Q$ both point up, with vertical components $(1+2C)H$ and $CH+Dd$.
* At $R$ both point left, with horizontal components $-d$ and $z-d=Cd-DH$.

Thus the lifted ranges are all strictly below $\pi$. Reflection and reversal give the same conclusion for the second prescription.

## 6. Squares on the example

In fact there are arbitrarily small all-good squares. Seek an equal height at $p(t)=t-2b(t)>0$ and $t$. At each peak of $T(N\log t)$ one has $b(p(t))<b(t)$ by the strict prefix bound. On the rise from a trough to that peak let $t_1,t_2$ be the points where the wave has values 1 and 2. Then
$$
 N\log p(t_2)-N\log p(t_1)
 \le \tfrac12+N\log\frac{1-4a}{1-2a}
 \le \tfrac12-\frac{2Na}{1-2a}<-1 .
$$
By continuity some $p(t)$ in this portion has peak phase. There $b(p(t))\ge8at(1-4a)>2at\ge b(t)$. The intermediate value theorem now gives equality before the original peak. The two abscissae $p(t),t$ and heights $\pm b(t)$ form a square. Its upper and lower corners avoid the corresponding vertical cuts. Take full rises approaching zero.

The obstruction in §1 applies to **all** progressions of the prescribed order through these prefixes. A connected family with positive scale and with the tip in its closure would attain every intervening value of $\max(q,x)$, including a peak. Thus separate prescriptions, even with the four lifted angles, cannot replace the joint cut or the signed continuation used in L202.

[Exact bounds and replay](../STEPPEAKS.md)
