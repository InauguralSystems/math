# A40 · Three crossings and a sharp angle condition at the folds

Status: Proof draft

Three passages through a strip can force a square with one vertex on each outer passage and two on the middle one. The test uses a pair of one-sided angle bounds at each end. Their sum can reach $45^\circ$. The threshold is sharp even for three successive polygonal passages on one simple arc.

Without control at the ends, arbitrarily many full crossings of an arbitrarily thin strip can occur on a square-free graph. There are also square-free graphs with infinitely many crossings of slowly narrowing strips and infinite length.

## 1. Three crossings

Let $P,M,Q$ be continuous paths in $0\le x\le L$, each going from $x=0$ to $x=L$. Reverse them first if needed. Let $p,q$ be the initial and final points of $M$. No assumption is made on simplicity or on reversals inside the strip.

For a first version assume that their vertical ranges are in order, with equality allowed:
$$
 \max_P y\le\min_M y,\qquad \max_M y\le\min_Q y.
$$
Put
$$
 g=\min_Q y-\max_P y,\qquad H=\max_Q y-\min_P y,\qquad 0<g\le H\le L.
$$
Use $A\in P$, $B,D\in M$, $C\in Q$. Assume the following inequalities for **every** visit in the indicated bands.

| End | Outer passage | Middle passage |
| --- | --- | --- |
| Left | $y_p-y_A\le\alpha_0 x_A$ for $0\le x_A\le H$ | $y_B-y_p\le\beta_0 x_B$ for $g\le x_B\le H$ |
| Right | $y_C-y_q\le\alpha_1(L-x_C)$ for $0\le L-x_C\le H$ | $y_q-y_D\le\beta_1(L-x_D)$ for $g\le L-x_D\le H$ |

For $i=0,1$ require
$$
 \alpha_i,\beta_i\ge0,\qquad
 \alpha_i+\beta_i+\alpha_i\beta_i\le1. \tag{1}
$$
Equivalently $\arctan\alpha_i+\arctan\beta_i\le\pi/4$.

**Theorem.** There is a counterclockwise square $A,B,C,D$ as above, of side at least $g/\sqrt2$. The middle passage meets $D$ before $B$.

When one continuous arc traverses $P$ in reverse, then $M$, then $Q$ in reverse, the points $p,q$ are the two folds between the successive crossings. The table allows the middle path to depart very steeply close to those folds. Only distances at least $g$ enter its two tests. The three paths need not actually be connected to one another.

## 2. A local version

The proof works under weaker separation assumptions. Take any $0<g\le H\le L$ satisfying
$$
 A\in P,\ C\in Q,\quad |x_A-x_C|\le H
 \quad\Longrightarrow\quad g\le y_C-y_A\le H . \tag{2}
$$
Of the following three conditions only **one** is needed. The distance in each line refers to the absolute difference of the two abscissas.

1. At distances in $[g,H]$ every point on $P$ lies at or below its paired point on $M$.
2. At distances in $[g,H]$ every point on $M$ lies at or below its paired point on $Q$.
3. At distances in $[g,H]$ any two points of $M$ differ in height by at most $g$.

Keep the table and (1). Then the same conclusion holds. In particular the paths can have overlapping vertical ranges.

## 3. Four scalar updates

As in [A36](neck.md) we solve horizontal equations first and use a vertical residual at the last two faces. Write
$$
 u=y_C-y_A,\qquad v=y_D-y_B,\qquad W=y_A+y_C-y_B-y_D .
$$
The target equations are
$$
 x_B-x_D=u,\quad x_A-x_D=x_B-x_C=(u-v)/2,\quad W=0. \tag{3}
$$
Indeed then
$$
 B-A=\tfrac12(u+v,u-v),\qquad D-A=\tfrac12(v-u,u+v),
 \qquad C=A+(B-A)+(D-A).
$$
Thus the squared side is $(u^2+v^2)/2$.

Parametrize the three paths on $[0,1]$. Use independent times $t_A,t_C$ and two numbers $z,w\in[0,1]$ giving middle times
$$
 t_D=z(1-w),\qquad t_B=t_D+w .
$$
Write $[s]_I$ for clipping $s$ to $I$. Define
$$
 U=[u]_{[g,H]},\quad V=[v]_{[-U,U]},\quad
 \lambda=(U-V)/(2U).
$$
Use the residuals
$$
 \begin{aligned}
 f_A&=x_A-((1-\lambda)x_D+\lambda x_B),\\
 f_C&=x_C-(\lambda x_D+(1-\lambda)x_B),\\
 f_B&=x_B-x_D-U.
 \end{aligned}
$$
Simultaneously replace $(t_A,t_C,w,z)$ by $(t_A-f_A,t_C-f_C,w-f_B,z+W)$ and clip each coordinate to $[0,1]$. This continuous self-map of a compact box has a Brouwer fixed point. There $f_A=f_C=0$ since their targets lie in $[0,L]$ and the paths have endpoint abscissas $0,L$. At $w=0$ the residual $f_B$ is strictly negative and at $w=1$ it is nonnegative. Hence $f_B=0$ and $w>0$.

Consequently $x_B-x_D=U$ and $x_A,x_C$ lie between $x_D$ and $x_B$. By (2), $U=u$. We have
$$
 x_A-x_D=x_B-x_C=(u-V)/2 .
$$
If $z=0$, then $D=p$ and the left middle bound gives $v\ge-\beta_0 u\ge-u$. Thus $V\le v$. The left outer bound gives
$$
 \begin{aligned}
 W &= 2(y_A-y_D)+u+v\\
   &\ge u+v-\alpha_0(u-V)\\
   &\ge (1-\alpha_0)u-(1+\alpha_0)\beta_0u \ge0 .
 \end{aligned}
$$
For the third line, when $v\le u$ we have $V=v$ and when $v>u$ we have $V=u$, so $v+\alpha_0V\ge-(1+\alpha_0)\beta_0u$ in either case. At $z=1$ we have $B=q$ and $v\ge-\beta_1u$, giving
$$
 W=2(y_C-y_B)-u-v\le\alpha_1(u-V)-u-v\le0.
$$
These signs and the fixed point update for $z$ imply $W=0$, also on the faces.

Finally $|v|\le u$. This follows at once under condition 3 of §2. Otherwise if $v>u$, then $W=0$ gives $y_D>y_C$ and $y_B<y_A$, while $x_A=x_D$ and $x_C=x_B$. Both offending pairs have abscissa distance $u$. This contradicts either condition 1 or condition 2. If $v<-u$, then $y_B>y_C$ and $y_D<y_A$, while $x_A=x_B$ and $x_C=x_D$, again impossible. Hence $V=v$ and (3) holds. This proves both versions.

## 4. Sharpness of the angle sum

Fix any $0<\alpha,\beta<1$ with $\alpha+\beta+\alpha\beta>1$. There is a square-free example meeting the left bounds with these slopes and the right bounds with arbitrarily small slopes. A half-turn gives the other end.

Take $L$ so large that $(1-\alpha)L-1>1/\beta$, and take $0<\delta<\min(\beta,\alpha/L)$. On $[0,L]$ use
$$
 P(x)=-\alpha x,\qquad
 M(x)=\min\{\beta x,\ 1-\delta(L-x)\},\qquad Q(x)=1.
$$
The three graphs join at $p=(0,0)$ and $q=(L,1)$ to form a simple polygonal arc. Here $g=1$, $H=1+\alpha L<L$. The left bounds hold and the right slopes may be taken to be $0,\delta$, since $M$ agrees with its second affine piece on $[L-H,L]$.

To exclude squares anywhere in the union, first note that $M\cup Q$ alone has none. Both graphs are Lipschitz with constants below one, so three square vertices cannot be on either graph. Two on each would place a pair on the horizontal line $y=1$ and the remaining pair at equal heights on the strictly increasing $M$. Indeed the horizontal pair is a supporting side of the square.

Otherwise the lowest vertex is a unique point $(x,-\alpha x)$ with $x>0$. Write the two adjacent displacements to the left and right as $(-r,s)$ and $(s,r)$ with $r,s>0$. The right vertex cannot lie on $P$ and cannot lie on $Q$ since the opposite vertex is higher. It must lie on $M$. The highest vertex is to its left, so strict increase of $M$ forces the highest vertex to lie on $Q$.

The left vertex has abscissa $x-r\ge0$ and height at least $-\alpha(x-r)$, hence $s\ge\alpha r$. The right vertex $(X,Y)$ satisfies
$$
 X=x+s\ge(1+\alpha)r,\qquad
 Y=r-\alpha x\le(1-\alpha)r,\qquad
 Y=1-s\le1-\alpha r .
$$
Thus $Y\le (1-\alpha)X/(1+\alpha)$ and $Y\le1-\alpha$, using the preceding two height bounds for $r\le1$ and $r\ge1$ respectively. But $\beta X>(1-\alpha)X/(1+\alpha)$ and $1-\delta(L-X)>1-\alpha$. This contradicts membership in $M$.

The example proves sharpness separately at each end even for the unlabelled question. It does not require both ends to fail.

## 5. Arbitrarily many full crossings without a square

No prescribed finite count of full crossings suffices, even at arbitrarily large strip aspect ratio. Choose $0<a_0\le1/4$, let $a_{i+1}=a_i^3$ and use horizontal intervals $I_i$ of positive nonincreasing lengths $w_i\le1$. In the finite construction take $I_i=[0,1]$ throughout.

Traverse a straight row across $I_i$ with vertical rise $a_i^2$. At its terminal abscissa move vertically up by $a_i^3$. The next row starts there and runs in the opposite horizontal direction with rise $a_{i+1}^2$. Take $I_{i+1}$ to be the subinterval of $I_i$ of length $w_{i+1}$ sharing that terminal endpoint. Stop after any positive number of rows, omitting the final connector. Height is strictly increasing along the path, so its trace is a simple graph $x=f(y)$.

In local coordinates for row $i$, translate its terminal point to zero and reflect horizontally if needed so the row is $y=-kx$ for $0\le x\le w_i$, with $k=a_i^2/w_i$. Write $a=a_i$. After its connector all subsequent points lie in
$$
 0\le x\le w_i,\qquad a^3\le y\le a^3+2a^6 . \tag{4}
$$
Indeed the total rise from a row with parameter $b\le1/4$ onward is at most $2b^2$, by summing the inequalities $b^2+b^3\le 2b^2-2b^6$ over successive parameters.

Suppose a square exists. Its lowest vertex is unique by the graph property. It cannot be on a connector, including its ends, since it would also be a horizontal extreme of all later points. At a unique lowest square vertex the two adjacent displacements have the form $(-r,s),(s,r)$ for some $r,s>0$, so points occur strictly to both sides.

Thus start at a lowest vertex $(x,-kx)$ on a row. The right vertex is higher and farther right, so cannot be on that row or its connector. It and the highest vertex are in (4). Consequently
$$
 r\ge a^3,\qquad 0<s\le2a^6 .
$$
But the left vertex has height at least $-k(x-r)$, whether on the row, the connector or the subsequent path. Therefore
$$
 s\ge kr\ge a^5>2a^6,
$$
a contradiction.

This gives arbitrarily many full unit crossings in height at most $2a_0^2$. Each individual row is strictly monotone in its horizontal coordinate.

## 6. An infinite graph

Take any nonincreasing sequence $w_i\downarrow0$ with $0<w_i\le1$ and make the same construction forever. The nested closed intervals shrink to one abscissa and the total rise converges. Add the limiting endpoint. This gives a continuous graph over a compact height interval, hence a Jordan arc. The proof of (4) includes the limit point, so the square exclusion still holds. In particular $w_i=1/(i+1)$ gives infinite length by the divergent sum of horizontal runs.

With $w_i=1/(1+\log(i+1))$ the same graph construction has infinite $p$-variation for every finite $p\ge1$. The endpoints of finitely many successive rows give sums of $p$th powers of increments at least $\sum_{i=0}^n w_i^p$, unbounded as $n$ grows. In particular this arc has no Hölder homeomorphic parametrization of any positive exponent. A parametrization of exponent $\gamma\in(0,1]$ on a compact interval would have finite $1/\gamma$-variation.

The finite examples rule out a square theorem from the count and aspect ratio of strip crossings alone. Their ordered heights do not produce the large signed winding integrals of [A28](depth.md). They leave open the question of what the additional winding information forces.

[Exact polygonal checks](../FOLDS.md)
